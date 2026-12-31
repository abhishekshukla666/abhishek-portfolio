---
{
 "title": "Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree",
 "lc": 1489,
 "difficulty": "Hard",
 "tags": [
  "Kruskal",
  "Edge classification"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Minimum spanning tree",
 "weight": 34,
 "technique": "Skip an edge → worse? critical. Force it → same? pseudo-critical",
 "description": "Return the indices of critical edges (in every MST) and pseudo-critical edges (in some but not all MSTs) of a weighted undirected graph.",
 "problem": [
  "Return the indices of critical edges (in every MST) and pseudo-critical edges (in some but not all MSTs) of a weighted undirected graph.",
  "Compute the MST weight once. An edge is critical if building the MST without it costs more or fails to connect. Otherwise it's pseudo-critical if forcing it in first still achieves the optimal weight."
 ],
 "constraints": [
  "2 ≤ n ≤ 100; 1 ≤ edges ≤ min(200, n(n − 1)/2); the graph is connected."
 ],
 "example": "n = 5, edges =\n[[0,1,1],[1,2,1],[2,3,2],[0,3,2],\n [0,4,3],[3,4,3],[1,4,6]]\n→ [[0, 1], [2, 3, 4, 5]]",
 "exampleNote": "Edge 6 (weight 6) is in no MST.",
 "approachCount": 1,
 "best": {
  "time": "O(E² α(n))",
  "space": "O(n + E)"
 },
 "prev": {
  "title": "Optimize Water Distribution in a Village",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/optimize-water-distribution-in-a-village/"
 },
 "next": {
  "title": "Maximize Spanning Tree Stability with Upgrades",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/maximize-spanning-tree-stability-with-upgrades/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Optimal" hue="green" title="Kruskal with one edge skipped or forced" time="O(E² α(n))" space="O(n + E)" >}}
<p><b>Idea.</b> mst(skip, force) runs Kruskal over the sorted edges, optionally adding one edge first or leaving one out, and returns ∞ if the result isn't connected.</p>

<ol><li>base = mst(−1, −1).</li><li>mst(skip: i) &gt; base → critical.</li><li>Else mst(force: i) == base → pseudo-critical.</li></ol>

```swift
func findCriticalAndPseudoCriticalEdges(
    _ n: Int, _ edges: [[Int]]
) -> [[Int]] {
    let order = edges.indices.sorted { edges[$0][2] < edges[$1][2] }
    func mst(skip: Int = -1, force: Int = -1) -> Int {
        var dsu = DSU(n), total = 0
        if force >= 0 {
            dsu.union(edges[force][0], edges[force][1])
            total += edges[force][2]
        }
        for i in order where i != skip
        && dsu.union(edges[i][0], edges[i][1]) {
            total += edges[i][2]
        }
        return dsu.count == 1 ? total : .max  // .max = disconnected
    }
    let base = mst()
    var critical: [Int] = [], pseudo: [Int] = []
    for i in edges.indices {
        if mst(skip: i) > base { critical.append(i) }
        else if mst(force: i) == base { pseudo.append(i) }
    }
    return [critical, pseudo]
}
```

<p class="dsa-note">E ≤ 200 makes E Kruskal runs cheap.</p><p class="dsa-why"><b>Why it works:</b> an edge in every MST is exactly one whose removal raises the optimum. An edge in at least one MST is one that can be forced in without raising it. A faster method groups equal weights and finds bridges, but E ≤ 200 makes this unnecessary.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · base MST weight = 7</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Edge</th><th>Skip it</th><th>Force it</th><th>Class</th></tr></thead><tbody><tr><td>0 (0–1, 1)</td><td>8</td><td></td><td>critical</td></tr><tr><td>1 (1–2, 1)</td><td>8</td><td></td><td>critical</td></tr><tr><td>2, 3 (weight 2)</td><td>7</td><td>7</td><td>pseudo</td></tr><tr><td>4, 5 (weight 3)</td><td>7</td><td>7</td><td>pseudo</td></tr><tr class="hit"><td>6 (1–4, 6)</td><td>7</td><td>10</td><td>neither ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr class="hit"><td><span class="dsa-dot hue-green"></span>Skip / force Kruskal</td><td>O(E² α)</td><td>O(n + E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Is this edge in every / some MST?" → compare MST weight with the edge <b>removed</b> and <b>forced</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All weights equal → many pseudo-critical · bridges are always critical · a tree input → all critical.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/min-cost-to-connect-all-points/">#1584 Min Cost to Connect All Points</a> · <a href="/notes/dsa/graphs-iii-advanced/critical-connections-in-a-network/">#1192 Critical Connections in a Network</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/connecting-cities-with-minimum-cost/">#1135 Connecting Cities With Minimum Cost</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>base = mst(); skip i raises it → critical; else force i keeps it → pseudo.</p></div></div>
