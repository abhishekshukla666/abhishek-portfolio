# Topic 24 · Graphs II, part B: Weighted shortest paths, 0-1 BFS, Minimum Spanning Tree (18 problems).
# Tested in /home/claude/tests/g2_ports_c.py. Heap<T> from topic 19, DSU from Number of Provinces.

DIJKSTRA_CODE = """func dijkstra(_ adj: [[(Int, Int)]], _ src: Int) -> [Int] {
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
}"""

NETWORK_DELAY = {
 "id": "network-delay-time", "lc": 743, "title": "Network Delay Time", "diff": "Medium",
 "tags": ["Dijkstra", "Bellman-Ford"], "tech": "Shortest path to every node; answer = the farthest one",
 "problem": ["times[i] = [u, v, w] is a directed edge taking w time. A signal starts at node k (nodes 1 … n). Return the time until every node has it, or −1 if some never do.",
             "Each node receives the signal at its shortest-path distance from k, so the answer is the largest shortest distance. Weights are non-negative, so Dijkstra applies: always settle the closest unsettled node next. This topic's dijkstra helper is defined here."],
 "bullets": ["1 ≤ n ≤ 100; up to 6000 edges; 0 ≤ w ≤ 100."],
 "example": "times = [[2,1,1],[2,3,1],[3,4,1]]\nn = 4, k = 2 → 2",
 "example_note": "1 and 3 at time 1, then 4 at time 2.",
 "approaches": [
  {"title": "Bellman-Ford", "time": "O(V · E)", "space": "O(V)",
   "intuition": "a shortest path uses at most n − 1 edges, so relaxing every edge n − 1 times finds all distances.",
   "steps": ["dist[k] = 0, others ∞.", "Repeat n − 1 times: relax every edge.", "max of dist; ∞ → −1."],
   "note": "Also works with negative weights (without negative cycles).",
   "code": """func networkDelayTime(_ times: [[Int]], _ n: Int, _ k: Int) -> Int {
    var dist = [Int](repeating: .max, count: n + 1)
    dist[k] = 0
    for _ in 1..<max(n, 2) {  // n − 1 rounds
        for t in times where dist[t[0]] != .max {
            dist[t[1]] = min(dist[t[1]], dist[t[0]] + t[2])
        }
    }
    let worst = dist[1...].max()!
    return worst == .max ? -1 : worst
}"""},
  {"title": "Dijkstra with a min-heap (the helper for this topic)", "time": "O(E log V)", "space": "O(V + E)",
   "intuition": "pop the closest node; its distance is final. Relax its edges and push any improvement. Old, larger entries for a node are skipped when popped.",
   "steps": ["adj[u] = [(v, w)].", "dist = dijkstra(adj, k).", "max over 1 … n; .max → −1."],
   "note": "Lazy deletion: a node may sit in the heap several times; only the smallest pop matters.",
   "code": """func networkDelayTime(_ times: [[Int]], _ n: Int, _ k: Int) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n + 1)
    for t in times { adj[t[0]].append((t[1], t[2])) }
    let worst = dijkstra(adj, k)[1...].max()!
    return worst == .max ? -1 : worst
}

""" + DIJKSTRA_CODE},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Pop (d, u)", "Relax", "dist (1 2 3 4)"],
  "rows": [["(0, 2)","1 ← 1, 3 ← 1","1 0 1 ∞"],["(1, 1)","none","1 0 1 ∞"],["(1, 3)","4 ← 2","1 0 1 2"],["(2, 4)","","max = 2 ✓"]],
  "hit": 3},
 "side": [["Bellman-Ford", "O(V · E)", "O(V)", "Negative weights"],
          ["Dijkstra", "O(E log V)", "O(V + E)", "Default answer"]],
 "trigger": "Shortest paths from one source with <b>non-negative weights</b> → Dijkstra (heap of (distance, node)).",
 "edges": "Unreachable node → −1 · n = 1 → 0 · zero-weight edges.",
 "related": "#787 Cheapest Flights Within K Stops · #1514 Path with Maximum Probability · #1976 Number of Ways to Arrive at Destination",
 "recall": "heap (d, u); skip stale; relax d + w; answer max dist.",
}

CHEAPEST = {
 "id": "cheapest-flights-k-stops", "lc": 787, "title": "Cheapest Flights Within K Stops", "diff": "Medium",
 "tags": ["Bellman-Ford", "Dijkstra with state"], "tech": "Limit the number of edges, not just the cost",
 "problem": ["flights[i] = [from, to, price]. Return the cheapest price from src to dst using at most k stops (so at most k + 1 flights), or −1.",
             "Plain Dijkstra can settle a node through a cheap but long route and then lack stops later. Bellman-Ford naturally counts edges: after round i, dist holds the best price using at most i flights. Copy last round's values so one round adds only one flight."],
 "bullets": ["1 ≤ n ≤ 100; prices ≤ 10⁴; 0 ≤ k &lt; n."],
 "example": "n = 4\n[[0,1,100],[1,2,100],[2,0,100],\n [1,3,600],[2,3,200]]\nsrc 0, dst 3, k = 1 → 700",
 "example_note": "0 → 1 → 2 → 3 costs 400 but needs 2 stops.",
 "approaches": [
  {"title": "Bellman-Ford for k + 1 rounds", "time": "O(k · E)", "space": "O(n)",
   "intuition": "each round allows one more flight. Relax from a snapshot of the previous round so a single round can't chain two flights.",
   "steps": ["dist[src] = 0.", "k + 1 times: prev = dist; relax every flight from prev.", "dist[dst] or −1."],
   "note": "The snapshot is what enforces the stop limit.",
   "code": """func findCheapestPrice(_ n: Int, _ flights: [[Int]], _ src: Int,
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
}"""},
  {"title": "Dijkstra on (cost, node, flights used)", "time": "O(k · E log(k · E))", "space": "O(k · E)",
   "intuition": "pop by cost. The first time dst is popped, it's the cheapest within the limit. A node popped again is only worth expanding if it now has used fewer flights than any earlier visit.",
   "steps": ["Heap of (cost, node, flights).", "node == dst → cost; flights == k + 1 → don't expand.", "flights ≥ fewest[node] → skip; else record and push neighbours."],
   "note": "Cheaper earlier visits dominate unless they used more flights.",
   "code": """func findCheapestPrice(_ n: Int, _ flights: [[Int]], _ src: Int,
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
}"""},
 ],
 "dry": {"intro": "the example · approach 1",
  "headers": ["Round", "Flights allowed", "dist (0 1 2 3)"],
  "rows": [["start","0","0 ∞ ∞ ∞"],["1","1","0 100 ∞ ∞"],["2","2","0 100 200 700 → 700 ✓"]],
  "hit": 2, "note": "Round 2 relaxes 2 → 3 from prev[2] = ∞, so 400 isn't possible."},
 "side": [["Bellman-Ford k + 1", "O(k · E)", "O(n)", "Default answer"],
          ["Dijkstra + state", "O(kE log kE)", "O(kE)", "Large n, small k"]],
 "trigger": "Shortest path with a <b>limit on edges</b> → Bellman-Ford with a per-round snapshot.",
 "edges": "k = 0 → direct flight only · dst unreachable · cycles in the graph.",
 "related": "#743 Network Delay Time · #1293 Shortest Path in a Grid with Obstacles Elimination · #2093 Minimum Cost to Reach City With Discounts",
 "recall": "k + 1 rounds; relax from prev = dist copy.",
}

