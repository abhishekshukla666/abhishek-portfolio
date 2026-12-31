# Topic 23 · Graphs I: Traversal (AlgoMaster AM-600, sub-topic layout). 24 problems.
import gr_a, gr_b

TOPIC = {
    "num": "23",
    "name": "Graphs I: Traversal",
    "slug": "graphs1",
    "lead": "Most graph problems are a traversal in disguise: a grid is a graph whose cells link to their four neighbours, and a set of states (lock combinations, words, board squares) is a graph whose edges are the allowed moves. <b>DFS</b> explores and labels connected pieces; <b>BFS</b> visits nodes in order of distance, so it finds shortest paths when every step costs the same. Mark a node visited when you queue it, never later, so it can't enter the queue twice. Grid code below uses <code>let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]</code>; queues are arrays with a head index, and <code>Heap&lt;T&gt;</code> is the struct from topic 19.",
    "subtopics": [
        {"name": "Grid DFS",
         "spot": "islands, regions, flood fills: connected cells in a matrix.",
         "move": "scan the grid; on each unvisited cell, flood its whole component, marking cells by overwriting them (or with a seen grid).",
         "template": """func fill(_ r: Int, _ c: Int) {
    guard r >= 0, r < m, c >= 0, c < n,
          g[r][c] == 1 else { return }
    g[r][c] = 0  // mark visited
    for (dr, dc) in dirs {
        fill(r + dr, c + dc)
    }
}""",
         "ids": [p["id"] for p in gr_a.GRID_DFS]},
        {"name": "Graph DFS",
         "spot": "adjacency lists, trees given as parent or id arrays, deep copies, path enumeration.",
         "move": "build the adjacency (or id → node map) first, then DFS/BFS; keep a visited map whenever cycles are possible.",
         "template": """var adj = [[Int]](repeating: [],
                  count: n)
for (u, v) in edges {
    adj[u].append(v)
}
var seen = Set<Int>()
func dfs(_ u: Int) {
    guard seen.insert(u).inserted
    else { return }
    for v in adj[u] { dfs(v) }
}""",
         "ids": [p["id"] for p in gr_a.GRAPH_DFS]},
        {"name": "BFS Shortest Path (Unweighted)",
         "spot": "fewest steps, minutes, moves or transformations, where every step costs the same.",
         "move": "queue the start (or every source at once), process one level per step, mark when queued; the first time you reach the goal is optimal.",
         "template": """var q = [start], head = 0, steps = 0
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
}""",
         "ids": [p["id"] for p in gr_b.BFS_SP]},
        {"name": "Cycle Detection and Bipartite",
         "spot": "split nodes into two groups with every edge crossing, or detect an odd cycle.",
         "move": "two-colour each component with BFS or DFS; an edge whose ends share a colour means it's impossible.",
         "template": """var color = [Int](repeating: -1,
                  count: n)
// in BFS from u, for each v:
if color[v] == -1 {
    color[v] = 1 - color[u]
} else if color[v] == color[u] {
    return false  // odd cycle
}""",
         "ids": [p["id"] for p in gr_b.CYCLE]},
    ],
}

PROBLEMS = gr_a.GRID_DFS + gr_a.GRAPH_DFS + gr_b.BFS_SP + gr_b.CYCLE
