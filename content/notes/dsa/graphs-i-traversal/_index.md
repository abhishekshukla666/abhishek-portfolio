---
{
 "title": "Graphs I: Traversal",
 "layout": "dsa-chapter",
 "chapterNum": "23",
 "hue": "amber",
 "lead": "Most graph problems are a traversal in disguise: a grid is a graph whose cells link to their four neighbours, and a set of states (lock combinations, words, board squares) is a graph whose edges are the allowed moves. <b>DFS</b> explores and labels connected pieces; <b>BFS</b> visits nodes in order of distance, so it finds shortest paths when every step costs the same. Mark a node visited when you queue it, never later, so it can't enter the queue twice. Grid code below uses <code>let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]</code>; queues are arrays with a head index, and <code>Heap&lt;T&gt;</code> is the struct from chapter 19.",
 "subtopics": [
  {
   "name": "Grid DFS",
   "id": "grid-dfs",
   "count": 7
  },
  {
   "name": "Graph DFS",
   "id": "graph-dfs",
   "count": 5
  },
  {
   "name": "BFS shortest path (unweighted)",
   "id": "bfs-shortest-path-unweighted",
   "count": 11
  },
  {
   "name": "Cycle detection and bipartite",
   "id": "cycle-detection-and-bipartite",
   "count": 1
  }
 ],
 "count": 24,
 "description": "Most graph problems are a traversal in disguise: a grid is a graph whose cells link to their four neighbours, and a set of states (lock combinations, words",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Grid DFS" id="grid-dfs" ids="flood-fill,number-of-islands,number-of-enclaves,surrounded-regions,pacific-atlantic-water-flow,number-of-distinct-islands,making-a-large-island" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>islands, regions, flood fills: connected cells in a matrix.</p></div><div><span class="t-label">Core move</span><p>scan the grid; on each unvisited cell, flood its whole component, marking cells by overwriting them (or with a seen grid).</p></div></div>

```swift {title="Template"}
func fill(_ r: Int, _ c: Int) {
    guard r >= 0, r < m, c >= 0, c < n,
          g[r][c] == 1 else { return }
    g[r][c] = 0  // mark visited
    for (dr, dc) in dirs {
        fill(r + dr, c + dc)
    }
}
```
{{< /pattern >}}

{{< pattern n="2" name="Graph DFS" id="graph-dfs" ids="clone-graph,all-paths-from-source-to-target,employee-importance,time-needed-to-inform-all-employees,longest-path-with-different-adjacent-characters" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>adjacency lists, trees given as parent or id arrays, deep copies, path enumeration.</p></div><div><span class="t-label">Core move</span><p>build the adjacency (or id → node map) first, then DFS/BFS; keep a visited map whenever cycles are possible.</p></div></div>

```swift {title="Template"}
var adj = [[Int]](repeating: [],
                  count: n)
for (u, v) in edges {
    adj[u].append(v)
}
var seen = Set<Int>()
func dfs(_ u: Int) {
    guard seen.insert(u).inserted
    else { return }
    for v in adj[u] { dfs(v) }
}
```
{{< /pattern >}}

{{< pattern n="3" name="BFS shortest path (unweighted)" id="bfs-shortest-path-unweighted" ids="rotting-oranges,01-matrix,walls-and-gates,shortest-path-in-binary-matrix,open-the-lock,minimum-genetic-mutation,minimum-knight-moves,snakes-and-ladders,word-ladder,bus-routes,shortest-path-in-a-grid-with-obstacles-elimination" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>fewest steps, minutes, moves or transformations, where every step costs the same.</p></div><div><span class="t-label">Core move</span><p>queue the start (or every source at once), process one level per step, mark when queued; the first time you reach the goal is optimal.</p></div></div>

```swift {title="Template"}
var q = [start], head = 0, steps = 0
seen.insert(start)
while head < q.count {
    for _ in head..<q.count {
        let u = q[head]; head += 1
        if u == goal { return steps }
        for v in next(u)
        where seen.insert(v).inserted {
            q.append(v)
        }
    }
    steps += 1
}
```
{{< /pattern >}}

{{< pattern n="4" name="Cycle detection and bipartite" id="cycle-detection-and-bipartite" ids="is-graph-bipartite" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>split nodes into two groups with every edge crossing, or detect an odd cycle.</p></div><div><span class="t-label">Core move</span><p>two-colour each component with BFS or DFS; an edge whose ends share a colour means it's impossible.</p></div></div>

```swift {title="Template"}
var color = [Int](repeating: -1,
                  count: n)
// in BFS from u, for each v:
if color[v] == -1 {
    color[v] = 1 - color[u]
} else if color[v] == color[u] {
    return false  // odd cycle
}
```
{{< /pattern >}}
