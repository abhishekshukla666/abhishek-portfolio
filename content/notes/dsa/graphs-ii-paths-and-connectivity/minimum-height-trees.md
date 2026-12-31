---
{
 "title": "Minimum Height Trees",
 "lc": 310,
 "difficulty": "Medium",
 "tags": [
  "Leaf trimming",
  "Tree centre"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Topological sort",
 "weight": 6,
 "technique": "Peel leaves layer by layer; the last one or two are the centres",
 "description": "A tree of n nodes (as edges) can be rooted anywhere. Return every root that gives the minimum height.",
 "problem": [
  "A tree of n nodes (as edges) can be rooted anywhere. Return every root that gives the minimum height.",
  "The best roots sit in the middle of the longest path, so there are one or two of them. Peel away all current leaves at once, repeatedly, like an onion; the last one or two nodes left are the centres."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 · 10⁴; the input is a valid tree."
 ],
 "example": "n = 6, [[3, 0], [3, 1], [3, 2],\n        [3, 4], [5, 4]] → [3, 4]\nn = 4, [[1, 0], [1, 2], [1, 3]] → [1]",
 "exampleNote": "In the first, the longest path 0 – 3 – 4 – 5 has two middle nodes.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Find Eventual Safe States",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/find-eventual-safe-states/"
 },
 "next": {
  "title": "Alien Dictionary",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/alien-dictionary/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS height from every root" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> root the tree at each node, BFS to find the height, keep the roots with the minimum.</p>

<ol><li>For each s: BFS distances; height = max.</li><li>Return all s with the smallest height.</li></ol>

```swift
func findMinHeightTrees(_ n: Int, _ edges: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    let heights = (0..<n).map { s -> Int in
        var d = [Int](repeating: -1, count: n), q = [s], head = 0
        d[s] = 0
        while head < q.count {
            let u = q[head]; head += 1
            for v in adj[u] where d[v] < 0 { d[v] = d[u] + 1; q.append(v) }
        }
        return d.max()!
    }
    let best = heights.min()!
    return (0..<n).filter { heights[$0] == best }
}
```

<p class="dsa-note">Clear, but too slow for 2 · 10⁴ nodes.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Trim leaves until one or two remain" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> track each node's degree. Remove all degree-1 nodes together; their neighbours that drop to degree 1 form the next layer. Stop when at most two nodes are left.</p>

<ol><li>n == 1 → [0].</li><li>leaves = degree-1 nodes; left = n.</li><li>While left &gt; 2: remove the layer; collect new leaves.</li><li>Return the final layer.</li></ol>

```swift
func findMinHeightTrees(_ n: Int, _ edges: [[Int]]) -> [Int] {
    if n == 1 { return [0] }
    var adj = [[Int]](repeating: [], count: n)
    var degree = [Int](repeating: 0, count: n)
    for e in edges {
        adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
        degree[e[0]] += 1; degree[e[1]] += 1
    }
    var leaves = (0..<n).filter { degree[$0] == 1 }, left = n
    while left > 2 {  // peel one layer
        left -= leaves.count
        var next: [Int] = []
        for u in leaves {
            for v in adj[u] {
                degree[v] -= 1
                if degree[v] == 1 { next.append(v) }
            }
        }
        leaves = next
    }
    return leaves
}
```

<p class="dsa-note">Degrees replace actually deleting edges.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 6, star at 3 plus 4 – 5 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>left</th><th>Leaves removed</th><th>New leaves</th></tr></thead><tbody><tr><td>6</td><td>0, 1, 2, 5</td><td>4 (degree 1)… and 3? degree 2</td></tr><tr class="hit"><td>2</td><td>stop</td><td>[3, 4] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS from every root</td><td>O(n²)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Leaf trimming</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Best root / centre of a tree → <b>trim leaves in layers</b> (Kahn on degrees); 1 or 2 nodes remain.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → [0] · n = 2 → both · a path of even length → two centres.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/longest-path-with-different-adjacent-characters/">#2246 Longest Path With Different Adjacent Characters</a> · #1245 Tree Diameter · <a href="/notes/dsa/advanced-dp/sum-of-distances-in-tree/">#834 Sum of Distances in Tree</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>remove all degree-1 nodes per round until ≤ 2 nodes remain; those are the answer.</p></div></div>
