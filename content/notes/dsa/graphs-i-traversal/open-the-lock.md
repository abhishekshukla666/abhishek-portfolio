---
{
 "title": "Open the Lock",
 "lc": 752,
 "difficulty": "Medium",
 "tags": [
  "BFS on states",
  "Bidirectional BFS"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 17,
 "technique": "Each combination is a node with 8 neighbours",
 "description": "A lock with four wheels starts at \"0000\". One move turns one wheel up or down by one (9 ↔ 0 wraps). Avoiding every combination in deadends, return the fewe",
 "problem": [
  "A lock with four wheels starts at \"0000\". One move turns one wheel up or down by one (9 ↔ 0 wraps). Avoiding every combination in deadends, return the fewest moves to reach target, or −1.",
  "There are only 10 000 combinations, each with exactly 8 neighbours: an implicit graph. BFS from 0000 gives the fewest moves. Searching from both ends and always growing the smaller frontier meets in the middle with far fewer states."
 ],
 "constraints": [
  "1 ≤ deadends.length ≤ 500; target is not a dead end."
 ],
 "example": "deadends = [\"0201\", \"0101\", \"0102\",\n            \"1212\", \"2002\"]\ntarget = \"0202\" → 6\ndeadends = [\"8888\"], \"0009\" → 1",
 "exampleNote": "0000 → 1000 → 1100 → 1200 → 1201 → 1202 → 0202.",
 "approachCount": 2,
 "best": {
  "time": "O(10⁴ · 8)",
  "space": "O(10⁴)"
 },
 "prev": {
  "title": "Shortest Path in Binary Matrix",
  "url": "/notes/dsa/graphs-i-traversal/shortest-path-in-binary-matrix/"
 },
 "next": {
  "title": "Minimum Genetic Mutation",
  "url": "/notes/dsa/graphs-i-traversal/minimum-genetic-mutation/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS over combinations as integers" time="O(10⁴ · 8)" space="O(10⁴)" >}}
<p><b>Idea.</b> treat a combination as 0 … 9999. Dead ends start out as visited, so BFS never enters them. turns(x) changes one digit by ±1.</p>

<ol><li>seen = dead ends; 0000 dead → −1.</li><li>Level by level; x == goal → steps.</li><li>Queue unseen turns(x).</li></ol>

```swift
func openLock(_ deadends: [String], _ target: String) -> Int {
    var seen = [Bool](repeating: false, count: 10_000)
    for d in deadends { seen[Int(d)!] = true }  // never enter
    let goal = Int(target)!
    if seen[0] { return -1 }
    seen[0] = true
    var q = [0], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {  // one BFS level
            let x = q[head]; head += 1
            if x == goal { return steps }
            for y in turns(x) where !seen[y] {
                seen[y] = true; q.append(y)
            }
        }
        steps += 1
    }
    return -1
}

func turns(_ x: Int) -> [Int] {  // one wheel ±1, with wrap
    var out: [Int] = []
    for p in [1, 10, 100, 1000] {
        let d = x / p % 10
        out.append(x + ((d + 1) % 10 - d) * p)
        out.append(x + ((d + 9) % 10 - d) * p)
    }
    return out
}
```

<p class="dsa-note">Integers avoid building strings for every state.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bidirectional BFS" time="O(10⁴ · 8)" space="O(10⁴)" >}}
<p><b>Idea.</b> keep a frontier from 0000 and one from the target. Expand the smaller one by a level; if a new state is in the other frontier, the two searches have met.</p>

<ol><li>front = {0}, back = {goal}; both marked visited.</li><li>Expand the smaller; neighbour in the other set → steps + 1.</li><li>Else add unvisited neighbours to the next frontier.</li></ol>

```swift
func openLock(_ deadends: [String], _ target: String) -> Int {
    var visited = Set(deadends.map { Int($0)! })
    let goal = Int(target)!
    if visited.contains(0) { return -1 }
    if goal == 0 { return 0 }
    var front: Set = [0], back: Set = [goal], steps = 0
    visited.insert(0); visited.insert(goal)
    while !front.isEmpty && !back.isEmpty {
        if front.count > back.count { (front, back) = (back, front) }
        var next = Set<Int>()
        for x in front {
            for y in turns(x) {
                if back.contains(y) { return steps + 1 }  // met
                if visited.insert(y).inserted { next.insert(y) }
            }
        }
        front = next; steps += 1
    }
    return -1
}
```

<p class="dsa-note">Same worst case, but typically explores a fraction of the states.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the first example · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>steps</th><th>States on this level</th><th>Target?</th></tr></thead><tbody><tr><td>0</td><td>1 (0000)</td><td>no</td></tr><tr><td>1</td><td>8</td><td>no</td></tr><tr><td>2</td><td>31</td><td>no</td></tr><tr><td>3 … 5</td><td>86, 190, 356</td><td>no</td></tr><tr class="hit"><td>6</td><td>576</td><td>0202 found → 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS</td><td>O(10⁴ · 8)</td><td>O(10⁴)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bidirectional BFS</td><td>O(10⁴ · 8)</td><td>O(10⁴)</td><td>Faster in practice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fewest moves between <b>states</b> with a fixed move set → BFS on the implicit graph; known goal → bidirectional.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>0000 is a dead end → −1 · target 0000 → 0 · target fully walled in → −1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/word-ladder/">#127 Word Ladder</a> · <a href="/notes/dsa/graphs-i-traversal/minimum-genetic-mutation/">#433 Minimum Genetic Mutation</a> · #773 Sliding Puzzle</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dead ends pre-visited; BFS levels over turns(x); bidirectional: grow the smaller side.</p></div></div>