MAX_PROB = {
 "id": "path-maximum-probability", "lc": 1514, "title": "Path with Maximum Probability", "diff": "Medium",
 "tags": ["Dijkstra (max)", "Bellman-Ford"], "tech": "Multiply probabilities; take the most likely first",
 "problem": ["An undirected graph's edge i succeeds with probability succProb[i]. Return the highest probability of a path from start to end, or 0.",
             "A path's probability is the product of its edges. Each factor is ≤ 1, so extending a path never makes it more likely. That's the property Dijkstra needs, with max instead of min: always expand the most probable node next."],
 "bullets": ["2 ≤ n ≤ 10⁴; up to 2 · 10⁴ edges; 0 ≤ p ≤ 1."],
 "example": "n = 3, edges [[0,1],[1,2],[0,2]]\nsuccProb [0.5, 0.5, 0.2]\nstart 0, end 2 → 0.25",
 "example_note": "0 → 1 → 2 is 0.25, better than the direct 0.2.",
 "approaches": [
  {"title": "Bellman-Ford with products", "time": "O(V · E)", "space": "O(V)",
   "intuition": "repeat: for every edge in both directions, prob[v] = max(prob[v], prob[u] · p). Stop when a round changes nothing.",
   "steps": ["prob[start] = 1.", "Relax both directions of every edge.", "Up to n − 1 rounds, or until stable."],
   "note": "Early exit usually ends it quickly.",
   "code": """func maxProbability(_ n: Int, _ edges: [[Int]], _ succProb: [Double],
                    _ start: Int, _ end: Int) -> Double {
    var prob = [Double](repeating: 0, count: n)
    prob[start] = 1
    for _ in 1..<n {
        var changed = false
        for (e, p) in zip(edges, succProb) {
            let a = e[0], b = e[1]
            if prob[a] * p > prob[b] { prob[b] = prob[a] * p; changed = true }
            if prob[b] * p > prob[a] { prob[a] = prob[b] * p; changed = true }
        }
        if !changed { break }
    }
    return prob[end]
}"""},
  {"title": "Dijkstra with a max-heap", "time": "O(E log V)", "space": "O(V + E)",
   "intuition": "pop the highest probability; when end is popped, its value is the best possible.",
   "steps": ["Max-heap of (prob, node); prob[start] = 1.", "Pop; end → return; stale → skip.", "Push neighbours whose probability improves."],
   "note": "Works because multiplying by p ≤ 1 never increases a value.",
   "code": """func maxProbability(_ n: Int, _ edges: [[Int]], _ succProb: [Double],
                    _ start: Int, _ end: Int) -> Double {
    var adj = [[(Int, Double)]](repeating: [], count: n)
    for (e, p) in zip(edges, succProb) {
        adj[e[0]].append((e[1], p)); adj[e[1]].append((e[0], p))
    }
    var prob = [Double](repeating: 0, count: n)
    var h = Heap<(Double, Int)> { $0.0 > $1.0 }  // most likely first
    prob[start] = 1; h.push((1, start))
    while let t = h.pop() {
        let (p, u) = t
        if u == end { return p }
        if p < prob[u] { continue }  // stale
        for (v, w) in adj[u] where p * w > prob[v] {
            prob[v] = p * w; h.push((p * w, v))
        }
    }
    return 0
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Pop (p, u)", "Updates", "prob (0 1 2)"],
  "rows": [["(1, 0)","1 ← 0.5, 2 ← 0.2","1 0.5 0.2"],["(0.5, 1)","2 ← 0.25","1 0.5 0.25"],["(0.25, 2)","end","0.25 ✓"]],
  "hit": 2},
 "side": [["Bellman-Ford", "O(V · E)", "O(V)", "Simple"],
          ["Max-heap Dijkstra", "O(E log V)", "O(V + E)", "Default answer"]],
 "trigger": "Best path where combining edges can only make it <b>worse</b> (product of ≤ 1, max of costs) → Dijkstra still works.",
 "edges": "No path → 0 · probability 1 edges · start directly linked to end.",
 "related": "#743 Network Delay Time · #1631 Path With Minimum Effort · #1102 Path With Maximum Minimum Value",
 "recall": "max-heap of probability; relax p · w > prob[v].",
}

MIN_EFFORT = {
 "id": "path-minimum-effort", "lc": 1631, "title": "Path With Minimum Effort", "diff": "Medium",
 "tags": ["Minimax path", "Dijkstra", "Binary search", "Union-find"], "tech": "Path cost = the largest single step",
 "problem": ["heights is a grid. A path's effort is the largest absolute height difference between consecutive cells. Return the minimum effort from the top-left to the bottom-right.",
             "The cost of a path is its worst step, not a sum. Three views: binary-search a limit and check reachability; Dijkstra where a path's value is the max so far; or add edges from smallest to largest until the corners connect."],
 "bullets": ["1 ≤ rows, cols ≤ 100; 1 ≤ heights ≤ 10⁶."],
 "example": "[[1, 2, 2],\n [3, 8, 2],\n [5, 3, 5]] → 2",
 "example_note": "1 → 3 → 5 → 3 → 5 never steps more than 2.",
 "approaches": [
  {"title": "Binary search on the effort + BFS", "time": "O(mn log H)", "space": "O(mn)",
   "intuition": "if effort L works, any larger L works. Check a limit by searching using only steps ≤ L; binary-search the smallest L that reaches the corner.",
   "steps": ["lo = 0, hi = 10⁶.", "ok(L): DFS through steps ≤ L.", "ok → hi = mid; else lo = mid + 1."],
   "note": "H = range of heights.",
   "code": """func minimumEffortPath(_ heights: [[Int]]) -> Int {
    let m = heights.count, n = heights[0].count
    func ok(_ limit: Int) -> Bool {
        var seen: Set = [0], stack = [(0, 0)]
        while let p = stack.popLast() {
            if p == (m - 1, n - 1) { return true }
            for (dr, dc) in dirs {
                let r = p.0 + dr, c = p.1 + dc
                if r >= 0, r < m, c >= 0, c < n,
                   abs(heights[r][c] - heights[p.0][p.1]) <= limit,
                   seen.insert(r * n + c).inserted {
                    stack.append((r, c))
                }
            }
        }
        return false
    }
    var lo = 0, hi = 1_000_000
    while lo < hi {
        let mid = (lo + hi) / 2
        if ok(mid) { hi = mid } else { lo = mid + 1 }
    }
    return lo
}"""},
  {"title": "Dijkstra on the max step", "time": "O(mn log mn)", "space": "O(mn)",
   "intuition": "effort to a neighbour = max(effort here, this step). Pop the smallest effort first; the corner's first pop is optimal.",
   "steps": ["effort[0][0] = 0; heap (0, 0, 0).", "Pop; corner → return; stale → skip.", "ne = max(e, step) improves → push."],
   "note": "Same pattern as Dijkstra, with max in place of +.",
   "code": """func minimumEffortPath(_ heights: [[Int]]) -> Int {
    let m = heights.count, n = heights[0].count
    var effort = [[Int]](repeating: [Int](repeating: .max, count: n),
                         count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (effort, r, c)
    effort[0][0] = 0; h.push((0, 0, 0))
    while let t = h.pop() {
        let (e, r, c) = t
        if r == m - 1 && c == n - 1 { return e }
        if e > effort[r][c] { continue }
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            guard nr >= 0, nr < m, nc >= 0, nc < n else { continue }
            let ne = max(e, abs(heights[nr][nc] - heights[r][c]))
            if ne < effort[nr][nc] {
                effort[nr][nc] = ne; h.push((ne, nr, nc))
            }
        }
    }
    return 0
}"""},
  {"title": "Union-find over edges sorted by step", "time": "O(mn log mn)", "space": "O(mn)",
   "intuition": "list every neighbour pair with its height difference, sort, and union them from smallest up. The difference at which the corners first join is the answer (Kruskal's idea).",
   "steps": ["Edges right and down with weight |Δh|.", "Sort ascending; union.", "Corners connected → current weight."],
   "note": "1 × 1 grid → 0 before any edge.",
   "code": """func minimumEffortPath(_ heights: [[Int]]) -> Int {
    let m = heights.count, n = heights[0].count
    var edges: [(Int, Int, Int)] = []  // (diff, cell, cell)
    for r in 0..<m {
        for c in 0..<n {
            let i = r * n + c, h = heights[r][c]
            if r + 1 < m { edges.append((abs(h - heights[r + 1][c]), i, i + n)) }
            if c + 1 < n { edges.append((abs(h - heights[r][c + 1]), i, i + 1)) }
        }
    }
    var dsu = DSU(m * n)
    for (w, a, b) in edges.sorted(by: { $0.0 < $1.0 }) {
        dsu.union(a, b)
        if dsu.find(0) == dsu.find(m * n - 1) { return w }
    }
    return 0  // a single cell
}"""},
 ],
 "dry": {"intro": "the example · approach 2 (pops in order)",
  "headers": ["Pop (effort, cell)", "Note"],
  "rows": [["(0, (0,0))","start"],["(1, (0,1)), (1, (0,2)), (1, (1,2))","the flat right side"],["(2, (1,0)), (2, (2,0)), (2, (2,1))","down the left"],["(2, (2,2))","corner → 2 ✓"]],
  "hit": 3},
 "side": [["Binary search + BFS", "O(mn log H)", "O(mn)", "Easy to reason"],
          ["Dijkstra (max)", "O(mn log mn)", "O(mn)", "Default answer"],
          ["Sorted edges + DSU", "O(mn log mn)", "O(mn)", "Kruskal view"]],
 "trigger": "Path cost = <b>worst single edge</b> (minimax) → Dijkstra with max, Kruskal-style union-find, or binary search + reachability.",
 "edges": "1 × 1 grid → 0 · all equal heights → 0 · one row.",
 "related": "#778 Swim in Rising Water · #1102 Path With Maximum Minimum Value · #1584 Min Cost to Connect All Points",
 "recall": "Dijkstra: ne = max(e, |Δh|); pop smallest; corner's first pop.",
}

MAX_MIN = {
 "id": "path-maximum-minimum-value", "lc": 1102, "title": "Path With Maximum Minimum Value", "diff": "Medium",
 "tags": ["Maximin path", "Max-heap", "Union-find", "Premium"], "tech": "Always extend through the largest available cell",
 "problem": ["A path's score is the smallest value on it. Return the maximum score of any path from the top-left to the bottom-right moving in four directions.",
             "The mirror image of Path With Minimum Effort: maximise the minimum. Grow the reached region by always taking the largest cell on its border (max-heap); the smallest value taken by the time the corner is reached is the answer. Or switch cells on from largest to smallest until the corners connect."],
 "bullets": ["1 ≤ rows, cols ≤ 100; 0 ≤ values ≤ 10⁹.", "LeetCode Premium problem."],
 "example": "[[5, 4, 5],\n [1, 2, 6],\n [7, 4, 6]] → 4",
 "example_note": "5 → 4 → 5 → 6 → 6 has minimum 4.",
 "approaches": [
  {"title": "Max-heap (Dijkstra with min)", "time": "O(mn log mn)", "space": "O(mn)",
   "intuition": "the heap holds border cells with the best score of a path reaching them: min(score so far, cell). Pop the highest each time; each cell is final when first popped, so marking on push is enough.",
   "steps": ["Push (grid[0][0], 0, 0); mark seen.", "Pop the max; corner → return its score.", "Push unseen neighbours with min(score, value)."],
   "note": "Scores only go down along a path, which is why the greedy order works.",
   "code": """func maximumMinimumPath(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var seen = [[Bool]](repeating: [Bool](repeating: false, count: n),
                        count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 > $1.0 }  // (score, r, c)
    h.push((grid[0][0], 0, 0)); seen[0][0] = true
    while let t = h.pop() {
        let (s, r, c) = t
        if r == m - 1 && c == n - 1 { return s }
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, !seen[nr][nc] {
                seen[nr][nc] = true
                h.push((min(s, grid[nr][nc]), nr, nc))
            }
        }
    }
    return -1
}"""},
  {"title": "Union-find, cells from largest to smallest", "time": "O(mn log mn)", "space": "O(mn)",
   "intuition": "turn cells on in decreasing value, uniting each with lit neighbours. The value being turned on when the two corners first join is the best possible minimum.",
   "steps": ["Sort cells by value descending.", "Light a cell; union with lit neighbours.", "Both corners lit and joined → its value."],
   "note": "The same idea as Swim in Rising Water, run in reverse.",
   "code": """func maximumMinimumPath(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    let cells = (0..<m * n).sorted { grid[$0 / n][$0 % n] > grid[$1 / n][$1 % n] }
    var dsu = DSU(m * n), lit = [Bool](repeating: false, count: m * n)
    for i in cells {
        lit[i] = true
        let r = i / n, c = i % n
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, lit[nr * n + nc] {
                dsu.union(i, nr * n + nc)
            }
        }
        if lit[0] && lit[m * n - 1] && dsu.find(0) == dsu.find(m * n - 1) {
            return grid[r][c]
        }
    }
    return -1
}"""},
 ],
 "dry": {"intro": "the example · approach 1",
  "headers": ["Pop (score, cell)", "Pushed"],
  "rows": [["(5, (0,0))","(4, (0,1)), (1, (1,0))"],["(4, (0,1))","(4, (0,2)), (2, (1,1))"],["(4, (0,2))","(4, (1,2))"],["(4, (1,2))","(4, (2,2))"],["(4, (2,2))","corner → 4 ✓"]],
  "hit": 4},
 "side": [["Max-heap", "O(mn log mn)", "O(mn)", "Default answer"],
          ["DSU, high to low", "O(mn log mn)", "O(mn)", "Offline variant"]],
 "trigger": "Maximise the <b>smallest</b> value on a path (maximin) → max-heap expansion, or union-find from the top down.",
 "edges": "1 × 1 grid → that value · start or end is the smallest cell · all equal.",
 "related": "#1631 Path With Minimum Effort · #778 Swim in Rising Water · #1514 Path with Maximum Probability",
 "recall": "max-heap of (min so far, cell); first pop of the corner.",
}

MAZE2 = {
 "id": "the-maze-ii", "lc": 505, "title": "The Maze II", "diff": "Medium",
 "tags": ["Dijkstra", "Rolling moves", "Premium"], "tech": "A move rolls until a wall; its cost is the cells rolled",
 "problem": ["A ball rolls in a maze (0 = empty, 1 = wall) until it hits a wall, then can pick a new direction. Return the shortest distance (cells travelled) for it to stop exactly at destination, or −1.",
             "Stopping points are nodes; a roll is an edge whose weight is the number of cells crossed. Rolls have different lengths, so plain BFS isn't enough: use Dijkstra, or keep re-queueing a stop whenever its distance improves."],
 "bullets": ["1 ≤ m, n ≤ 100; the border acts as a wall.", "LeetCode Premium problem."],
 "example": "maze = [[0,0,1,0,0],\n        [0,0,0,0,0],\n        [0,0,0,1,0],\n        [1,1,0,1,1],\n        [0,0,0,0,0]]\nstart [0, 4], destination [4, 4] → 12",
 "example_note": "left, down, left, down, right, down, right.",
 "approaches": [
  {"title": "BFS that re-queues on improvement (SPFA)", "time": "O(m · n · max(m, n)) typical", "space": "O(m · n)",
   "intuition": "from each stop, roll in four directions. If the roll reaches a stop with a shorter total than recorded, update and queue it again.",
   "steps": ["dist[start] = 0; queue start.", "Pop; roll 4 ways counting steps.", "Shorter → update dist, queue the stop."],
   "note": "A stop can be processed several times.",
   "code": """func shortestDistance(_ maze: [[Int]], _ start: [Int],
                      _ destination: [Int]) -> Int {
    let m = maze.count, n = maze[0].count
    var dist = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    dist[start[0]][start[1]] = 0
    var q = [(start[0], start[1])], head = 0
    while head < q.count {
        let (r, c) = q[head]; head += 1
        for (dr, dc) in dirs {
            let (a, b, k) = roll(maze, r, c, dr, dc)
            if dist[r][c] + k < dist[a][b] {  // shorter: try again
                dist[a][b] = dist[r][c] + k; q.append((a, b))
            }
        }
    }
    let d = dist[destination[0]][destination[1]]
    return d == .max ? -1 : d
}

func roll(_ maze: [[Int]], _ r: Int, _ c: Int,
          _ dr: Int, _ dc: Int) -> (Int, Int, Int) {
    var r = r, c = c, steps = 0
    while r + dr >= 0, r + dr < maze.count, c + dc >= 0,
          c + dc < maze[0].count, maze[r + dr][c + dc] == 0 {
        r += dr; c += dc; steps += 1
    }
    return (r, c, steps)  // stopping cell and cells rolled
}"""},
  {"title": "Dijkstra over stopping points", "time": "O(m · n · log(m · n) · max(m, n))", "space": "O(m · n)",
   "intuition": "pop the stop with the smallest distance; its distance is final. The destination's first pop is the answer.",
   "steps": ["Heap (0, start).", "Pop; destination → return; stale → skip.", "Roll 4 ways; push improvements."],
   "note": "Each roll costs up to max(m, n) steps to simulate.",
   "code": """func shortestDistance(_ maze: [[Int]], _ start: [Int],
                      _ destination: [Int]) -> Int {
    let m = maze.count, n = maze[0].count
    var dist = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (dist, r, c)
    dist[start[0]][start[1]] = 0
    h.push((0, start[0], start[1]))
    while let t = h.pop() {
        let (d, r, c) = t
        if [r, c] == destination { return d }
        if d > dist[r][c] { continue }
        for (dr, dc) in dirs {
            let (a, b, k) = roll(maze, r, c, dr, dc)
            if d + k < dist[a][b] {
                dist[a][b] = d + k; h.push((d + k, a, b))
            }
        }
    }
    return -1
}"""},
 ],
 "dry": {"intro": "the example · approach 2 (one shortest route)",
  "headers": ["Roll", "From → to", "Cells", "Total"],
  "rows": [["left","(0,4) → (0,3)","1","1"],["down","(0,3) → (1,3)","1","2"],["left","(1,3) → (1,0)","3","5"],["down","(1,0) → (2,0)","1","6"],["right, down, right","(2,0) → (2,2) → (4,2) → (4,4)","2 + 2 + 2","12 ✓"]],
  "hit": 4},
 "side": [["SPFA re-queue", "varies", "O(mn)", "Simple code"],
          ["Dijkstra", "O(mn log mn · L)", "O(mn)", "Default answer"]],
 "trigger": "Moves of <b>different lengths</b> → weighted graph → Dijkstra (BFS only works when every move costs the same).",
 "edges": "Ball can pass the destination without stopping · start equals a dead end · unreachable → −1.",
 "related": "#490 The Maze · #499 The Maze III · #743 Network Delay Time",
 "recall": "roll until a wall (count cells); Dijkstra over stopping cells.",
}

LAST_ROOM = {
 "id": "minimum-time-last-room-i", "lc": 3341, "title": "Find Minimum Time to Reach Last Room I", "diff": "Medium",
 "tags": ["Dijkstra", "Waiting time"], "tech": "Arrival = max(now, opening time) + 1",
 "problem": ["moveTime[i][j] is the earliest time you may start moving into room (i, j). You start at (0, 0) at time 0, and each move to an adjacent room takes 1 second. Return the minimum time to reach the bottom-right room.",
             "Waiting is allowed, so stepping from a room reached at time t into a neighbour arrives at max(t, moveTime) + 1. Arrival times only grow along a path, so Dijkstra on arrival time works."],
 "bullets": ["2 ≤ n, m ≤ 50; 0 ≤ moveTime ≤ 10⁹."],
 "example": "[[0, 4], [4, 4]] → 6\n[[0, 0, 0], [0, 0, 0]] → 3\n[[0, 1], [1, 2]] → 3",
 "example_note": "First: wait until 4, step to (1, 0) at 5, then (1, 1) at 6.",
 "approaches": [
  {"title": "Relax every move until nothing improves", "time": "O((n · m)²)", "space": "O(n · m)",
   "intuition": "sweep the grid repeatedly, lowering each neighbour's arrival time through max(t, moveTime) + 1, until a sweep changes nothing.",
   "steps": ["time[0][0] = 0, others ∞.", "Sweep all cells and neighbours.", "Repeat until stable."],
   "note": "Bellman-Ford on a grid; each sweep is cheap but many may be needed.",
   "code": """func minTimeToReach(_ moveTime: [[Int]]) -> Int {
    let n = moveTime.count, m = moveTime[0].count
    var time = [[Int]](repeating: [Int](repeating: .max, count: m),
                       count: n)
    time[0][0] = 0
    var changed = true
    while changed {
        changed = false
        for r in 0..<n {
            for c in 0..<m where time[r][c] != .max {
                for (dr, dc) in dirs {
                    let a = r + dr, b = c + dc
                    guard a >= 0, a < n, b >= 0, b < m else { continue }
                    let arrive = max(time[r][c], moveTime[a][b]) + 1
                    if arrive < time[a][b] { time[a][b] = arrive; changed = true }
                }
            }
        }
    }
    return time[n - 1][m - 1]
}"""},
  {"title": "Dijkstra on arrival time", "time": "O(nm log nm)", "space": "O(nm)",
   "intuition": "pop the earliest arrival; push neighbours at max(t, moveTime) + 1 when that's an improvement. The target's first pop is optimal.",
   "steps": ["Heap (0, 0, 0).", "Pop (t, r, c); target → t; stale → skip.", "arrive = max(t, moveTime[a][b]) + 1."],
   "note": "A cheap wait now never makes later rooms open sooner, so earliest-first is safe.",
   "code": """func minTimeToReach(_ moveTime: [[Int]]) -> Int {
    let n = moveTime.count, m = moveTime[0].count
    var time = [[Int]](repeating: [Int](repeating: .max, count: m),
                       count: n)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (time, r, c)
    time[0][0] = 0; h.push((0, 0, 0))
    while let e = h.pop() {
        let (t, r, c) = e
        if r == n - 1 && c == m - 1 { return t }
        if t > time[r][c] { continue }
        for (dr, dc) in dirs {
            let a = r + dr, b = c + dc
            guard a >= 0, a < n, b >= 0, b < m else { continue }
            let arrive = max(t, moveTime[a][b]) + 1  // wait, then move
            if arrive < time[a][b] {
                time[a][b] = arrive; h.push((arrive, a, b))
            }
        }
    }
    return -1
}"""},
 ],
 "dry": {"intro": "[[0, 4], [4, 4]] · approach 2",
  "headers": ["Pop (t, room)", "Neighbour arrivals"],
  "rows": [["(0, (0,0))","(0,1): max(0, 4) + 1 = 5 · (1,0): 5"],["(5, (0,1))","(1,1): max(5, 4) + 1 = 6"],["(5, (1,0))","(1,1): 6, no better"],["(6, (1,1))","target → 6 ✓"]],
  "hit": 3},
 "side": [["Relax until stable", "O((nm)²)", "O(nm)", "Brute force"],
          ["Dijkstra", "O(nm log nm)", "O(nm)", "Default answer"]],
 "trigger": "Edges usable only after a time → Dijkstra with <b>arrival = max(now, open) + cost</b>.",
 "edges": "Large opening times (Int is 64-bit) · all zero → plain distance · start time fixed at 0.",
 "related": "#3342 Find Minimum Time to Reach Last Room II · #778 Swim in Rising Water · #2577 Minimum Time to Visit a Cell In a Grid",
 "recall": "Dijkstra; next = max(t, moveTime[next]) + 1.",
}

CONVERT = {
 "id": "minimum-cost-convert-string-i", "lc": 2976, "title": "Minimum Cost to Convert String I", "diff": "Medium",
 "tags": ["All-pairs shortest path", "Floyd–Warshall"], "tech": "26 letters → precompute every conversion cost",
 "problem": ["You may change letter original[i] into changed[i] for cost[i], any number of times. Return the minimum total cost to turn source into target (same length), or −1.",
             "Each position is independent: the cost of turning letter a into b is the shortest path from a to b in a 26-node graph. With only 26 nodes, Floyd–Warshall computes all of them in 26³ steps."],
 "bullets": ["1 ≤ source.length ≤ 10⁵; up to 2000 rules; cost ≤ 10⁶; original[i] ≠ changed[i]."],
 "example": "source = \"abcd\", target = \"acbe\"\noriginal = [a, b, c, c, e, d]\nchanged  = [b, c, b, e, b, e]\ncost     = [2, 5, 5, 1, 2, 20] → 28",
 "example_note": "b → c 5, c → e → b 3, d → e 20.",
 "approaches": [
  {"title": "Dijkstra from each needed letter", "time": "O(26 · E log 26 + L)", "space": "O(26² + E)",
   "intuition": "for each distinct source letter, run Dijkstra once over the letter graph and cache the distances.",
   "steps": ["adj from the rules.", "Cache dijkstra(adj, letter) per source letter.", "Sum distances; any unreachable → −1."],
   "note": "Uses this topic's dijkstra helper.",
   "code": """func minimumCost(_ source: String, _ target: String,
                 _ original: [Character], _ changed: [Character],
                 _ cost: [Int]) -> Int {
    func id(_ c: Character) -> Int { Int(c.asciiValue! - 97) }
    var adj = [[(Int, Int)]](repeating: [], count: 26)
    for i in cost.indices { adj[id(original[i])].append((id(changed[i]), cost[i])) }
    var cache: [Int: [Int]] = [:], total = 0
    for (a, b) in zip(source, target) {
        let from = id(a)
        if cache[from] == nil { cache[from] = dijkstra(adj, from) }
        let d = cache[from]![id(b)]
        if d == .max { return -1 }
        total += d
    }
    return total
}"""},
  {"title": "Floyd–Warshall on 26 letters", "time": "O(26³ + L)", "space": "O(26²)",
   "intuition": "d[i][j] starts as the cheapest direct rule (0 on the diagonal). For each middle letter k, d[i][j] = min(d[i][j], d[i][k] + d[k][j]).",
   "steps": ["d[x][x] = 0; d[a][b] = min rule cost.", "Triple loop over k, i, j.", "Sum d[source][target]; ∞ → −1."],
   "note": "Guard ∞ before adding to avoid overflow.",
   "code": """func minimumCost(_ source: String, _ target: String,
                 _ original: [Character], _ changed: [Character],
                 _ cost: [Int]) -> Int {
    let inf = Int.max / 2  // safe to add two of these
    var d = [[Int]](repeating: [Int](repeating: inf, count: 26),
                    count: 26)
    for i in 0..<26 { d[i][i] = 0 }
    for i in cost.indices {
        let a = Int(original[i].asciiValue! - 97)
        let b = Int(changed[i].asciiValue! - 97)
        d[a][b] = min(d[a][b], cost[i])
    }
    for k in 0..<26 {
        for i in 0..<26 {
            for j in 0..<26 { d[i][j] = min(d[i][j], d[i][k] + d[k][j]) }
        }
    }
    var total = 0
    for (a, b) in zip(source.utf8, target.utf8) {
        let c = d[Int(a) - 97][Int(b) - 97]
        if c >= inf { return -1 }
        total += c
    }
    return total
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Position", "a → b", "Shortest", "Running total"],
  "rows": [["0","a → a","0","0"],["1","b → c","5","5"],["2","c → b","c → e → b = 1 + 2 = 3","8"],["3","d → e","20","28 ✓"]],
  "hit": 3},
 "side": [["Dijkstra per letter", "O(26 · E log 26)", "O(26² + E)", "Reuses the helper"],
          ["Floyd–Warshall", "O(26³ + L)", "O(26²)", "Default answer"]],
 "trigger": "Many shortest-path queries on a <b>tiny</b> graph → Floyd–Warshall once, then O(1) lookups.",
 "edges": "Same letter → 0 · a letter with no rule out of it · duplicate rules (keep the cheapest).",
 "related": "#2977 Minimum Cost to Convert String II · #1334 Find the City With the Smallest Number of Neighbors · #399 Evaluate Division",
 "recall": "26 × 26 Floyd–Warshall; sum d[s[i]][t[i]].",
}

