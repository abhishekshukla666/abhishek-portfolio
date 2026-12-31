---
{
 "title": "Minimum Cost Path with Edge Reversals",
 "lc": 3650,
 "difficulty": "Medium",
 "tags": [
  "Dijkstra",
  "Graph modelling"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 26,
 "technique": "Add each reversed edge with cost 2w",
 "description": "A directed graph has edges [u, v, w]. At a node you may reverse one of its incoming edges and immediately use it, at cost 2w. Return the minimum cost from ",
 "problem": [
  "A directed graph has edges [u, v, w]. At a node you may reverse one of its incoming edges and immediately use it, at cost 2w. Return the minimum cost from node 0 to node n − 1, or −1.",
  "Reversing u → v to travel v → u is just another option with cost 2w. Add every such reversed edge to the graph up front; a shortest path never revisits a node, so each switch is used at most once, and plain Dijkstra on the augmented graph gives the answer."
 ],
 "constraints": [
  "2 ≤ n ≤ 5 · 10⁴; up to 10⁵ edges; 1 ≤ w ≤ 1000."
 ],
 "example": "n = 4\nedges = [[0,1,3],[3,1,1],[2,3,4],[0,2,2]]\n→ 5",
 "exampleNote": "0 → 1 (3), then reverse 3 → 1 and use it from 1 (2 · 1).",
 "approachCount": 2,
 "best": {
  "time": "O(E log V)",
  "space": "O(V + E)"
 },
 "prev": {
  "title": "Minimum Cost to Convert String I",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-cost-to-convert-string-i/"
 },
 "next": {
  "title": "Swim in Rising Water",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/swim-in-rising-water/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Bellman-Ford on the augmented graph" time="O(V · E)" space="O(V + E)" >}}
<p><b>Idea.</b> add (v, u, 2w) for every edge and relax all edges n − 1 times.</p>

<ol><li>aug = edges + reversed edges at 2w.</li><li>n − 1 rounds of relaxation.</li><li>dist[n − 1] or −1.</li></ol>

```swift
func minCost(_ n: Int, _ edges: [[Int]]) -> Int {
    let aug = edges.map { ($0[0], $0[1], $0[2]) }
        + edges.map { ($0[1], $0[0], 2 * $0[2]) }  // reversals
    var dist = [Int](repeating: .max, count: n)
    dist[0] = 0
    for _ in 1..<n {
        for (u, v, w) in aug where dist[u] != .max {
            dist[v] = min(dist[v], dist[u] + w)
        }
    }
    return dist[n - 1] == .max ? -1 : dist[n - 1]
}
```

<p class="dsa-note">Fine for small graphs only.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dijkstra with reversed edges" time="O(E log V)" space="O(V + E)" >}}
<p><b>Idea.</b> build adjacency with u → v (w) and v → u (2w), then run the dijkstra helper from 0.</p>

<ol><li>adj[u] += (v, w); adj[v] += (u, 2w).</li><li>d = dijkstra(adj, 0)[n − 1].</li><li>.max → −1.</li></ol>

```swift
func minCost(_ n: Int, _ edges: [[Int]]) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n)
    for e in edges {
        adj[e[0]].append((e[1], e[2]))
        adj[e[1]].append((e[0], 2 * e[2]))  // use it reversed
    }
    let d = dijkstra(adj, 0)[n - 1]
    return d == .max ? -1 : d
}
```

<p class="dsa-note">All weights are positive, so Dijkstra is safe.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (d, u)</th><th>Relax</th><th>dist (0 1 2 3)</th></tr></thead><tbody><tr><td>(0, 0)</td><td>1 ← 3, 2 ← 2</td><td>0 3 2 ∞</td></tr><tr><td>(2, 2)</td><td>3 ← 6 (2 + 4), 0 ← 6</td><td>0 3 2 6</td></tr><tr><td>(3, 1)</td><td>3 ← 5 (3 + 2·1), 0 ← 9</td><td>0 3 2 5</td></tr><tr class="hit"><td>(5, 3)</td><td></td><td>5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Bellman-Ford</td><td>O(V · E)</td><td>O(V + E)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dijkstra</td><td>O(E log V)</td><td>O(V + E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Special moves with a cost (reverse an edge, use a coupon) → <b>add them as extra edges</b> or extra state, then run Dijkstra.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No path even with reversals → −1 · cycles · parallel options.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/">#1368 Minimum Cost to Make at Least One Valid Path in a Grid</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/network-delay-time/">#743 Network Delay Time</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/minimum-weighted-subgraph-with-the-required-paths/">#2203 Minimum Weighted Subgraph</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>edge u → v (w) plus v → u (2w); Dijkstra from 0.</p></div></div>
