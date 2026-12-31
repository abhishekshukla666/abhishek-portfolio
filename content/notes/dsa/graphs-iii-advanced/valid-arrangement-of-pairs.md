---
{
 "title": "Valid Arrangement of Pairs",
 "lc": 2097,
 "difficulty": "Hard",
 "tags": [
  "Eulerian path",
  "Hierholzer"
 ],
 "chapter": "Graphs III: Advanced",
 "chapterNum": "25",
 "chapterSlug": "graphs-iii-advanced",
 "hue": "amber",
 "subtopic": "Eulerian paths",
 "weight": 3,
 "technique": "Start where out-degree exceeds in-degree",
 "description": "Arrange pairs[i] = [start, end] so that each pair's end equals the next pair's start. A valid arrangement exists.",
 "problem": [
  "Arrange <code>pairs[i] = [start, end]</code> so that each pair's end equals the next pair's start. A valid arrangement exists.",
  "Each pair is a directed edge; an arrangement uses every edge once in a chain: an Eulerian path. It must start at the node with one more outgoing than incoming edge, if there is one; otherwise anywhere. Hierholzer builds it in linear time."
 ],
 "constraints": [
  "1 ≤ pairs.length ≤ 10⁵; 0 ≤ start, end ≤ 10⁹; no two pairs are equal."
 ],
 "example": "[[5,1], [4,5], [11,9], [9,4]] → [[11,9], [9,4], [4,5], [5,1]]\n[[1,3], [3,2], [2,1]] → [[1,3], [3,2], [2,1]] (any valid)",
 "exampleNote": "11 has out 1, in 0, so the path starts there.",
 "approachCount": 2,
 "best": {
  "time": "O(E)",
  "space": "O(E)"
 },
 "prev": {
  "title": "Cracking the Safe",
  "url": "/notes/dsa/graphs-iii-advanced/cracking-the-safe/"
 },
 "next": {
  "title": "Critical Connections in a Network",
  "url": "/notes/dsa/graphs-iii-advanced/critical-connections-in-a-network/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking from every start" time="exponential in the worst case" space="O(E)" >}}
<p><b>Idea.</b> pick a first pair, then keep choosing an unused pair that starts where the chain ends; undo when stuck.</p>

<ol><li>Index pairs by start.</li><li>For each first pair: extend(end) tries every unused pair starting there.</li><li>Return once all pairs are used.</li></ol>

```swift
func validArrangement(_ pairs: [[Int]]) -> [[Int]] {
    var byStart: [Int: [Int]] = [:]     // start -> pair indices
    for (i, p) in pairs.enumerated() {
        byStart[p[0], default: []].append(i)
    }
    var used = [Bool](repeating: false, count: pairs.count)
    var out: [[Int]] = []
    func extend(_ at: Int) -> Bool {
        if out.count == pairs.count { return true }
        for i in byStart[at] ?? [] where !used[i] {
            used[i] = true; out.append(pairs[i])
            if extend(pairs[i][1]) { return true }
            used[i] = false; out.removeLast()
        }
        return false
    }
    for i in pairs.indices {
        used[i] = true; out = [pairs[i]]
        if extend(pairs[i][1]) { return out }
        used[i] = false
    }
    return []
}
```

<p class="dsa-note">Shows the problem; can't handle 10⁵ pairs.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Hierholzer from the right start" time="O(E)" space="O(E)" >}}
<p><b>Idea.</b> balance = out − in per node. The start is the node with balance +1 (or any node if all are 0). Run Hierholzer; the reversed node list turns into consecutive pairs.</p>

<ol><li>Build adjacency and balances.</li><li>start = node with balance 1, else pairs[0][0].</li><li>Stack walk: push the next unused edge's end, or pop onto path.</li><li>Reverse; pair up neighbours.</li></ol>

```swift
func validArrangement(_ pairs: [[Int]]) -> [[Int]] {
    var adj: [Int: [Int]] = [:], balance: [Int: Int] = [:]
    for p in pairs {
        adj[p[0], default: []].append(p[1])
        balance[p[0], default: 0] += 1
        balance[p[1], default: 0] -= 1
    }
    let start = balance.first { $0.value == 1 }?.key ?? pairs[0][0]
    var stack = [start], path: [Int] = []
    while let top = stack.last {
        if let next = adj[top]?.popLast() {
            stack.append(next)
        } else {
            path.append(stack.removeLast())
        }
    }
    path.reverse()
    return (1..<path.count).map { [path[$0 - 1], path[$0]] }
}
```

<p class="dsa-note">Iterative, so 10⁵ edges don't overflow the call stack.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[5,1], [4,5], [11,9], [9,4]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Stack</th><th>Action</th><th>path</th></tr></thead><tbody><tr><td>11</td><td class=mono>edge to 9</td><td class=mono>—</td></tr><tr><td>11 9</td><td class=mono>edge to 4</td><td class=mono>—</td></tr><tr><td>11 9 4</td><td class=mono>edge to 5</td><td class=mono>—</td></tr><tr><td>11 9 4 5</td><td class=mono>edge to 1</td><td class=mono>—</td></tr><tr><td>… 5 1</td><td class=mono>none: pop all</td><td class=mono>1 5 4 9 11</td></tr><tr class="hit"><td>reversed</td><td class=mono>pairs</td><td class=mono>[11,9] [9,4] [4,5] [5,1] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking</td><td>exponential</td><td>O(E)</td><td>Tiny input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Hierholzer</td><td>O(E)</td><td>O(E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Chain pieces so each <b>end matches the next start</b>, using all of them → Eulerian path from the node with out − in = 1.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All balances 0 → a circuit; start anywhere · large values → dictionary, not array · one pair → itself.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-iii-advanced/reconstruct-itinerary/">#332 Reconstruct Itinerary</a> · <a href="/notes/dsa/graphs-iii-advanced/cracking-the-safe/">#753 Cracking the Safe</a> · #1743 Restore the Array From Adjacent Pairs</p></div><div class="tk hue-green"><span class="num">In one line</span><p>balance = out − in; start at +1 (or anywhere); Hierholzer; reverse; zip neighbours into pairs.</p></div></div>