REVERSALS = {
 "id": "minimum-cost-path-edge-reversals", "lc": 3650, "title": "Minimum Cost Path with Edge Reversals", "diff": "Medium",
 "tags": ["Dijkstra", "Graph modelling"], "tech": "Add each reversed edge with cost 2w",
 "problem": ["A directed graph has edges [u, v, w]. At a node you may reverse one of its incoming edges and immediately use it, at cost 2w. Return the minimum cost from node 0 to node n − 1, or −1.",
             "Reversing u → v to travel v → u is just another option with cost 2w. Add every such reversed edge to the graph up front; a shortest path never revisits a node, so each switch is used at most once, and plain Dijkstra on the augmented graph gives the answer."],
 "bullets": ["2 ≤ n ≤ 5 · 10⁴; up to 10⁵ edges; 1 ≤ w ≤ 1000."],
 "example": "n = 4\nedges = [[0,1,3],[3,1,1],[2,3,4],[0,2,2]]\n→ 5",
 "example_note": "0 → 1 (3), then reverse 3 → 1 and use it from 1 (2 · 1).",
 "approaches": [
  {"title": "Bellman-Ford on the augmented graph", "time": "O(V · E)", "space": "O(V + E)",
   "intuition": "add (v, u, 2w) for every edge and relax all edges n − 1 times.",
   "steps": ["aug = edges + reversed edges at 2w.", "n − 1 rounds of relaxation.", "dist[n − 1] or −1."],
   "note": "Fine for small graphs only.",
   "code": """func minCost(_ n: Int, _ edges: [[Int]]) -> Int {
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
}"""},
  {"title": "Dijkstra with reversed edges", "time": "O(E log V)", "space": "O(V + E)",
   "intuition": "build adjacency with u → v (w) and v → u (2w), then run the dijkstra helper from 0.",
   "steps": ["adj[u] += (v, w); adj[v] += (u, 2w).", "d = dijkstra(adj, 0)[n − 1].", ".max → −1."],
   "note": "All weights are positive, so Dijkstra is safe.",
   "code": """func minCost(_ n: Int, _ edges: [[Int]]) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n)
    for e in edges {
        adj[e[0]].append((e[1], e[2]))
        adj[e[1]].append((e[0], 2 * e[2]))  // use it reversed
    }
    let d = dijkstra(adj, 0)[n - 1]
    return d == .max ? -1 : d
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Pop (d, u)", "Relax", "dist (0 1 2 3)"],
  "rows": [["(0, 0)","1 ← 3, 2 ← 2","0 3 2 ∞"],["(2, 2)","3 ← 6 (2 + 4), 0 ← 6","0 3 2 6"],["(3, 1)","3 ← 5 (3 + 2·1), 0 ← 9","0 3 2 5"],["(5, 3)","","5 ✓"]],
  "hit": 3},
 "side": [["Bellman-Ford", "O(V · E)", "O(V + E)", "Brute force"],
          ["Dijkstra", "O(E log V)", "O(V + E)", "Default answer"]],
 "trigger": "Special moves with a cost (reverse an edge, use a coupon) → <b>add them as extra edges</b> or extra state, then run Dijkstra.",
 "edges": "No path even with reversals → −1 · cycles · parallel options.",
 "related": "#1368 Minimum Cost to Make at Least One Valid Path in a Grid · #743 Network Delay Time · #2203 Minimum Weighted Subgraph",
 "recall": "edge u → v (w) plus v → u (2w); Dijkstra from 0.",
}

SWIM = {
 "id": "swim-in-rising-water", "lc": 778, "title": "Swim in Rising Water", "diff": "Hard",
 "tags": ["Minimax path", "Dijkstra", "Binary search"], "tech": "Time needed = the highest cell on the path",
 "problem": ["grid[i][j] is an elevation (a permutation of 0 … n² − 1). At time t you can swim between adjacent cells whose elevations are both ≤ t. Return the least time to get from the top-left to the bottom-right.",
             "You can cross a path at time t exactly when its highest cell is ≤ t. So minimise the path's maximum. Binary-search t with a reachability check, or expand from the start always through the lowest available cell."],
 "bullets": ["1 ≤ n ≤ 50; values are distinct."],
 "example": "[[0, 2], [1, 3]] → 3\n5 × 5 spiral with a gap → 16",
 "example_note": "The corner itself has elevation 3, so you must wait for it.",
 "approaches": [
  {"title": "Binary search on time + DFS", "time": "O(n² log n²)", "space": "O(n²)",
   "intuition": "ok(t): can you reach the corner using only cells ≤ t? It's monotonic in t, so binary-search the smallest working t.",
   "steps": ["lo = 0, hi = n² − 1.", "ok(t): start ≤ t, DFS over cells ≤ t.", "ok → hi = mid else lo = mid + 1."],
   "note": "The start cell itself must be ≤ t.",
   "code": """func swimInWater(_ grid: [[Int]]) -> Int {
    let n = grid.count
    func ok(_ t: Int) -> Bool {
        guard grid[0][0] <= t else { return false }
        var seen: Set = [0], stack = [(0, 0)]
        while let p = stack.popLast() {
            if p == (n - 1, n - 1) { return true }
            for (dr, dc) in dirs {
                let r = p.0 + dr, c = p.1 + dc
                if r >= 0, r < n, c >= 0, c < n, grid[r][c] <= t,
                   seen.insert(r * n + c).inserted {
                    stack.append((r, c))
                }
            }
        }
        return false
    }
    var lo = 0, hi = n * n - 1
    while lo < hi {
        let mid = (lo + hi) / 2
        if ok(mid) { hi = mid } else { lo = mid + 1 }
    }
    return lo
}"""},
  {"title": "Dijkstra on the running maximum", "time": "O(n² log n)", "space": "O(n²)",
   "intuition": "the heap holds border cells keyed by the highest elevation on the way there. Popping the lowest first means the corner's first pop gives the minimum possible maximum.",
   "steps": ["Push (grid[0][0], 0, 0); mark seen.", "Pop (t, r, c); corner → t.", "Push unseen neighbours with max(t, elevation)."],
   "note": "Marking on push is enough because keys never decrease along a path.",
   "code": """func swimInWater(_ grid: [[Int]]) -> Int {
    let n = grid.count
    var seen = [[Bool]](repeating: [Bool](repeating: false, count: n),
                        count: n)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (max so far, r, c)
    h.push((grid[0][0], 0, 0)); seen[0][0] = true
    while let e = h.pop() {
        let (t, r, c) = e
        if r == n - 1 && c == n - 1 { return t }
        for (dr, dc) in dirs {
            let a = r + dr, b = c + dc
            if a >= 0, a < n, b >= 0, b < n, !seen[a][b] {
                seen[a][b] = true
                h.push((max(t, grid[a][b]), a, b))
            }
        }
    }
    return -1
}"""},
 ],
 "dry": {"intro": "[[0, 2], [1, 3]] · approach 2",
  "headers": ["Pop (t, cell)", "Pushed"],
  "rows": [["(0, (0,0))","(1, (1,0)), (2, (0,1))"],["(1, (1,0))","(3, (1,1))"],["(2, (0,1))","(1,1) already seen"],["(3, (1,1))","corner → 3 ✓"]],
  "hit": 3},
 "side": [["Binary search + DFS", "O(n² log n²)", "O(n²)", "Monotonic check"],
          ["Dijkstra (max)", "O(n² log n)", "O(n²)", "Default answer"]],
 "trigger": "\"Earliest time a path opens\" = minimise the <b>maximum on the path</b> → minimax Dijkstra or binary search.",
 "edges": "n = 1 → grid[0][0] · corner is the highest cell · start is high.",
 "related": "#1631 Path With Minimum Effort · #1102 Path With Maximum Minimum Value · #1970 Last Day Where You Can Still Cross",
 "recall": "min-heap of max elevation so far; first pop of the corner.",
}

SUBGRAPH = {
 "id": "minimum-weighted-subgraph", "lc": 2203, "title": "Minimum Weighted Subgraph With the Required Paths", "diff": "Hard",
 "tags": ["Dijkstra ×3", "Reverse graph"], "tech": "The two paths merge at some node x and share x → dest",
 "problem": ["In a weighted directed graph, choose edges of minimum total weight so that both src1 and src2 can reach dest. Return that weight, or −1.",
             "In the best subgraph, the paths from src1 and src2 meet at some node x and then share one path to dest. So the cost is d(src1, x) + d(src2, x) + d(x, dest). Compute the first two with Dijkstra, and d(x, dest) for every x with one Dijkstra from dest on the reversed graph."],
 "bullets": ["3 ≤ n ≤ 10⁵; up to 10⁵ edges; weights ≤ 10⁵."],
 "example": "n = 6, src1 = 0, src2 = 1, dest = 5\nedges = [[0,2,2],[0,5,6],[1,0,3],\n [1,4,5],[2,1,1],[2,3,3],[2,3,4],\n [3,4,2],[4,5,1]] → 9",
 "example_note": "Meet at x = 2? No: best is 0 → 2 → 3 → 4 → 5 with 1 → 4 (sum 9).",
 "approaches": [
  {"title": "Dijkstra from every meeting node", "time": "O(n · E log n)", "space": "O(n + E)",
   "intuition": "try each x: d(src1, x) and d(src2, x) from two Dijkstras, plus a fresh Dijkstra from x for d(x, dest).",
   "steps": ["a = dijkstra(src1), b = dijkstra(src2).", "For each x: c = dijkstra(x)[dest].", "Minimise a[x] + b[x] + c."],
   "note": "n Dijkstras is far too many at n = 10⁵.",
   "code": """func minimumWeight(_ n: Int, _ edges: [[Int]], _ src1: Int,
                   _ src2: Int, _ dest: Int) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n)
    for e in edges { adj[e[0]].append((e[1], e[2])) }
    let a = dijkstra(adj, src1), b = dijkstra(adj, src2)
    var best = Int.max
    for x in 0..<n where a[x] != .max && b[x] != .max {
        let c = dijkstra(adj, x)[dest]  // x → dest, recomputed
        if c != .max { best = min(best, a[x] + b[x] + c) }
    }
    return best == .max ? -1 : best
}"""},
  {"title": "Three Dijkstras (one on the reversed graph)", "time": "O(E log n)", "space": "O(n + E)",
   "intuition": "distances to dest from every node are distances from dest on the graph with every edge flipped. Then scan x once.",
   "steps": ["radj[v].append((u, w)) for each u → v.", "a, b from src1, src2; c = dijkstra(radj, dest).", "min over x of a + b + c, skipping unreachable."],
   "note": "Check .max before adding to avoid overflow.",
   "code": """func minimumWeight(_ n: Int, _ edges: [[Int]], _ src1: Int,
                   _ src2: Int, _ dest: Int) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n)
    var radj = adj  // every edge flipped
    for e in edges {
        adj[e[0]].append((e[1], e[2])); radj[e[1]].append((e[0], e[2]))
    }
    let a = dijkstra(adj, src1), b = dijkstra(adj, src2)
    let c = dijkstra(radj, dest)  // c[x] = x → dest
    var best = Int.max
    for x in 0..<n where a[x] != .max && b[x] != .max && c[x] != .max {
        best = min(best, a[x] + b[x] + c[x])  // paths meet at x
    }
    return best == .max ? -1 : best
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["x", "src1 → x", "src2 → x", "x → dest", "Sum"],
  "rows": [["0","0","3","6","9"],["2","2","3","7","12"],["4","7","5","1","13"],["5","6","9","0","15 → best 9 ✓"]],
  "hit": 3},
 "side": [["Dijkstra per meeting node", "O(n · E log n)", "O(n + E)", "Brute force"],
          ["Three Dijkstras", "O(E log n)", "O(n + E)", "Default answer"]],
 "trigger": "Several sources share a route to one target → paths <b>meet at some x</b>; distances to the target = Dijkstra on the <b>reversed graph</b>.",
 "edges": "src1 or src2 can't reach dest → −1 · the meeting point is a source itself · parallel edges.",
 "related": "#743 Network Delay Time · #1976 Number of Ways to Arrive at Destination · #2045 Second Minimum Time to Reach Destination",
 "recall": "a = from src1, b = from src2, c = from dest on reversed; min a + b + c.",
}

