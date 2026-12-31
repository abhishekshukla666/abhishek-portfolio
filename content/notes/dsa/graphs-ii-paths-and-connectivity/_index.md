---
{
 "title": "Graphs II: Paths and Connectivity",
 "layout": "dsa-chapter",
 "chapterNum": "24",
 "hue": "amber",
 "lead": "Five tools: topological sort orders dependencies and finds cycles; union-find tracks connectivity as edges arrive; Dijkstra (with max or min instead of + for minimax paths) and Bellman-Ford (when edges are limited) find weighted shortest paths; 0-1 BFS replaces the heap when weights are 0 or 1; a minimum spanning tree connects everything at least cost. DSU is defined in Number of Provinces, dijkstra in Network Delay Time, Heap<T> in chapter 19, dirs in chapter 23.",
 "subtopics": [
  {
   "name": "Topological sort",
   "id": "topological-sort",
   "count": 8
  },
  {
   "name": "Union find",
   "id": "union-find",
   "count": 9
  },
  {
   "name": "Shortest path (weighted)",
   "id": "shortest-path-weighted",
   "count": 11
  },
  {
   "name": "0-1 BFS",
   "id": "0-1-bfs",
   "count": 2
  },
  {
   "name": "Minimum spanning tree",
   "id": "minimum-spanning-tree",
   "count": 5
  }
 ],
 "count": 35,
 "description": "Five tools: topological sort orders dependencies and finds cycles; union-find tracks connectivity as edges arrive; Dijkstra (with max or min instead of + f",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Topological sort" id="topological-sort" ids="course-schedule-ii,parallel-courses,find-all-possible-recipes-from-given-supplies,course-schedule-iv,find-eventual-safe-states,minimum-height-trees,alien-dictionary,sort-items-by-groups-respecting-dependencies" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>prerequisites, build orders, "can everything be finished?", orders recovered from sorted data.</p></div><div><span class="t-label">Core move</span><p>count in-degrees, queue every node at 0, and pop: each pop lowers its neighbours' counts. Fewer than V popped means a cycle.</p></div></div>

```swift {title="Template"}
var indeg = [Int](repeating: 0, count: n)
for (u, v) in edges {
    adj[u].append(v); indeg[v] += 1
}
var q = (0..<n).filter { indeg[$0] == 0 }
var head = 0
while head < q.count {
    let u = q[head]; head += 1
    for v in adj[u] {
        indeg[v] -= 1
        if indeg[v] == 0 { q.append(v) }
    }
}
// q.count < n → cycle
```
{{< /pattern >}}

{{< pattern n="2" name="Union find" id="union-find" ids="number-of-provinces,number-of-connected-components-in-an-undirected-graph,graph-valid-tree,redundant-connection,accounts-merge,most-stones-removed-with-same-row-or-column,evaluate-division,number-of-islands-ii,minimize-malware-spread" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>count or merge groups, detect a cycle while adding edges, connectivity that grows over time.</p></div><div><span class="t-label">Core move</span><p>DSU with path halving and union by size; union returns false when the two are already connected.</p></div></div>

```swift {title="Template"}
var dsu = DSU(n)
for (a, b) in edges {
    if !dsu.union(a, b) {
        // a and b already connected:
        // this edge closes a cycle
    }
}
dsu.count  // groups left
```
{{< /pattern >}}

{{< pattern n="3" name="Shortest path (weighted)" id="shortest-path-weighted" ids="network-delay-time,cheapest-flights-within-k-stops,path-with-maximum-probability,path-with-minimum-effort,path-with-maximum-minimum-value,the-maze-ii,find-minimum-time-to-reach-last-room-i,minimum-cost-to-convert-string-i,minimum-cost-path-with-edge-reversals,swim-in-rising-water,minimum-weighted-subgraph-with-the-required-paths" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>cheapest, fastest or most likely path where edges have different costs.</p></div><div><span class="t-label">Core move</span><p>Dijkstra: pop the smallest distance, skip stale entries, relax neighbours. Use max/min instead of + for minimax paths; Bellman-Ford rounds when the number of edges is limited.</p></div></div>

```swift {title="Template"}
var h = Heap<(Int, Int)> { $0.0 < $1.0 }
dist[src] = 0; h.push((0, src))
while let t = h.pop() {
    let (d, u) = t
    if d > dist[u] { continue }  // stale
    for (v, w) in adj[u]
        where d + w < dist[v] {
        dist[v] = d + w
        h.push((d + w, v))
    }
}
```
{{< /pattern >}}

{{< pattern n="4" name="0-1 BFS" id="0-1-bfs" ids="minimum-obstacle-removal-to-reach-corner,minimum-cost-to-make-at-least-one-valid-path-in-a-grid" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>edge weights are only 0 or 1 (free moves and paid moves).</p></div><div><span class="t-label">Core move</span><p>process one cost level at a time: 0-weight moves join the current level, 1-weight moves the next.</p></div></div>

```swift {title="Template"}
var cur = [start], k = 0
while !cur.isEmpty {
    var next: [Node] = [], i = 0
    while i < cur.count {
        let u = cur[i]; i += 1
        if best[u] != k { continue }
        // w == 0 → cur, w == 1 → next
    }
    cur = next; k += 1
}
```
{{< /pattern >}}

{{< pattern n="5" name="Minimum spanning tree" id="minimum-spanning-tree" ids="min-cost-to-connect-all-points,connecting-cities-with-minimum-cost,optimize-water-distribution-in-a-village,find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree,maximize-spanning-tree-stability-with-upgrades" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>connect every node at minimum total cost; questions about which edges an MST must use.</p></div><div><span class="t-label">Core move</span><p>Kruskal: sort edges and add each one that joins two components. Prim: grow one tree by its cheapest outgoing edge.</p></div></div>

```swift {title="Template"}
var dsu = DSU(n), total = 0, used = 0
for e in edges.sorted(by: {
    $0.w < $1.w
}) where dsu.union(e.u, e.v) {
    total += e.w; used += 1
}
// used == n - 1 → connected
```
{{< /pattern >}}
