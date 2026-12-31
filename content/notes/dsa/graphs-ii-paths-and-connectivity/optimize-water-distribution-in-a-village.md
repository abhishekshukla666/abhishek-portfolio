---
{
 "title": "Optimize Water Distribution in a Village",
 "lc": 1168,
 "difficulty": "Hard",
 "tags": [
  "Minimum spanning tree",
  "Virtual node",
  "Premium"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Minimum spanning tree",
 "weight": 33,
 "technique": "A well is an edge to an imaginary water source",
 "description": "n houses: building a well in house i costs wells[i − 1]; pipes [a, b, cost] connect houses. Every house needs water from a well, directly or through pipes.",
 "problem": [
  "n houses: building a well in house i costs wells[i − 1]; pipes [a, b, cost] connect houses. Every house needs water from a well, directly or through pipes. Return the minimum total cost.",
  "Add an imaginary node 0, the water source, with an edge to every house costing that house's well. Any valid plan is then a spanning tree of nodes 0 … n, and the cheapest plan is the minimum spanning tree."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁴; up to 10⁴ pipes.",
  "LeetCode Premium problem."
 ],
 "example": "n = 3, wells = [1, 2, 2]\npipes = [[1, 2, 1], [2, 3, 1]] → 3",
 "exampleNote": "Well at house 1 (1) plus both pipes (1 + 1).",
 "approachCount": 2,
 "best": {
  "time": "O((n + P) log(n + P))",
  "space": "O(n + P)"
 },
 "prev": {
  "title": "Connecting Cities With Minimum Cost",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/connecting-cities-with-minimum-cost/"
 },
 "next": {
  "title": "Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Kruskal with a virtual well node" time="O((n + P) log(n + P))" space="O(n + P)" >}}
<p><b>Idea.</b> edges = (0, i, wells[i − 1]) for every house plus the pipes; Kruskal over n + 1 nodes.</p>

<ol><li>Add well edges from node 0.</li><li>Sort all edges by cost.</li><li>Union, summing costs.</li></ol>

```swift
func minCostToSupplyWater(_ n: Int, _ wells: [Int],
                          _ pipes: [[Int]]) -> Int {
    let edges = wells.enumerated().map { [0, $0.offset + 1, $0.element] }
        + pipes  // node 0 = the water source
    var dsu = DSU(n + 1), total = 0
    for e in edges.sorted(by: { $0[2] < $1[2] }) where dsu.union(e[0], e[1]) {
        total += e[2]
    }
    return total
}
```

<p class="dsa-note">Always connected thanks to the well edges.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Prim from the virtual node" time="O((n + P) log(n + P))" space="O(n + P)" >}}
<p><b>Idea.</b> start the tree at node 0; its edges are the wells. Grow by the cheapest edge leaving the tree.</p>

<ol><li>adj[0] gets every well edge.</li><li>Lazy Prim from node 0.</li><li>Sum the accepted edges.</li></ol>

```swift
func minCostToSupplyWater(_ n: Int, _ wells: [Int],
                          _ pipes: [[Int]]) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n + 1)
    for (i, w) in wells.enumerated() {
        adj[0].append((i + 1, w)); adj[i + 1].append((0, w))
    }
    for p in pipes {
        adj[p[0]].append((p[1], p[2])); adj[p[1]].append((p[0], p[2]))
    }
    var inTree = [Bool](repeating: false, count: n + 1), total = 0
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }
    h.push((0, 0))
    while let t = h.pop() {
        let (w, u) = t
        if inTree[u] { continue }
        inTree[u] = true; total += w
        for (v, x) in adj[u] where !inTree[v] { h.push((x, v)) }
    }
    return total
}
```

<p class="dsa-note">The first house always attaches through its well.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Edge (sorted)</th><th>union</th><th>total</th></tr></thead><tbody><tr><td>0–1 well (1)</td><td>merge</td><td>1</td></tr><tr><td>1–2 pipe (1)</td><td>merge</td><td>2</td></tr><tr><td>2–3 pipe (1)</td><td>merge</td><td>3</td></tr><tr class="hit"><td>0–2, 0–3 wells (2)</td><td>already joined</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Kruskal + virtual</td><td>O((n + P) log)</td><td>O(n + P)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prim + virtual</td><td>O((n + P) log)</td><td>O(n + P)</td><td>Adjacency style</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Each node can be "served" on its own for a price or via links → <b>virtual source node</b> + MST.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All wells cheapest · one big pipe network · duplicate pipes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/min-cost-to-connect-all-points/">#1584 Min Cost to Connect All Points</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/connecting-cities-with-minimum-cost/">#1135 Connecting Cities With Minimum Cost</a> · #2492 Minimum Score of a Path Between Two Cities</p></div><div class="tk hue-green"><span class="num">In one line</span><p>edge (0, i, well cost) for each house + pipes; MST over n + 1 nodes.</p></div></div>