OBSTACLE_REMOVAL = {
 "id": "minimum-obstacle-removal", "lc": 2290, "title": "Minimum Obstacle Removal to Reach Corner", "diff": "Hard",
 "tags": ["0-1 BFS", "Dijkstra"], "tech": "Entering an obstacle costs 1, an empty cell 0",
 "problem": ["grid has 0 (empty) and 1 (obstacle). Moving into an obstacle requires removing it. Return the minimum number of obstacles to remove to go from the top-left to the bottom-right.",
             "Edge weights are only 0 or 1. Dijkstra works, but there's a faster special case: 0-1 BFS. Keep one queue per cost level: moving into an empty cell stays on the current level, into an obstacle goes to the next."],
 "bullets": ["1 ≤ m, n; m · n ≤ 10⁵; the corners are empty."],
 "example": "[[0, 1, 1],\n [1, 1, 0],\n [1, 1, 0]] → 2\n[[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]]\n→ 0",
 "example_note": "Second: a winding path avoids every obstacle.",
 "approaches": [
  {"title": "Dijkstra", "time": "O(mn log mn)", "space": "O(mn)",
   "intuition": "cost to enter a cell = its value. Pop the cheapest; the corner's first pop is optimal.",
   "steps": ["Heap (0, 0, 0).", "Pop; corner → k; stale → skip.", "k + grid value improves → push."],
   "note": "Correct, but the heap is overkill for 0/1 weights.",
   "code": """func minimumObstacles(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }
    best[0][0] = 0; h.push((0, 0, 0))
    while let t = h.pop() {
        let (k, r, c) = t
        if r == m - 1 && c == n - 1 { return k }
        if k > best[r][c] { continue }
        for (dr, dc) in dirs {
            let a = r + dr, b = c + dc
            guard a >= 0, a < m, b >= 0, b < n,
                  k + grid[a][b] < best[a][b] else { continue }
            best[a][b] = k + grid[a][b]
            h.push((best[a][b], a, b))
        }
    }
    return -1
}"""},
  {"title": "0-1 BFS with one queue per level", "time": "O(mn)", "space": "O(mn)",
   "intuition": "cur holds cells reached with cost k. Moving into an empty cell keeps cost k, so it goes on cur (processed in this same pass); an obstacle costs k + 1 and goes on next. Skip entries whose best cost has since improved.",
   "steps": ["cur = [(0, 0)], k = 0.", "Pop from cur; corner → k.", "Weight 0 → cur, weight 1 → next.", "cur = next; k += 1."],
   "note": "Same effect as a deque (0-weights to the front) without needing one.",
   "code": """func minimumObstacles(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    best[0][0] = 0
    var cur = [(0, 0)], k = 0  // cells reached with cost k
    while !cur.isEmpty {
        var next: [(Int, Int)] = [], i = 0
        while i < cur.count {  // cur can grow while we scan it
            let (r, c) = cur[i]; i += 1
            if best[r][c] != k { continue }  // improved since queued
            if r == m - 1 && c == n - 1 { return k }
            for (dr, dc) in dirs {
                let a = r + dr, b = c + dc
                guard a >= 0, a < m, b >= 0, b < n,
                      k + grid[a][b] < best[a][b] else { continue }
                best[a][b] = k + grid[a][b]
                if grid[a][b] == 0 { cur.append((a, b)) }
                else { next.append((a, b)) }
            }
        }
        cur = next; k += 1
    }
    return -1
}"""},
 ],
 "dry": {"intro": "[[0, 1, 1], [1, 1, 0], [1, 1, 0]] · approach 2",
  "headers": ["Level k", "Cells at cost k", "Next level gets"],
  "rows": [["0","(0,0)","(0,1) (1,0)"],["1","(0,1) (1,0)","(0,2) (1,1) (2,0)"],["2","(0,2) → (1,2) → (2,2) free","corner at cost 2 ✓"]],
  "hit": 2},
 "side": [["Dijkstra", "O(mn log mn)", "O(mn)", "General weights"],
          ["0-1 BFS", "O(mn)", "O(mn)", "Default answer"]],
 "trigger": "Weights are only <b>0 or 1</b> → 0-1 BFS (deque, or one queue per cost level).",
 "edges": "No obstacles → 0 · 1 × 1 grid · every path blocked by many obstacles.",
 "related": "#1368 Minimum Cost to Make at Least One Valid Path · #1293 Shortest Path in a Grid with Obstacles Elimination · #2577 Minimum Time to Visit a Cell",
 "recall": "0-weight → same level queue, 1-weight → next level; skip stale entries.",
}

