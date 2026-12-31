---
{
 "title": "Is Graph Bipartite?",
 "lc": 785,
 "difficulty": "Medium",
 "tags": [
  "BFS colouring",
  "DFS",
  "Union-find"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Cycle detection and bipartite",
 "weight": 24,
 "technique": "Two-colour every component; a clash means an odd cycle",
 "description": "graph is an undirected graph as adjacency lists. Return true if its nodes can be split into two sets so every edge connects the two sets.",
 "problem": [
  "graph is an undirected graph as adjacency lists. Return true if its nodes can be split into two sets so every edge connects the two sets.",
  "Colour a node 0 and its neighbours 1, their neighbours 0, and so on. The graph is bipartite exactly when this never puts the same colour on both ends of an edge (no odd cycle). The graph may be disconnected, so start a colouring from every uncoloured node."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; no self-loops or parallel edges."
 ],
 "example": "[[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]\n→ false\n[[1, 3], [0, 2], [1, 3], [0, 2]]\n→ true",
 "exampleNote": "First: 0, 1, 2 form a triangle (an odd cycle).",
 "approachCount": 3,
 "best": {
  "time": "O((V + E) α(V))",
  "space": "O(V)"
 },
 "prev": {
  "title": "Shortest Path in a Grid with Obstacles Elimination",
  "url": "/notes/dsa/graphs-i-traversal/shortest-path-in-a-grid-with-obstacles-elimination/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS colouring" time="O(V + E)" space="O(V)" >}}
<p><b>Idea.</b> BFS each uncoloured component; give every new neighbour the opposite colour and fail if a coloured neighbour has the same one.</p>

<ol><li>color = −1 everywhere.</li><li>Uncoloured s → 0; BFS.</li><li>Neighbour −1 → 1 − colour; same colour → false.</li></ol>

```swift
func isBipartite(_ graph: [[Int]]) -> Bool {
    var color = [Int](repeating: -1, count: graph.count)
    for s in graph.indices where color[s] == -1 {  // each component
        color[s] = 0
        var q = [s], head = 0
        while head < q.count {
            let u = q[head]; head += 1
            for v in graph[u] {
                if color[v] == -1 { color[v] = 1 - color[u]; q.append(v) }
                else if color[v] == color[u] { return false }  // odd cycle
            }
        }
    }
    return true
}
```

<p class="dsa-note">Outer loop covers disconnected graphs.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="DFS colouring" time="O(V + E)" space="O(V)" >}}
<p><b>Idea.</b> paint(u, c) colours u and tries to paint each uncoloured neighbour 1 − c, failing on any clash.</p>

<ol><li>paint(u, c): color[u] = c.</li><li>Neighbour with c → false; uncoloured → paint(v, 1 − c).</li><li>Every uncoloured node starts a paint.</li></ol>

```swift
func isBipartite(_ graph: [[Int]]) -> Bool {
    var color = [Int](repeating: -1, count: graph.count)
    func paint(_ u: Int, _ c: Int) -> Bool {
        color[u] = c
        for v in graph[u] {
            if color[v] == c { return false }
            if color[v] == -1 && !paint(v, 1 - c) { return false }
        }
        return true
    }
    return graph.indices.allSatisfy { color[$0] != -1 || paint($0, 0) }
}
```

<p class="dsa-note">Recursion depth ≤ V = 100.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Union-find: a node's neighbours share a side" time="O((V + E) α(V))" space="O(V)" >}}
<p><b>Idea.</b> all neighbours of u must be on the same side, and u on the other. Union every neighbour with the first one; if u ever ends up in the same set as a neighbour, it's not bipartite.</p>

<ol><li>find with path halving.</li><li>For each edge (u, v): find(u) == find(v) → false.</li><li>Union v with graph[u][0].</li></ol>

```swift
func isBipartite(_ graph: [[Int]]) -> Bool {
    var parent = Array(graph.indices)
    func find(_ x: Int) -> Int {
        var x = x
        while parent[x] != x { parent[x] = parent[parent[x]]; x = parent[x] }
        return x
    }
    for u in graph.indices {
        for v in graph[u] {
            if find(u) == find(v) { return false }  // same side
            parent[find(v)] = find(graph[u][0])  // neighbours together
        }
    }
    return true
}
```

<p class="dsa-note">Union-find is covered fully in Graphs II.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]] · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>Neighbours</th><th>Colours after</th><th>Result</th></tr></thead><tbody><tr><td>0 (0)</td><td>1, 2, 3</td><td>1 → 1, 2 → 1, 3 → 1</td><td></td></tr><tr class="hit"><td>1 (1)</td><td>0 ok, 2 (1)</td><td></td><td>clash → false ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS colouring</td><td>O(V + E)</td><td>O(V)</td><td>Best general choice</td></tr><tr><td><span class="dsa-dot hue-amber"></span>DFS colouring</td><td>O(V + E)</td><td>O(V)</td><td>Short code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Union-find</td><td>O((V + E) α)</td><td>O(V)</td><td>Edges arrive online</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Split into two groups with no edge inside a group" → <b>two-colouring</b> by BFS/DFS; clash = odd cycle.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Disconnected graph · isolated nodes · a single edge → true.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#886 Possible Bipartition · #1042 Flower Planting With No Adjacent · #207 Course Schedule</p></div><div class="tk hue-green"><span class="num">In one line</span><p>colour BFS from each uncoloured node; neighbour same colour → false.</p></div></div>
