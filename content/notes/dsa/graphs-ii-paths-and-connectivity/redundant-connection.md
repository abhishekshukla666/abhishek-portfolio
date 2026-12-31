---
{
 "title": "Redundant Connection",
 "lc": 684,
 "difficulty": "Medium",
 "tags": [
  "Union-find",
  "Cycle detection"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Union find",
 "weight": 12,
 "technique": "The first edge joining already-connected nodes",
 "description": "A tree of n nodes (1-indexed) had one extra edge added. Return the edge whose removal leaves a tree; if several qualify, the one that appears last in the i",
 "problem": [
  "A tree of n nodes (1-indexed) had one extra edge added. Return the edge whose removal leaves a tree; if several qualify, the one that appears last in the input.",
  "Add edges in order. The first edge whose two ends are already connected closes the cycle, and it is also the last cycle edge in the input, because before it the graph was still a forest."
 ],
 "constraints": [
  "3 ≤ n ≤ 1000; edges.length == n."
 ],
 "example": "[[1, 2], [1, 3], [2, 3]] → [2, 3]\n[[1,2],[2,3],[3,4],[1,4],[1,5]] → [1, 4]",
 "exampleNote": "Second: 1 – 2 – 3 – 4 – 1 is the cycle.",
 "approachCount": 2,
 "best": {
  "time": "O(n α(n))",
  "space": "O(n)"
 },
 "prev": {
  "title": "Graph Valid Tree",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/graph-valid-tree/"
 },
 "next": {
  "title": "Accounts Merge",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/accounts-merge/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS before adding each edge" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> before adding (u, v), search the graph built so far: if u already reaches v, this edge is redundant.</p>

<ol><li>For each edge: DFS from u in the current graph.</li><li>Reaches v → return the edge.</li><li>Else add it.</li></ol>

```swift
func findRedundantConnection(_ edges: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: edges.count + 1)
    for e in edges {
        var seen: Set = [e[0]], stack = [e[0]]
        while let x = stack.popLast() {
            if x == e[1] { return e }  // already connected
            for y in adj[x] where seen.insert(y).inserted {
                stack.append(y)
            }
        }
        adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
    }
    return []
}
```

<p class="dsa-note">A full search per edge.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Union-find: first failed union" time="O(n α(n))" space="O(n)" >}}
<p><b>Idea.</b> union each edge; the one whose union fails (ends already in one set) is the answer.</p>

<ol><li>DSU(n + 1) for 1-indexed nodes.</li><li>union fails → return that edge.</li></ol>

```swift
func findRedundantConnection(_ edges: [[Int]]) -> [Int] {
    var dsu = DSU(edges.count + 1)
    for e in edges where !dsu.union(e[0], e[1]) {
        return e  // its ends were already connected
    }
    return []
}
```

<p class="dsa-note">DSU from Number of Provinces.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1,2],[2,3],[3,4],[1,4],[1,5]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Edge</th><th>union</th><th>Sets after</th></tr></thead><tbody><tr><td>[1, 2]</td><td>merge</td><td>{1, 2}</td></tr><tr><td>[2, 3]</td><td>merge</td><td>{1, 2, 3}</td></tr><tr><td>[3, 4]</td><td>merge</td><td>{1, 2, 3, 4}</td></tr><tr class="hit"><td>[1, 4]</td><td>fails</td><td>return [1, 4] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS per edge</td><td>O(n²)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Union-find</td><td>O(n α)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Find the edge that <b>creates a cycle</b> in an undirected graph → first failed union.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>The extra edge is the last one · the cycle is a triangle · long cycle.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#685 Redundant Connection II · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/graph-valid-tree/">#261 Graph Valid Tree</a> · #1319 Number of Operations to Make Network Connected</p></div><div class="tk hue-green"><span class="num">In one line</span><p>for e in edges: if !union(e) return e.</p></div></div>