VALID_PATH = {
 "id": "minimum-cost-valid-path-grid", "lc": 1368, "title": "Minimum Cost to Make at Least One Valid Path in a Grid", "diff": "Hard",
 "tags": ["0-1 BFS", "Dijkstra"], "tech": "Follow the arrow for free; any other direction costs 1",
 "problem": ["Each cell has an arrow: 1 right, 2 left, 3 down, 4 up. You may change a cell's arrow for cost 1 (once per cell). Return the minimum cost for a path that follows arrows from the top-left to the bottom-right.",
             "Moving in the arrow's direction is free; moving any other way means changing that arrow, cost 1. Changing an arrow twice never helps, so this is a shortest path with weights 0 and 1, which is exactly what 0-1 BFS handles."],
 "bullets": ["1 ≤ m, n ≤ 100."],
 "example": "[[1,1,1,1],\n [2,2,2,2],\n [1,1,1,1],\n [2,2,2,2]] → 3\n[[1,1,3],[3,2,2],[1,1,4]] → 0",
 "example_note": "First: change three arrows to go down at the ends of rows.",
 "approaches": [
  {"title": "Dijkstra", "time": "O(mn log mn)", "space": "O(mn)",
   "intuition": "from each cell, the arrow's direction costs 0 and the other three cost 1.",
   "steps": ["move = [(0, 1), (0, −1), (1, 0), (−1, 0)] for arrows 1 … 4.", "w = arrow == direction ? 0 : 1.", "Standard Dijkstra to the corner."],
   "note": "Index d of move matches arrow d + 1.",
   "code": """func minCost(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    let move = [(0, 1), (0, -1), (1, 0), (-1, 0)]  // arrows 1…4
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }
    best[0][0] = 0; h.push((0, 0, 0))
    while let t = h.pop() {
        let (k, r, c) = t
        if r == m - 1 && c == n - 1 { return k }
        if k > best[r][c] { continue }
        for (d, (dr, dc)) in move.enumerated() {
            let a = r + dr, b = c + dc
            let w = grid[r][c] == d + 1 ? 0 : 1  // follow or change
            guard a >= 0, a < m, b >= 0, b < n,
                  k + w < best[a][b] else { continue }
            best[a][b] = k + w; h.push((k + w, a, b))
        }
    }
    return -1
}"""},
  {"title": "0-1 BFS with one queue per level", "time": "O(mn)", "space": "O(mn)",
   "intuition": "the same graph, processed level by level: free moves extend the current level, paid moves go to the next.",
   "steps": ["cur = [(0, 0)], k = 0.", "w 0 → cur; w 1 → next.", "Skip stale; corner → k."],
   "note": "Identical structure to Minimum Obstacle Removal.",
   "code": """func minCost(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    let move = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    best[0][0] = 0
    var cur = [(0, 0)], k = 0
    while !cur.isEmpty {
        var next: [(Int, Int)] = [], i = 0
        while i < cur.count {
            let (r, c) = cur[i]; i += 1
            if best[r][c] != k { continue }
            if r == m - 1 && c == n - 1 { return k }
            for (d, (dr, dc)) in move.enumerated() {
                let a = r + dr, b = c + dc
                let w = grid[r][c] == d + 1 ? 0 : 1
                guard a >= 0, a < m, b >= 0, b < n,
                      k + w < best[a][b] else { continue }
                best[a][b] = k + w
                if w == 0 { cur.append((a, b)) } else { next.append((a, b)) }
            }
        }
        cur = next; k += 1
    }
    return -1
}"""},
 ],
 "dry": {"intro": "the first example · approach 2",
  "headers": ["Level k", "Reached free at this cost"],
  "rows": [["0","row 0: (0,0) → (0,3)"],["1","row 1 via (0,3) down: (1,3) → (1,0)"],["2","row 2 via (1,0) down: (2,0) → (2,3)"],["3","(3,3) via (2,3) down → 3 ✓"]],
  "hit": 3},
 "side": [["Dijkstra", "O(mn log mn)", "O(mn)", "General"],
          ["0-1 BFS", "O(mn)", "O(mn)", "Default answer"]],
 "trigger": "\"Follow for free, deviate for a fee\" → 0/1 edge weights → <b>0-1 BFS</b>.",
 "edges": "Arrows already lead to the end → 0 · 1 × 1 grid → 0 · arrows pointing off the grid.",
 "related": "#2290 Minimum Obstacle Removal to Reach Corner · #3650 Minimum Cost Path with Edge Reversals · #1293 Shortest Path in a Grid with Obstacles Elimination",
 "recall": "w = arrow matches ? 0 : 1; level queues: 0 → cur, 1 → next.",
}

