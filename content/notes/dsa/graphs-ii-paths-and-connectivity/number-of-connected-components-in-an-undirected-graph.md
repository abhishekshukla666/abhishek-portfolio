---
{
 "title": "Number of Connected Components in an Undirected Graph",
 "lc": 323,
 "difficulty": "Medium",
 "tags": [
  "Union-find",
  "DFS",
  "Premium"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Union find",
 "weight": 10,
 "technique": "n minus successful unions",
 "description": "Given n nodes and an edge list of an undirected graph, return the number of connected components.",
 "problem": [
  "Given n nodes and an edge list of an undirected graph, return the number of connected components.",
  "The same component count as Number of Provinces, but from an edge list. With union-find, every edge that joins two different components reduces the count by one."
 ],
 "constraints": [
  "1 ≤ n ≤ 2000; up to 5000 edges; no repeated edges.",
  "LeetCode Premium problem."
 ],
 "example": "n = 5, [[0, 1], [1, 2], [3, 4]] → 2\nn = 5, [[0, 1], [1, 2], [2, 3], [3, 4]] → 1",
 "exampleNote": "{0, 1, 2} and {3, 4}.",
 "approachCount": 2,
 "best": {
  "time": "O(E α(V))",
  "space": "O(V)"
 },
 "prev": {
  "title": "Number of Provinces",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/number-of-provinces/"
 },
 "next": {
  "title": "Graph Valid Tree",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/graph-valid-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Adjacency lists + DFS" time="O(V + E)" space="O(V + E)" >}}
<p><b>Idea.</b> build adjacency lists, then count how many DFS starts are needed to cover every node.</p>

<ol><li>adj from edges.</li><li>Each unvisited node → count += 1; iterative DFS.</li></ol>

```swift
func countComponents(_ n: Int, _ edges: [[Int]]) -> Int {
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    var seen = [Bool](repeating: false, count: n), count = 0
    for s in 0..<n where !seen[s] {
        count += 1
        var stack = [s]
        seen[s] = true
        while let u = stack.popLast() {
            for v in adj[u] where !seen[v] { seen[v] = true; stack.append(v) }
        }
    }
    return count
}
```

<p class="dsa-note">Iterative DFS avoids deep recursion.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Union-find" time="O(E α(V))" space="O(V)" >}}
<p><b>Idea.</b> union both ends of every edge; the DSU's count is the answer.</p>

<ol><li>DSU(n); union each edge.</li><li>Return dsu.count.</li></ol>

```swift
func countComponents(_ n: Int, _ edges: [[Int]]) -> Int {
    var dsu = DSU(n)
    for e in edges { dsu.union(e[0], e[1]) }
    return dsu.count
}
```

<p class="dsa-note">No adjacency lists needed. DSU from Number of Provinces.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 5, [[0, 1], [1, 2], [3, 4]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Edge</th><th>Merged?</th><th>count</th></tr></thead><tbody><tr><td>start</td><td></td><td>5</td></tr><tr><td>(0, 1)</td><td>yes</td><td>4</td></tr><tr><td>(1, 2)</td><td>yes</td><td>3</td></tr><tr class="hit"><td>(3, 4)</td><td>yes</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS</td><td>O(V + E)</td><td>O(V + E)</td><td>Also lists members</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Union-find</td><td>O(E α)</td><td>O(V)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Component count from an <b>edge list</b> → union-find count (or DFS starts).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No edges → n · a single node · a duplicate path between components.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/number-of-provinces/">#547 Number of Provinces</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/graph-valid-tree/">#261 Graph Valid Tree</a> · #1319 Number of Operations to Make Network Connected</p></div><div class="tk hue-green"><span class="num">In one line</span><p>count = n; each union that merges → count − 1.</p></div></div>
