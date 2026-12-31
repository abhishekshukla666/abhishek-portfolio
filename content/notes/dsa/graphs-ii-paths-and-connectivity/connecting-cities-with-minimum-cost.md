---
{
 "title": "Connecting Cities With Minimum Cost",
 "lc": 1135,
 "difficulty": "Medium",
 "tags": [
  "Minimum spanning tree",
  "Kruskal",
  "Prim",
  "Premium"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Minimum spanning tree",
 "weight": 32,
 "technique": "MST on an edge list; −1 if not connected",
 "description": "n cities (1 … n) and connections [x, y, cost]. Return the minimum cost to connect all cities, or −1 if impossible.",
 "problem": [
  "n cities (1 … n) and connections [x, y, cost]. Return the minimum cost to connect all cities, or −1 if impossible.",
  "A minimum spanning tree on a sparse edge list. Kruskal: sort edges, add each one that joins two components. Prim with a heap: grow from city 1, always taking the cheapest edge leaving the tree. Either way, fewer than n − 1 useful edges means the graph was disconnected."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; up to 10⁴ connections.",
  "LeetCode Premium problem."
 ],
 "example": "n = 3, [[1, 2, 5], [1, 3, 6], [2, 3, 1]] → 6\nn = 4, [[1, 2, 3], [3, 4, 4]] → -1",
 "exampleNote": "First: edges 2–3 (1) and 1–2 (5).",
 "approachCount": 2,
 "best": {
  "time": "O(E log E)",
  "space": "O(n + E)"
 },
 "prev": {
  "title": "Min Cost to Connect All Points",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/min-cost-to-connect-all-points/"
 },
 "next": {
  "title": "Optimize Water Distribution in a Village",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/optimize-water-distribution-in-a-village/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Kruskal" time="O(E log E)" space="O(n)" >}}
<p><b>Idea.</b> sort by cost; union each edge's ends if they're in different components, adding its cost.</p>

<ol><li>Sort connections by cost.</li><li>union succeeds → total += cost; used += 1.</li><li>used == n − 1 ? total : −1.</li></ol>

```swift
func minimumCost(_ n: Int, _ connections: [[Int]]) -> Int {
    var dsu = DSU(n + 1), total = 0, used = 0
    for c in connections.sorted(by: { $0[2] < $1[2] }) {
        if dsu.union(c[0], c[1]) { total += c[2]; used += 1 }
    }
    return used == n - 1 ? total : -1  // fewer → disconnected
}
```

<p class="dsa-note">DSU from Number of Provinces, sized n + 1 for 1-indexing.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Prim with a min-heap" time="O(E log E)" space="O(n + E)" >}}
<p><b>Idea.</b> start at city 1; pop the cheapest edge; if its city is new, add it and push its edges.</p>

<ol><li>Heap (0, 1).</li><li>Pop (w, u); in tree → skip; else add w, push edges of u.</li><li>All n cities reached ? total : −1.</li></ol>

```swift
func minimumCost(_ n: Int, _ connections: [[Int]]) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n + 1)
    for c in connections {
        adj[c[0]].append((c[1], c[2])); adj[c[1]].append((c[0], c[2]))
    }
    var inTree = [Bool](repeating: false, count: n + 1)
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }  // (cost, city)
    h.push((0, 1))
    var total = 0, count = 0
    while let t = h.pop() {
        let (w, u) = t
        if inTree[u] { continue }
        inTree[u] = true; total += w; count += 1
        for (v, x) in adj[u] where !inTree[v] { h.push((x, v)) }
    }
    return count == n ? total : -1
}
```

<p class="dsa-note">Lazy Prim: stale heap entries are skipped.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 3, [[1, 2, 5], [1, 3, 6], [2, 3, 1]] · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Edge (sorted)</th><th>union</th><th>total</th></tr></thead><tbody><tr><td>2–3 (1)</td><td>merge</td><td>1</td></tr><tr><td>1–2 (5)</td><td>merge</td><td>6</td></tr><tr class="hit"><td>1–3 (6)</td><td>already joined</td><td>6 → used 2 = n − 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Kruskal</td><td>O(E log E)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prim + heap</td><td>O(E log E)</td><td>O(n + E)</td><td>Adjacency input</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>MST on an <b>edge list</b> → Kruskal; check n − 1 edges for connectivity.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 0 · disconnected → −1 · parallel connections with different costs.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/min-cost-to-connect-all-points/">#1584 Min Cost to Connect All Points</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/optimize-water-distribution-in-a-village/">#1168 Optimize Water Distribution</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/">#1489 Critical and Pseudo-Critical Edges</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort edges; union adds cost; used == n − 1 ? total : −1.</p></div></div>