CONNECT_POINTS = {
 "id": "min-cost-connect-points", "lc": 1584, "title": "Min Cost to Connect All Points", "diff": "Medium",
 "tags": ["Minimum spanning tree", "Prim", "Kruskal"], "tech": "Complete graph with Manhattan weights → MST",
 "problem": ["Connect all points (with Manhattan distances as edge costs) so every point is reachable from every other. Return the minimum total cost.",
             "That's a minimum spanning tree of the complete graph. Kruskal sorts all n² edges and adds the cheapest that joins two components. Prim grows one tree, always attaching the closest outside point; with an array of best distances it runs in O(n²) without building edges at all."],
 "bullets": ["1 ≤ n ≤ 1000; coordinates up to ±10⁶."],
 "example": "[[0,0],[2,2],[3,10],[5,2],[7,0]] → 20",
 "example_note": "Edges 4 + 3 + 4 + 9 (one optimal tree).",
 "approaches": [
  {"title": "Kruskal over all pairs", "time": "O(n² log n)", "space": "O(n²)",
   "intuition": "list every pair with its distance, sort, and add edges that join different components until n − 1 are used.",
   "steps": ["Build n(n − 1)/2 edges.", "Sort by cost.", "union succeeds → add the cost; stop at n − 1 edges."],
   "note": "Half a million edges at n = 1000; sorting them dominates.",
   "code": """func minCostConnectPoints(_ points: [[Int]]) -> Int {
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
}"""},
  {"title": "Prim with a distance array", "time": "O(n²)", "space": "O(n)",
   "intuition": "best[v] = cheapest edge from the tree to v. Repeatedly take the closest point not yet in the tree, add its cost, and lower best[] through it.",
   "steps": ["best[0] = 0, others ∞.", "n times: u = argmin best among outside points.", "Add best[u]; update best[v] with dist(u, v)."],
   "note": "Optimal for dense graphs: no heap, no edge list.",
   "code": """func minCostConnectPoints(_ points: [[Int]]) -> Int {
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
}"""},
 ],
 "dry": {"intro": "the example · approach 2 (points 0 … 4)",
  "headers": ["Add", "Cost", "Total"],
  "rows": [["0 (0,0)","0","0"],["1 (2,2)","4","4"],["3 (5,2)","3","7"],["4 (7,0)","4","11"],["2 (3,10)","9","20 ✓"]],
  "hit": 4},
 "side": [["Kruskal", "O(n² log n)", "O(n²)", "Sparse graphs"],
          ["Prim (array)", "O(n²)", "O(n)", "Default for dense"]],
 "trigger": "Connect everything at <b>minimum total cost</b> → minimum spanning tree (Prim for dense, Kruskal for sparse).",
 "edges": "One point → 0 · duplicate coordinates (cost 0) · collinear points.",
 "related": "#1135 Connecting Cities With Minimum Cost · #1168 Optimize Water Distribution · #1489 Critical and Pseudo-Critical Edges",
 "recall": "Prim: best[] array; pick min outside; add; relax best through it.",
}

