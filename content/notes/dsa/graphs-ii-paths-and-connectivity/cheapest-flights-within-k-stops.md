---
{
 "title": "Cheapest Flights Within K Stops",
 "lc": 787,
 "difficulty": "Medium",
 "tags": [
  "Bellman-Ford",
  "Dijkstra with state"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 19,
 "technique": "Limit the number of edges, not just the cost",
 "description": "flights[i] = [from, to, price]. Return the cheapest price from src to dst using at most k stops (so at most k + 1 flights), or −1.",
 "problem": [
  "flights[i] = [from, to, price]. Return the cheapest price from src to dst using at most k stops (so at most k + 1 flights), or −1.",
  "Plain Dijkstra can settle a node through a cheap but long route and then lack stops later. Bellman-Ford naturally counts edges: after round i, dist holds the best price using at most i flights. Copy last round's values so one round adds only one flight."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; prices ≤ 10⁴; 0 ≤ k &lt; n."
 ],
 "example": "n = 4\n[[0,1,100],[1,2,100],[2,0,100],\n [1,3,600],[2,3,200]]\nsrc 0, dst 3, k = 1 → 700",
 "exampleNote": "0 → 1 → 2 → 3 costs 400 but needs 2 stops.",
 "approachCount": 2,
 "best": {
  "time": "O(k · E log(k · E))",
  "space": "O(k · E)"
 },
 "prev": {
  "title": "Network Delay Time",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/network-delay-time/"
 },
 "next": {
  "title": "Path with Maximum Probability",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-probability/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Bellman-Ford for k + 1 rounds" time="O(k · E)" space="O(n)" >}}
<p><b>Idea.</b> each round allows one more flight. Relax from a snapshot of the previous round so a single round can't chain two flights.</p>

<ol><li>dist[src] = 0.</li><li>k + 1 times: prev = dist; relax every flight from prev.</li><li>dist[dst] or −1.</li></ol>

```swift
func findCheapestPrice(_ n: Int, _ flights: [[Int]], _ src: Int,
                       _ dst: Int, _ k: Int) -> Int {
    var dist = [Int](repeating: .max, count: n)
    dist[src] = 0
    for _ in 0...k {  // round i allows i + 1 flights
        let prev = dist
        for f in flights where prev[f[0]] != .max {
            dist[f[1]] = min(dist[f[1]], prev[f[0]] + f[2])
        }
    }
    return dist[dst] == .max ? -1 : dist[dst]
}
```

<p class="dsa-note">The snapshot is what enforces the stop limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dijkstra on (cost, node, flights used)" time="O(k · E log(k · E))" space="O(k · E)" >}}
<p><b>Idea.</b> pop by cost. The first time dst is popped, it's the cheapest within the limit. A node popped again is only worth expanding if it now has used fewer flights than any earlier visit.</p>

<ol><li>Heap of (cost, node, flights).</li><li>node == dst → cost; flights == k + 1 → don't expand.</li><li>flights ≥ fewest[node] → skip; else record and push neighbours.</li></ol>

```swift
func findCheapestPrice(_ n: Int, _ flights: [[Int]], _ src: Int,
                       _ dst: Int, _ k: Int) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n)
    for f in flights { adj[f[0]].append((f[1], f[2])) }
    var fewest = [Int](repeating: .max, count: n)  // flights used
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // cost, node, e
    h.push((0, src, 0))
    while let t = h.pop() {
        let (cost, u, e) = t
        if u == dst { return cost }
        if e == k + 1 || e >= fewest[u] { continue }
        fewest[u] = e
        for (v, w) in adj[u] { h.push((cost + w, v, e + 1)) }
    }
    return -1
}
```

<p class="dsa-note">Cheaper earlier visits dominate unless they used more flights.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Round</th><th>Flights allowed</th><th>dist (0 1 2 3)</th></tr></thead><tbody><tr><td>start</td><td>0</td><td>0 ∞ ∞ ∞</td></tr><tr><td>1</td><td>1</td><td>0 100 ∞ ∞</td></tr><tr class="hit"><td>2</td><td>2</td><td>0 100 200 700 → 700 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Round 2 relaxes 2 → 3 from prev[2] = ∞, so 400 isn't possible.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Bellman-Ford k + 1</td><td>O(k · E)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dijkstra + state</td><td>O(kE log kE)</td><td>O(kE)</td><td>Large n, small k</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest path with a <b>limit on edges</b> → Bellman-Ford with a per-round snapshot.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 → direct flight only · dst unreachable · cycles in the graph.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/network-delay-time/">#743 Network Delay Time</a> · <a href="/notes/dsa/graphs-i-traversal/shortest-path-in-a-grid-with-obstacles-elimination/">#1293 Shortest Path in a Grid with Obstacles Elimination</a> · #2093 Minimum Cost to Reach City With Discounts</p></div><div class="tk hue-green"><span class="num">In one line</span><p>k + 1 rounds; relax from prev = dist copy.</p></div></div>
