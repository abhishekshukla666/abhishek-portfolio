---
{
 "title": "Min Cost to Connect All Points",
 "lc": 1584,
 "difficulty": "Medium",
 "tags": [
  "Minimum spanning tree",
  "Prim",
  "Kruskal"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Minimum spanning tree",
 "weight": 31,
 "technique": "Complete graph with Manhattan weights → MST",
 "description": "Connect all points (with Manhattan distances as edge costs) so every point is reachable from every other. Return the minimum total cost.",
 "problem": [
  "Connect all points (with Manhattan distances as edge costs) so every point is reachable from every other. Return the minimum total cost.",
  "That's a minimum spanning tree of the complete graph. Kruskal sorts all n² edges and adds the cheapest that joins two components. Prim grows one tree, always attaching the closest outside point; with an array of best distances it runs in O(n²) without building edges at all."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; coordinates up to ±10⁶."
 ],
 "example": "[[0,0],[2,2],[3,10],[5,2],[7,0]] → 20",
 "exampleNote": "Edges 4 + 3 + 4 + 9 (one optimal tree).",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Minimum Cost to Make at Least One Valid Path in a Grid",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/"
 },
 "next": {
  "title": "Connecting Cities With Minimum Cost",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/connecting-cities-with-minimum-cost/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Kruskal over all pairs" time="O(n² log n)" space="O(n²)" >}}
<p><b>Idea.</b> list every pair with its distance, sort, and add edges that join different components until n − 1 are used.</p>

<ol><li>Build n(n − 1)/2 edges.</li><li>Sort by cost.</li><li>union succeeds → add the cost; stop at n − 1 edges.</li></ol>

```swift
func minCostConnectPoints(_ points: [[Int]]) -> Int {
    let n = points.count
    var edges: [(Int, Int, Int)] = []  // (cost, i, j)
    for i in 0..<n {
        for j in i + 1..<n {
            let d = abs(points[i][0] - points[j][0])
                + abs(points[i][1] - points[j][1])
            edges.append((d, i, j))
        }
    }
    var dsu = DSU(n), total = 0, used = 0
    for (d, i, j) in edges.sorted(by: { $0.0 < $1.0 }) where used < n - 1 {
        if dsu.union(i, j) { total += d; used += 1 }
    }
    return total
}
```

<p class="dsa-note">Half a million edges at n = 1000; sorting them dominates.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Prim with a distance array" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> best[v] = cheapest edge from the tree to v. Repeatedly take the closest point not yet in the tree, add its cost, and lower best[] through it.</p>

<ol><li>best[0] = 0, others ∞.</li><li>n times: u = argmin best among outside points.</li><li>Add best[u]; update best[v] with dist(u, v).</li></ol>

```swift
func minCostConnectPoints(_ points: [[Int]]) -> Int {
    let n = points.count
    var best = [Int](repeating: .max, count: n)  // cost to attach
    var inTree = [Bool](repeating: false, count: n), total = 0
    best[0] = 0
    for _ in 0..<n {
        var u = -1
        for v in 0..<n where !inTree[v] && (u < 0 || best[v] < best[u]) {
            u = v  // closest point outside the tree
        }
        inTree[u] = true; total += best[u]
        for v in 0..<n where !inTree[v] {
            let d = abs(points[u][0] - points[v][0])
                + abs(points[u][1] - points[v][1])
            best[v] = min(best[v], d)
        }
    }
    return total
}
```

<p class="dsa-note">Optimal for dense graphs: no heap, no edge list.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2 (points 0 … 4)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Add</th><th>Cost</th><th>Total</th></tr></thead><tbody><tr><td>0 (0,0)</td><td>0</td><td>0</td></tr><tr><td>1 (2,2)</td><td>4</td><td>4</td></tr><tr><td>3 (5,2)</td><td>3</td><td>7</td></tr><tr><td>4 (7,0)</td><td>4</td><td>11</td></tr><tr class="hit"><td>2 (3,10)</td><td>9</td><td>20 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Kruskal</td><td>O(n² log n)</td><td>O(n²)</td><td>Sparse graphs</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prim (array)</td><td>O(n²)</td><td>O(n)</td><td>Default for dense</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Connect everything at <b>minimum total cost</b> → minimum spanning tree (Prim for dense, Kruskal for sparse).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One point → 0 · duplicate coordinates (cost 0) · collinear points.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/connecting-cities-with-minimum-cost/">#1135 Connecting Cities With Minimum Cost</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/optimize-water-distribution-in-a-village/">#1168 Optimize Water Distribution</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/">#1489 Critical and Pseudo-Critical Edges</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Prim: best[] array; pick min outside; add; relax best through it.</p></div></div>