CITIES = {
 "id": "connecting-cities-min-cost", "lc": 1135, "title": "Connecting Cities With Minimum Cost", "diff": "Medium",
 "tags": ["Minimum spanning tree", "Kruskal", "Prim", "Premium"], "tech": "MST on an edge list; −1 if not connected",
 "problem": ["n cities (1 … n) and connections [x, y, cost]. Return the minimum cost to connect all cities, or −1 if impossible.",
             "A minimum spanning tree on a sparse edge list. Kruskal: sort edges, add each one that joins two components. Prim with a heap: grow from city 1, always taking the cheapest edge leaving the tree. Either way, fewer than n − 1 useful edges means the graph was disconnected."],
 "bullets": ["1 ≤ n ≤ 10⁴; up to 10⁴ connections.", "LeetCode Premium problem."],
 "example": "n = 3, [[1, 2, 5], [1, 3, 6], [2, 3, 1]] → 6\nn = 4, [[1, 2, 3], [3, 4, 4]] → -1",
 "example_note": "First: edges 2–3 (1) and 1–2 (5).",
 "approaches": [
  {"title": "Kruskal", "time": "O(E log E)", "space": "O(n)",
   "intuition": "sort by cost; union each edge's ends if they're in different components, adding its cost.",
   "steps": ["Sort connections by cost.", "union succeeds → total += cost; used += 1.", "used == n − 1 ? total : −1."],
   "note": "DSU from Number of Provinces, sized n + 1 for 1-indexing.",
   "code": """func minimumCost(_ n: Int, _ connections: [[Int]]) -> Int {
    var dsu = DSU(n + 1), total = 0, used = 0
    for c in connections.sorted(by: { $0[2] < $1[2] }) {
        if dsu.union(c[0], c[1]) { total += c[2]; used += 1 }
    }
    return used == n - 1 ? total : -1  // fewer → disconnected
}"""},
  {"title": "Prim with a min-heap", "time": "O(E log E)", "space": "O(n + E)",
   "intuition": "start at city 1; pop the cheapest edge; if its city is new, add it and push its edges.",
   "steps": ["Heap (0, 1).", "Pop (w, u); in tree → skip; else add w, push edges of u.", "All n cities reached ? total : −1."],
   "note": "Lazy Prim: stale heap entries are skipped.",
   "code": """func minimumCost(_ n: Int, _ connections: [[Int]]) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n + 1)
    for c in connections {
        adj[c[0]].append((c[1], c[2])); adj[c[1]].append((c[0], c[2]))
    }
    var inTree = [Bool](repeating: false, count: n + 1)
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }  // (cost, city)
    h.push((0, 1))
    var total = 0, count = 0
    while let t = h.pop() {
        let (w, u) = t
        if inTree[u] { continue }
        inTree[u] = true; total += w; count += 1
        for (v, x) in adj[u] where !inTree[v] { h.push((x, v)) }
    }
    return count == n ? total : -1
}"""},
 ],
 "dry": {"intro": "n = 3, [[1, 2, 5], [1, 3, 6], [2, 3, 1]] · approach 1",
  "headers": ["Edge (sorted)", "union", "total"],
  "rows": [["2–3 (1)","merge","1"],["1–2 (5)","merge","6"],["1–3 (6)","already joined","6 → used 2 = n − 1 ✓"]],
  "hit": 2},
 "side": [["Kruskal", "O(E log E)", "O(n)", "Default answer"],
          ["Prim + heap", "O(E log E)", "O(n + E)", "Adjacency input"]],
 "trigger": "MST on an <b>edge list</b> → Kruskal; check n − 1 edges for connectivity.",
 "edges": "n = 1 → 0 · disconnected → −1 · parallel connections with different costs.",
 "related": "#1584 Min Cost to Connect All Points · #1168 Optimize Water Distribution · #1489 Critical and Pseudo-Critical Edges",
 "recall": "sort edges; union adds cost; used == n − 1 ? total : −1.",
}

WATER = {
 "id": "optimize-water-distribution", "lc": 1168, "title": "Optimize Water Distribution in a Village", "diff": "Hard",
 "tags": ["Minimum spanning tree", "Virtual node", "Premium"], "tech": "A well is an edge to an imaginary water source",
 "problem": ["n houses: building a well in house i costs wells[i − 1]; pipes [a, b, cost] connect houses. Every house needs water from a well, directly or through pipes. Return the minimum total cost.",
             "Add an imaginary node 0, the water source, with an edge to every house costing that house's well. Any valid plan is then a spanning tree of nodes 0 … n, and the cheapest plan is the minimum spanning tree."],
 "bullets": ["2 ≤ n ≤ 10⁴; up to 10⁴ pipes.", "LeetCode Premium problem."],
 "example": "n = 3, wells = [1, 2, 2]\npipes = [[1, 2, 1], [2, 3, 1]] → 3",
 "example_note": "Well at house 1 (1) plus both pipes (1 + 1).",
 "approaches": [
  {"title": "Kruskal with a virtual well node", "time": "O((n + P) log(n + P))", "space": "O(n + P)",
   "intuition": "edges = (0, i, wells[i − 1]) for every house plus the pipes; Kruskal over n + 1 nodes.",
   "steps": ["Add well edges from node 0.", "Sort all edges by cost.", "Union, summing costs."],
   "note": "Always connected thanks to the well edges.",
   "code": """func minCostToSupplyWater(_ n: Int, _ wells: [Int],
                          _ pipes: [[Int]]) -> Int {
    let edges = wells.enumerated().map { [0, $0.offset + 1, $0.element] }
        + pipes  // node 0 = the water source
    var dsu = DSU(n + 1), total = 0
    for e in edges.sorted(by: { $0[2] < $1[2] }) where dsu.union(e[0], e[1]) {
        total += e[2]
    }
    return total
}"""},
  {"title": "Prim from the virtual node", "time": "O((n + P) log(n + P))", "space": "O(n + P)",
   "intuition": "start the tree at node 0; its edges are the wells. Grow by the cheapest edge leaving the tree.",
   "steps": ["adj[0] gets every well edge.", "Lazy Prim from node 0.", "Sum the accepted edges."],
   "note": "The first house always attaches through its well.",
   "code": """func minCostToSupplyWater(_ n: Int, _ wells: [Int],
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
}"""},
 ],
 "dry": {"intro": "the example · approach 1",
  "headers": ["Edge (sorted)", "union", "total"],
  "rows": [["0–1 well (1)","merge","1"],["1–2 pipe (1)","merge","2"],["2–3 pipe (1)","merge","3"],["0–2, 0–3 wells (2)","already joined","3 ✓"]],
  "hit": 3},
 "side": [["Kruskal + virtual", "O((n + P) log)", "O(n + P)", "Default answer"],
          ["Prim + virtual", "O((n + P) log)", "O(n + P)", "Adjacency style"]],
 "trigger": "Each node can be \"served\" on its own for a price or via links → <b>virtual source node</b> + MST.",
 "edges": "All wells cheapest · one big pipe network · duplicate pipes.",
 "related": "#1584 Min Cost to Connect All Points · #1135 Connecting Cities With Minimum Cost · #2492 Minimum Score of a Path Between Two Cities",
 "recall": "edge (0, i, well cost) for each house + pipes; MST over n + 1 nodes.",
}

