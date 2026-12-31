---
{
 "title": "Alien Dictionary",
 "lc": 269,
 "difficulty": "Hard",
 "tags": [
  "Topological sort",
  "Graph from order",
  "Premium"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Topological sort",
 "weight": 7,
 "technique": "The first differing letter of neighbouring words gives one edge",
 "description": "words is sorted by an unknown alphabet. Return any letter order consistent with it, or \"\" if none exists. Every letter that appears must be in the answer.",
 "problem": [
  "words is sorted by an unknown alphabet. Return any letter order consistent with it, or \"\" if none exists. Every letter that appears must be in the answer.",
  "Two neighbouring words tell you exactly one thing: at their first differing position, the first word's letter comes before the second's. Collect these edges and topologically sort the letters. One trap: if a word is followed by its own prefix (\"abc\" before \"ab\"), no order works."
 ],
 "constraints": [
  "1 ≤ words ≤ 100; lowercase; length ≤ 100.",
  "LeetCode Premium problem."
 ],
 "example": "[\"wrt\", \"wrf\", \"er\", \"ett\", \"rftt\"]\n→ \"wertf\"\n[\"z\", \"x\", \"z\"] → \"\"",
 "exampleNote": "Edges: t → f, w → e, r → t, e → r.",
 "approachCount": 2,
 "best": {
  "time": "O(C + total letters)",
  "space": "O(26 + edges)"
 },
 "prev": {
  "title": "Minimum Height Trees",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-height-trees/"
 },
 "next": {
  "title": "Sort Items by Groups Respecting Dependencies",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/sort-items-by-groups-respecting-dependencies/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS post-order" time="O(C + total letters)" space="O(26 + edges)" >}}
<p><b>Idea.</b> build the letter graph, then DFS: a letter is appended after everything that must follow it; reverse at the end. A grey (in-progress) letter reached again means a cycle.</p>

<ol><li>Edges from neighbouring words; prefix violation → "".</li><li>DFS each letter with three states.</li><li>Reverse the finish order.</li></ol>

```swift
func alienOrder(_ words: [String]) -> String {
    guard let adj = letterGraph(words) else { return "" }
    var state: [Character: Int] = [:], out: [Character] = []
    func dfs(_ c: Character) -> Bool {  // false = cycle
        state[c] = 1
        for d in adj[c]! {
            if state[d] == 1 { return false }
            if state[d] == nil && !dfs(d) { return false }
        }
        state[c] = 2; out.append(c)
        return true
    }
    for c in adj.keys where state[c] == nil {
        if !dfs(c) { return "" }
    }
    return String(out.reversed())
}

func letterGraph(_ words: [String]) -> [Character: Set<Character>]? {
    var adj: [Character: Set<Character>] = [:]
    for w in words { for c in w { adj[c, default: []] = adj[c] ?? [] } }
    for (a, b) in zip(words, words.dropFirst()) {
        if let (x, y) = zip(a, b).first(where: { $0 != $1 }) {
            adj[x]!.insert(y)  // x comes before y
        } else if a.count > b.count {
            return nil  // "abc" before "ab": impossible
        }
    }
    return adj
}
```

<p class="dsa-note">C = number of neighbouring pairs compared.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Kahn on letters" time="O(C + total letters)" space="O(26 + edges)" >}}
<p><b>Idea.</b> same graph; repeatedly output a letter with no unprocessed predecessors. If not every letter comes out, there's a cycle.</p>

<ol><li>indeg from the edge sets (a Set avoids double-counting).</li><li>Queue in-degree 0 letters.</li><li>Output length == letters ? order : "".</li></ol>

```swift
func alienOrder(_ words: [String]) -> String {
    guard let adj = letterGraph(words) else { return "" }
    var indeg: [Character: Int] = [:]
    for (c, nexts) in adj {
        indeg[c, default: 0] += 0
        for d in nexts { indeg[d, default: 0] += 1 }
    }
    var q = adj.keys.filter { indeg[$0] == 0 }, head = 0
    while head < q.count {
        let c = q[head]; head += 1
        for d in adj[c]! {
            indeg[d]! -= 1
            if indeg[d] == 0 { q.append(d) }
        }
    }
    return q.count == adj.count ? String(q) : ""  // short → cycle
}
```

<p class="dsa-note">Any order of equal-indegree letters is accepted.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">["wrt", "wrf", "er", "ett", "rftt"] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pair</th><th>First difference</th><th>Edge</th></tr></thead><tbody><tr><td>wrt, wrf</td><td>t / f</td><td>t → f</td></tr><tr><td>wrf, er</td><td>w / e</td><td>w → e</td></tr><tr><td>er, ett</td><td>r / t</td><td>r → t</td></tr><tr><td>ett, rftt</td><td>e / r</td><td>e → r</td></tr><tr class="hit"><td>Kahn</td><td>w, e, r, t, f</td><td>"wertf" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS post-order</td><td>O(C + L)</td><td>O(26 + E)</td><td>Recursion</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Kahn</td><td>O(C + L)</td><td>O(26 + E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Recover an <b>unknown ordering</b> from sorted data → edges from first differences, then topological sort.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Prefix before its extension is fine; extension before prefix → "" · a single word · letters with no constraints.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#953 Verifying an Alien Dictionary · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-ii/">#210 Course Schedule II</a> · #444 Sequence Reconstruction</p></div><div class="tk hue-green"><span class="num">In one line</span><p>edge at first mismatch of neighbours; prefix trap → ""; topo sort the letters.</p></div></div>
