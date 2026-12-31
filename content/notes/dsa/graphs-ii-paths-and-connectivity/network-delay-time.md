---
{
 "title": "Network Delay Time",
 "lc": 743,
 "difficulty": "Medium",
 "tags": [
  "Dijkstra",
  "Bellman-Ford"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 18,
 "technique": "Shortest path to every node; answer = the farthest one",
 "description": "times[i] = [u, v, w] is a directed edge taking w time. A signal starts at node k (nodes 1 … n). Return the time until every node has it, or −1 if some neve",
 "problem": [
  "times[i] = [u, v, w] is a directed edge taking w time. A signal starts at node k (nodes 1 … n). Return the time until every node has it, or −1 if some never do.",
  "Each node receives the signal at its shortest-path distance from k, so the answer is the largest shortest distance. Weights are non-negative, so Dijkstra applies: always settle the closest unsettled node next. This topic's dijkstra helper is defined here."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; up to 6000 edges; 0 ≤ w ≤ 100."
 ],
 "example": "times = [[2,1,1],[2,3,1],[3,4,1]]\nn = 4, k = 2 → 2",
 "exampleNote": "1 and 3 at time 1, then 4 at time 2.",
 "approachCount": 2,
 "best": {
  "time": "O(E log V)",
  "space": "O(V + E)"
 },
 "prev": {
  "title": "Minimize Malware Spread",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimize-malware-spread/"
 },
 "next": {
  "title": "Cheapest Flights Within K Stops",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/cheapest-flights-within-k-stops/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Bellman-Ford" time="O(V · E)" space="O(V)" >}}
<p><b>Idea.</b> a shortest path uses at most n − 1 edges, so relaxing every edge n − 1 times finds all distances.</p>

<ol><li>dist[k] = 0, others ∞.</li><li>Repeat n − 1 times: relax every edge.</li><li>max of dist; ∞ → −1.</li></ol>

```swift
func networkDelayTime(_ times: [[Int]], _ n: Int, _ k: Int) -> Int {
    var dist = [Int](repeating: .max, count: n + 1)
    dist[k] = 0
    for _ in 1..<max(n, 2) {  // n − 1 rounds
        for t in times where dist[t[0]] != .max {
            dist[t[1]] = min(dist[t[1]], dist[t[0]] + t[2])
        }
    }
    let worst = dist[1...].max()!
    return worst == .max ? -1 : worst
}
```

<p class="dsa-note">Also works with negative weights (without negative cycles).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dijkstra with a min-heap (the helper for this topic)" time="O(E log V)" space="O(V + E)" >}}
<p><b>Idea.</b> pop the closest node; its distance is final. Relax its edges and push any improvement. Old, larger entries for a node are skipped when popped.</p>

<ol><li>adj[u] = [(v, w)].</li><li>dist = dijkstra(adj, k).</li><li>max over 1 … n; .max → −1.</li></ol>

```swift
func networkDelayTime(_ times: [[Int]], _ n: Int, _ k: Int) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n + 1)
    for t in times { adj[t[0]].append((t[1], t[2])) }
    let worst = dijkstra(adj, k)[1...].max()!
    return worst == .max ? -1 : worst
}

func dijkstra(_ adj: [[(Int, Int)]], _ src: Int) -> [Int] {
    var dist = [Int](repeating: .max, count: adj.count)
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }  // (distance, node)
    dist[src] = 0; h.push((0, src))
    while let t = h.pop() {
        let (d, u) = t
        if d > dist[u] { continue }  // stale entry
        for (v, w) in adj[u] where d + w < dist[v] {
            dist[v] = d + w; h.push((d + w, v))
        }
    }
    return dist  // .max = unreachable
}
```

<p class="dsa-note">Lazy deletion: a node may sit in the heap several times; only the smallest pop matters.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (d, u)</th><th>Relax</th><th>dist (1 2 3 4)</th></tr></thead><tbody><tr><td>(0, 2)</td><td>1 ← 1, 3 ← 1</td><td>1 0 1 ∞</td></tr><tr><td>(1, 1)</td><td>none</td><td>1 0 1 ∞</td></tr><tr><td>(1, 3)</td><td>4 ← 2</td><td>1 0 1 2</td></tr><tr class="hit"><td>(2, 4)</td><td></td><td>max = 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Bellman-Ford</td><td>O(V · E)</td><td>O(V)</td><td>Negative weights</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dijkstra</td><td>O(E log V)</td><td>O(V + E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest paths from one source with <b>non-negative weights</b> → Dijkstra (heap of (distance, node)).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Unreachable node → −1 · n = 1 → 0 · zero-weight edges.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/cheapest-flights-within-k-stops/">#787 Cheapest Flights Within K Stops</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-probability/">#1514 Path with Maximum Probability</a> · <a href="/notes/dsa/advanced-dp/number-of-ways-to-arrive-at-destination/">#1976 Number of Ways to Arrive at Destination</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>heap (d, u); skip stale; relax d + w; answer max dist.</p></div></div>