CRITICAL = {
 "id": "critical-pseudo-critical-edges", "lc": 1489, "title": "Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree", "diff": "Hard",
 "tags": ["Kruskal", "Edge classification"], "tech": "Skip an edge → worse? critical. Force it → same? pseudo-critical",
 "problem": ["Return the indices of critical edges (in every MST) and pseudo-critical edges (in some but not all MSTs) of a weighted undirected graph.",
             "Compute the MST weight once. An edge is critical if building the MST without it costs more or fails to connect. Otherwise it's pseudo-critical if forcing it in first still achieves the optimal weight."],
 "bullets": ["2 ≤ n ≤ 100; 1 ≤ edges ≤ min(200, n(n − 1)/2); the graph is connected."],
 "example": "n = 5, edges =\n[[0,1,1],[1,2,1],[2,3,2],[0,3,2],\n [0,4,3],[3,4,3],[1,4,6]]\n→ [[0, 1], [2, 3, 4, 5]]",
 "example_note": "Edge 6 (weight 6) is in no MST.",
 "approaches": [
  {"title": "Kruskal with one edge skipped or forced", "time": "O(E² α(n))", "space": "O(n + E)",
   "intuition": "mst(skip, force) runs Kruskal over the sorted edges, optionally adding one edge first or leaving one out, and returns ∞ if the result isn't connected.",
   "steps": ["base = mst(−1, −1).", "mst(skip: i) &gt; base → critical.", "Else mst(force: i) == base → pseudo-critical."],
   "note": "E ≤ 200 makes E Kruskal runs cheap.",
   "code": """func findCriticalAndPseudoCriticalEdges(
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
}""",
   "why": "<b>Why it works:</b> an edge in every MST is exactly one whose removal raises the optimum. An edge in at least one MST is one that can be forced in without raising it. A faster method groups equal weights and finds bridges, but E ≤ 200 makes this unnecessary."},
 ],
 "dry": {"intro": "the example · base MST weight = 7",
  "headers": ["Edge", "Skip it", "Force it", "Class"],
  "rows": [["0 (0–1, 1)","8","","critical"],["1 (1–2, 1)","8","","critical"],["2, 3 (weight 2)","7","7","pseudo"],["4, 5 (weight 3)","7","7","pseudo"],["6 (1–4, 6)","7","10","neither ✓"]],
  "hit": 4},
 "side": [["Skip / force Kruskal", "O(E² α)", "O(n + E)", "Default answer"]],
 "trigger": "\"Is this edge in every / some MST?\" → compare MST weight with the edge <b>removed</b> and <b>forced</b>.",
 "edges": "All weights equal → many pseudo-critical · bridges are always critical · a tree input → all critical.",
 "related": "#1584 Min Cost to Connect All Points · #1192 Critical Connections in a Network · #1135 Connecting Cities With Minimum Cost",
 "recall": "base = mst(); skip i raises it → critical; else force i keeps it → pseudo.",
}

STABILITY = {
 "id": "maximize-spanning-tree-stability", "lc": 3600, "title": "Maximize Spanning Tree Stability with Upgrades", "diff": "Hard",
 "tags": ["Maximum spanning tree", "Binary search", "Union-find"], "tech": "Must edges are fixed; upgrade the weakest optional edges",
 "problem": ["edges[i] = [u, v, strength, must]. A spanning tree must contain every must edge. You may double the strength of up to k optional edges (each at most once). Stability = the smallest strength in the tree. Return the maximum stability, or −1 if no valid spanning tree exists.",
             "Must edges are forced (a cycle among them → −1). For the rest, a maximum spanning tree maximises every edge's rank at once, so take it and double its k weakest optional edges. Alternatively, binary-search the stability: a threshold works if free edges plus at most k upgraded ones connect everything."],
 "bullets": ["2 ≤ n ≤ 10⁵; up to 10⁵ edges; 1 ≤ strength ≤ 10⁵; 0 ≤ k ≤ n."],
 "example": "n = 3, [[0,1,2,1],[1,2,3,0]], k = 1 → 2\nn = 3, [[0,1,4,0],[1,2,3,0],[0,2,1,0]]\nk = 2 → 6\nall must edges in a cycle → -1",
 "example_note": "Second: use 4 and 3, double both → 8 and 6.",
 "approaches": [
  {"title": "Binary search on stability + union-find check", "time": "O(E α · log S)", "space": "O(n)",
   "intuition": "ok(t): every must edge has strength ≥ t; add optional edges with strength ≥ t for free; then those with 2 · strength ≥ t, spending one upgrade per merge. Connected within k upgrades → feasible.",
   "steps": ["Pre-check: must edges acyclic; whole graph connected.", "ok(t) as described.", "Largest t with ok(t), searching 0 … 2 · max strength."],
   "note": "Free edges first means upgrades are only spent where needed.",
   "code": """func maxStability(_ n: Int, _ edges: [[Int]], _ k: Int) -> Int {
    var all = DSU(n)
    for e in edges where e[3] == 1 && !all.union(e[0], e[1]) {
        return -1  // the must edges form a cycle
    }
    for e in edges { all.union(e[0], e[1]) }
    if all.count > 1 { return -1 }  // can't connect at all
    func ok(_ t: Int) -> Bool {
        var dsu = DSU(n), left = k
        for e in edges where e[3] == 1 {
            if e[2] < t { return false }
            dsu.union(e[0], e[1])
        }
        for e in edges where e[3] == 0 && e[2] >= t { dsu.union(e[0], e[1]) }
        for e in edges where e[3] == 0 && e[2] < t && 2 * e[2] >= t {
            if left > 0 && dsu.union(e[0], e[1]) { left -= 1 }
        }
        return dsu.count == 1
    }
    var lo = 0, hi = 2 * edges.map { $0[2] }.max()!
    while lo < hi {
        let mid = (lo + hi + 1) / 2
        if ok(mid) { lo = mid } else { hi = mid - 1 }
    }
    return lo
}"""},
  {"title": "Maximum spanning tree, then upgrade the weakest k", "time": "O(E log E)", "space": "O(n)",
   "intuition": "after the forced must edges, add optional edges from strongest to weakest (Kruskal for a maximum tree). Sort the optional edges used, double the k weakest; the answer is the minimum of the must edges and the upgraded optional edges.",
   "steps": ["Union must edges (cycle → −1); mustMin = their minimum.", "Optional edges by strength desc; keep those that merge.", "Not connected → −1; double the k smallest kept; return the overall minimum."],
   "note": "A maximum spanning tree is best at every rank, so no other tree can beat it after upgrades.",
   "code": """func maxStability(_ n: Int, _ edges: [[Int]], _ k: Int) -> Int {
    var dsu = DSU(n), mustMin = Int.max, used: [Int] = []
    for e in edges where e[3] == 1 {
        if !dsu.union(e[0], e[1]) { return -1 }  // cycle of musts
        mustMin = min(mustMin, e[2])
    }
    let optional = edges.filter { $0[3] == 0 }.sorted { $0[2] > $1[2] }
    for e in optional where dsu.union(e[0], e[1]) {
        used.append(e[2])  // strongest first: max spanning tree
    }
    if dsu.count > 1 { return -1 }
    used.sort()  // weakest first
    for i in 0..<min(k, used.count) { used[i] *= 2 }
    return min(mustMin, used.min() ?? .max)
}"""},
 ],
 "dry": {"intro": "n = 3, [[0,1,4,0],[1,2,3,0],[0,2,1,0]], k = 2 · approach 2",
  "headers": ["Step", "Edges kept", "Strengths"],
  "rows": [["max spanning tree","0–1 (4), 1–2 (3)","4, 3"],["0–2 (1)","already joined",""],["double the 2 weakest","","8, 6 → min 6 ✓"]],
  "hit": 2},
 "side": [["Binary search + DSU", "O(E α log S)", "O(n)", "Threshold view"],
          ["Max spanning tree", "O(E log E)", "O(n)", "Default answer"]],
 "trigger": "Maximise the <b>weakest edge</b> of a spanning tree → maximum spanning tree (or binary search the threshold with union-find).",
 "edges": "Must edges forming a cycle → −1 · disconnected graph → −1 · k larger than the optional edges used.",
 "related": "#1584 Min Cost to Connect All Points · #1631 Path With Minimum Effort · #1489 Critical and Pseudo-Critical Edges",
 "recall": "force musts; Kruskal max on optionals; double the k weakest; min of all.",
}

WEIGHTED = [NETWORK_DELAY, CHEAPEST, MAX_PROB, MIN_EFFORT, MAX_MIN, MAZE2, LAST_ROOM, CONVERT, REVERSALS, SWIM, SUBGRAPH]
ZERO_ONE_BFS = [OBSTACLE_REMOVAL, VALID_PATH]
MST = [CONNECT_POINTS, CITIES, WATER, CRITICAL, STABILITY]
