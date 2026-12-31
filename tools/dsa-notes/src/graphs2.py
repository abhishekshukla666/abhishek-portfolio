# Topic 24 · Graphs II: Paths and Connectivity — recovered. Overview text from the B5 book; problems from the tested part files.
import g2_a, g2_b

TOPIC = {
 "num": "24",
 "name": "Graphs II: Paths and Connectivity",
 "slug": "graphs2",
 "lead": "Five tools: topological sort orders dependencies and finds cycles; union-find tracks connectivity as edges arrive; Dijkstra (with max or min instead of + for minimax paths) and Bellman-Ford (when edges are limited) find weighted shortest paths; 0-1 BFS replaces the heap when weights are 0 or 1; a minimum spanning tree connects everything at least cost. DSU is defined in Number of Provinces, dijkstra in Network Delay Time, Heap<T> in topic 19, dirs in topic 23.",
 "subtopics": [
  {
   "name": "Topological Sort",
   "spot": "prerequisites, build orders, \"can everything be finished?\", orders recovered from sorted data.",
   "move": "count in-degrees, queue every node at 0, and pop: each pop lowers its neighbours' counts. Fewer than V popped means a cycle.",
   "template": "var indeg = [Int](repeating: 0, count: n)\nfor (u, v) in edges {\n    adj[u].append(v); indeg[v] += 1\n}\nvar q = (0..<n).filter { indeg[$0] == 0 }\nvar head = 0\nwhile head < q.count {\n    let u = q[head]; head += 1\n    for v in adj[u] {\n        indeg[v] -= 1\n        if indeg[v] == 0 { q.append(v) }\n    }\n}\n// q.count < n → cycle"
  },
  {
   "name": "Union Find",
   "spot": "count or merge groups, detect a cycle while adding edges, connectivity that grows over time.",
   "move": "DSU with path halving and union by size; union returns false when the two are already connected.",
   "template": "var dsu = DSU(n)\nfor (a, b) in edges {\n    if !dsu.union(a, b) {\n        // a and b already connected:\n        // this edge closes a cycle\n    }\n}\ndsu.count  // groups left"
  },
  {
   "name": "Shortest Path (Weighted)",
   "spot": "cheapest, fastest or most likely path where edges have different costs.",
   "move": "Dijkstra: pop the smallest distance, skip stale entries, relax neighbours. Use max/min instead of + for minimax paths; Bellman-Ford rounds when the number of edges is limited.",
   "template": "var h = Heap<(Int, Int)> { $0.0 < $1.0 }\ndist[src] = 0; h.push((0, src))\nwhile let t = h.pop() {\n    let (d, u) = t\n    if d > dist[u] { continue }  // stale\n    for (v, w) in adj[u]\n        where d + w < dist[v] {\n        dist[v] = d + w\n        h.push((d + w, v))\n    }\n}"
  },
  {
   "name": "0-1 BFS",
   "spot": "edge weights are only 0 or 1 (free moves and paid moves).",
   "move": "process one cost level at a time: 0-weight moves join the current level, 1-weight moves the next.",
   "template": "var cur = [start], k = 0\nwhile !cur.isEmpty {\n    var next: [Node] = [], i = 0\n    while i < cur.count {\n        let u = cur[i]; i += 1\n        if best[u] != k { continue }\n        // w == 0 → cur, w == 1 → next\n    }\n    cur = next; k += 1\n}"
  },
  {
   "name": "Minimum Spanning Tree",
   "spot": "connect every node at minimum total cost; questions about which edges an MST must use.",
   "move": "Kruskal: sort edges and add each one that joins two components. Prim: grow one tree by its cheapest outgoing edge.",
   "template": "var dsu = DSU(n), total = 0, used = 0\nfor e in edges.sorted(by: {\n    $0.w < $1.w\n}) where dsu.union(e.u, e.v) {\n    total += e.w; used += 1\n}\n// used == n - 1 → connected"
  }
 ]
}

_GROUPS = [g2_a.TOPO, g2_a.UNION_FIND, g2_b.WEIGHTED, g2_b.ZERO_ONE_BFS, g2_b.MST]
for _s, _g in zip(TOPIC["subtopics"], _GROUPS):
    _s["ids"] = [p["id"] for p in _g]
PROBLEMS = [p for g in _GROUPS for p in g]
