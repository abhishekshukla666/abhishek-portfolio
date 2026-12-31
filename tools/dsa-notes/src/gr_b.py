# Topic 23 · Graphs I, part B: BFS Shortest Path (Unweighted) and Bipartite (12 problems).
# Tested in /home/claude/tests/g1_ports_b.py. `dirs` and Heap<T> as in the topic lead.

ROTTING = {
 "id": "rotting-oranges", "lc": 994, "title": "Rotting Oranges", "diff": "Medium",
 "tags": ["Multi-source BFS", "Grid"], "tech": "Start BFS from every rotten orange at once",
 "problem": ["0 is empty, 1 a fresh orange, 2 a rotten one. Each minute, fresh oranges next to a rotten one rot. Return the minutes until none are fresh, or −1 if some never rot.",
             "Rot spreads like a wave from all rotten oranges at the same time. Put all of them in the queue at minute 0; each BFS level is one minute. Count fresh oranges so you know at the end whether any were never reached."],
 "bullets": ["1 ≤ m, n ≤ 10."],
 "example": "[[2, 1, 1],\n [1, 1, 0],\n [0, 1, 1]] → 4\n[[2, 1, 1],\n [0, 1, 1],\n [1, 0, 1]] → -1\n[[0, 2]] → 0",
 "example_note": "Second: the bottom-left orange is cut off.",
 "approaches": [
  {"title": "Simulate minute by minute", "time": "O((m · n)²)", "space": "O(m · n)",
   "intuition": "each minute, scan the grid and rot every fresh orange that has a rotten neighbour (writing into a copy so this minute's rot doesn't spread twice). Stop when nothing changes.",
   "steps": ["next = copy; fresh next to rotten → 2 in next.", "Nothing changed → stop; else minutes += 1.", "Any 1 left → −1."],
   "note": "Up to m · n minutes, each a full scan.",
   "code": """func orangesRotting(_ grid: [[Int]]) -> Int {
    var g = grid, minutes = 0
    let m = g.count, n = g[0].count
    while true {
        var next = g, changed = false
        for r in 0..<m {
            for c in 0..<n where g[r][c] == 1 {
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n, g[nr][nc] == 2 {
                        next[r][c] = 2; changed = true; break
                    }
                }
            }
        }
        if !changed { break }
        g = next; minutes += 1
    }
    return g.joined().contains(1) ? -1 : minutes
}"""},
  {"title": "Multi-source BFS", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "queue every rotten orange; count fresh ones. Process the queue one level at a time; each level rots the fresh neighbours and is one minute.",
   "steps": ["Queue all 2s; fresh = number of 1s.", "While queue and fresh &gt; 0: process one level, minutes += 1.", "fresh == 0 ? minutes : −1."],
   "note": "Stopping when fresh hits 0 avoids counting a last empty minute.",
   "code": """func orangesRotting(_ grid: [[Int]]) -> Int {
    var g = grid, q: [(Int, Int)] = [], fresh = 0
    let m = g.count, n = g[0].count
    for r in 0..<m {
        for c in 0..<n {
            if g[r][c] == 2 { q.append((r, c)) }
            if g[r][c] == 1 { fresh += 1 }
        }
    }
    var head = 0, minutes = 0
    while head < q.count && fresh > 0 {
        let end = q.count  // this level = this minute
        while head < end {
            let (r, c) = q[head]; head += 1
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                if nr >= 0, nr < m, nc >= 0, nc < n, g[nr][nc] == 1 {
                    g[nr][nc] = 2; fresh -= 1; q.append((nr, nc))
                }
            }
        }
        minutes += 1
    }
    return fresh == 0 ? minutes : -1
}"""},
 ],
 "dry": {"intro": "the first example · approach 2",
  "headers": ["Minute", "Newly rotten", "fresh left"],
  "rows": [["0","(0, 0) is the source","6"],["1","(0, 1) (1, 0)","4"],["2","(0, 2) (1, 1)","2"],["3","(2, 1)","1"],["4","(2, 2)","0 → 4 ✓"]],
  "hit": 4},
 "side": [["Simulate", "O((mn)²)", "O(mn)", "Brute force"],
          ["Multi-source BFS", "O(mn)", "O(mn)", "Default answer"]],
 "trigger": "Something spreads from <b>many starting points at once</b>, one step per tick → multi-source BFS, one level per tick.",
 "edges": "No fresh oranges → 0 · fresh but no rotten → −1 · unreachable pockets.",
 "related": "#542 01 Matrix · #286 Walls and Gates · #1162 As Far from Land as Possible",
 "recall": "queue all 2s, count 1s; BFS level = minute; fresh == 0 ? minutes : −1.",
}

ZERO_ONE = {
 "id": "01-matrix", "lc": 542, "title": "01 Matrix", "diff": "Medium",
 "tags": ["Multi-source BFS", "DP"], "tech": "BFS outward from all zeros",
 "problem": ["For each cell of a 0/1 matrix, return the distance (in up/down/left/right steps) to the nearest 0.",
             "Searching from each 1 repeats work. Turn it around: all 0s are distance 0, so start a BFS from every 0 at once; the first time the wave reaches a cell is its distance. Alternatively, two DP sweeps (top-left, then bottom-right) cover every direction a shortest path can come from."],
 "bullets": ["1 ≤ m · n ≤ 10⁴; at least one 0."],
 "example": "[[0, 0, 0],\n [0, 1, 0],\n [1, 1, 1]]\n→ [[0, 0, 0],\n   [0, 1, 0],\n   [1, 2, 1]]",
 "example_note": "The middle of the bottom row is two steps from any 0.",
 "approaches": [
  {"title": "BFS from every 1", "time": "O((m · n)²)", "space": "O(m · n)",
   "intuition": "for each 1, BFS outward until the first 0 appears.",
   "steps": ["Per 1: BFS with its own seen set.", "First 0 found → distance; stop that search."],
   "note": "A labelled break exits both loops.",
   "code": """func updateMatrix(_ mat: [[Int]]) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    var d = mat
    for sr in 0..<m {
        for sc in 0..<n where mat[sr][sc] == 1 {
            var seen: Set = [sr * n + sc], q = [(sr, sc, 0)], head = 0
            search: while head < q.count {
                let (r, c, dist) = q[head]; head += 1
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    guard nr >= 0, nr < m, nc >= 0, nc < n,
                          seen.insert(nr * n + nc).inserted
                    else { continue }
                    if mat[nr][nc] == 0 { d[sr][sc] = dist + 1; break search }
                    q.append((nr, nc, dist + 1))
                }
            }
        }
    }
    return d
}"""},
  {"title": "Multi-source BFS from the zeros", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "every 0 starts in the queue with distance 0; each other cell is −1 (unreached). The first visit sets its distance to the parent's + 1.",
   "steps": ["d = 0 for zeros, −1 otherwise; queue the zeros.", "Pop; unreached neighbour → d + 1, queue it."],
   "note": "Each cell is queued once.",
   "code": """func updateMatrix(_ mat: [[Int]]) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    var d = mat.map { $0.map { $0 == 0 ? 0 : -1 } }  // -1 = unreached
    var q: [(Int, Int)] = [], head = 0
    for r in 0..<m {
        for c in 0..<n where mat[r][c] == 0 { q.append((r, c)) }
    }
    while head < q.count {
        let (r, c) = q[head]; head += 1
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, d[nr][nc] == -1 {
                d[nr][nc] = d[r][c] + 1; q.append((nr, nc))
            }
        }
    }
    return d
}"""},
  {"title": "Two DP sweeps", "time": "O(m · n)", "space": "O(1) extra",
   "intuition": "a shortest path to the nearest 0 comes in from some mix of directions. Sweep top-left → bottom-right using up and left neighbours, then bottom-right → top-left using down and right.",
   "steps": ["d = 0 for zeros, m + n (∞) otherwise.", "Pass 1: d = min(d, up + 1, left + 1).", "Pass 2: d = min(d, down + 1, right + 1)."],
   "note": "No queue at all; two linear passes.",
   "code": """func updateMatrix(_ mat: [[Int]]) -> [[Int]] {
    let m = mat.count, n = mat[0].count, inf = m + n
    var d = mat.map { $0.map { $0 == 0 ? 0 : inf } }
    for r in 0..<m {
        for c in 0..<n where d[r][c] > 0 {  // from up and left
            if r > 0 { d[r][c] = min(d[r][c], d[r - 1][c] + 1) }
            if c > 0 { d[r][c] = min(d[r][c], d[r][c - 1] + 1) }
        }
    }
    for r in stride(from: m - 1, through: 0, by: -1) {
        for c in stride(from: n - 1, through: 0, by: -1)
        where d[r][c] > 0 {  // from down and right
            if r < m - 1 { d[r][c] = min(d[r][c], d[r + 1][c] + 1) }
            if c < n - 1 { d[r][c] = min(d[r][c], d[r][c + 1] + 1) }
        }
    }
    return d
}"""},
 ],
 "dry": {"intro": "the example · approach 3 (∞ = 5)",
  "headers": ["Cell", "Pass 1 (up, left)", "Pass 2 (down, right)"],
  "rows": [["(1, 1)","up 0 + 1 = 1","1"],["(2, 0)","up 0 + 1 = 1","1"],["(2, 1)","min(up 1, left 1) + 1 = 2","2"],["(2, 2)","up 0 + 1 = 1","1 ✓"]],
  "hit": 3},
 "side": [["BFS from each 1", "O((mn)²)", "O(mn)", "Brute force"],
          ["Multi-source BFS", "O(mn)", "O(mn)", "Default answer"],
          ["Two DP sweeps", "O(mn)", "O(1)", "No queue"]],
 "trigger": "\"Distance to the nearest X\" for every cell → <b>BFS from all X at once</b> (or two directional DP sweeps).",
 "edges": "All zeros · a single 0 in a corner · one row.",
 "related": "#994 Rotting Oranges · #286 Walls and Gates · #1162 As Far from Land as Possible",
 "recall": "queue all 0s; first visit = distance; or DP min over up/left, then down/right.",
}

WALLS_GATES = {
 "id": "walls-and-gates", "lc": 286, "title": "Walls and Gates", "diff": "Medium",
 "tags": ["Multi-source BFS", "Premium"], "tech": "BFS from all gates; first arrival is the nearest gate",
 "problem": ["rooms holds −1 (wall), 0 (gate) or INF = 2³¹ − 1 (empty room). Fill each empty room in place with the distance to its nearest gate; leave INF where no gate is reachable.",
             "Exactly 01 Matrix with walls: start from all gates together, and a room's distance is set the first time the wave reaches it. Only INF cells are ever entered, which also skips walls and gates."],
 "bullets": ["1 ≤ m, n ≤ 250.", "LeetCode Premium problem."],
 "example": "INF  -1   0  INF        3  -1   0   1\nINF INF INF  -1   →    2   2   1  -1\nINF  -1 INF  -1        1  -1   2  -1\n  0  -1 INF INF        0  -1   3   4",
 "example_note": "INF stands for 2147483647.",
 "approaches": [
  {"title": "BFS from each gate separately", "time": "O(k · m · n)", "space": "O(m · n)",
   "intuition": "run a BFS from every gate and lower a room's value whenever this gate reaches it sooner. A room that isn't improved isn't expanded further.",
   "steps": ["For each gate: BFS.", "Neighbour value &gt; current + 1 → set it, queue it."],
   "note": "k gates means up to k full searches.",
   "code": """func wallsAndGates(_ rooms: inout [[Int]]) {
    let m = rooms.count, n = rooms[0].count
    for gr in 0..<m {
        for gc in 0..<n where rooms[gr][gc] == 0 {
            var q = [(gr, gc)], head = 0
            while head < q.count {
                let (r, c) = q[head]; head += 1
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n,
                       rooms[nr][nc] > rooms[r][c] + 1 {  // closer now
                        rooms[nr][nc] = rooms[r][c] + 1
                        q.append((nr, nc))
                    }
                }
            }
        }
    }
}"""},
  {"title": "Multi-source BFS from all gates", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "queue every gate at distance 0. BFS fills each INF room once, in order of distance, so the first value written is the nearest gate's.",
   "steps": ["Queue all cells equal to 0.", "Pop; INF neighbour → current + 1, queue it."],
   "note": "Walls (−1) and gates (0) are never INF, so they're skipped for free.",
   "code": """func wallsAndGates(_ rooms: inout [[Int]]) {
    let m = rooms.count, n = rooms[0].count, inf = Int(Int32.max)
    var q: [(Int, Int)] = [], head = 0
    for r in 0..<m {
        for c in 0..<n where rooms[r][c] == 0 { q.append((r, c)) }
    }
    while head < q.count {
        let (r, c) = q[head]; head += 1
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, rooms[nr][nc] == inf {
                rooms[nr][nc] = rooms[r][c] + 1; q.append((nr, nc))
            }
        }
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["BFS level", "Rooms filled"],
  "rows": [["0","gates (0, 2) and (3, 0)"],["1","(0, 3) (1, 2) (2, 0)"],["2","(1, 1) (2, 2) (1, 0)"],["3","(0, 0) (3, 2)"],["4","(3, 3) ✓"]],
  "hit": 4},
 "side": [["BFS per gate", "O(k · mn)", "O(mn)", "Few gates"],
          ["Multi-source BFS", "O(mn)", "O(mn)", "Default answer"]],
 "trigger": "Nearest-of-many-sources distance on a grid with obstacles → <b>multi-source BFS</b>.",
 "edges": "No gates (everything stays INF) · rooms walled off · gates next to each other.",
 "related": "#542 01 Matrix · #994 Rotting Oranges · #317 Shortest Distance from All Buildings",
 "recall": "queue all gates; INF neighbour → current + 1.",
}

BINARY_MATRIX = {
 "id": "shortest-path-binary-matrix", "lc": 1091, "title": "Shortest Path in Binary Matrix", "diff": "Medium",
 "tags": ["BFS", "8 directions", "A*"], "tech": "BFS over 8 neighbours; first arrival at the corner wins",
 "problem": ["In an n × n grid of 0s and 1s, return the length (number of cells) of the shortest clear path from the top-left to the bottom-right, moving in any of 8 directions through 0s. Return −1 if none exists.",
             "Every move costs the same, so BFS finds the shortest path: the first time the corner is dequeued, its distance is final. A* adds a sense of direction by also counting the moves still needed, so it usually explores fewer cells."],
 "bullets": ["1 ≤ n ≤ 100; start and end must both be 0."],
 "example": "[[0, 1], [1, 0]] → 2\n[[0, 0, 0],\n [1, 1, 0],\n [1, 1, 0]] → 4\n[[1, 0, 0], …] → -1",
 "example_note": "Path length counts cells, so a 1 × 1 grid of 0 gives 1.",
 "approaches": [
  {"title": "BFS with a distance grid", "time": "O(n²)", "space": "O(n²)",
   "intuition": "dist[0][0] = 1. Pop cells in order; any of the 8 neighbours that is clear and unvisited gets dist + 1.",
   "steps": ["Blocked start or end → −1.", "Pop; reached the corner → return dist.", "dr, dc in −1…1: clear and dist 0 → dist + 1, queue."],
   "note": "(0, 0) offset skips itself because its dist is already set.",
   "code": """func shortestPathBinaryMatrix(_ grid: [[Int]]) -> Int {
    let n = grid.count
    guard grid[0][0] == 0, grid[n - 1][n - 1] == 0 else { return -1 }
    var dist = [[Int]](repeating: [Int](repeating: 0, count: n),
                       count: n)
    dist[0][0] = 1  // the length counts cells
    var q = [(0, 0)], head = 0
    while head < q.count {
        let (r, c) = q[head]; head += 1
        if r == n - 1 && c == n - 1 { return dist[r][c] }
        for dr in -1...1 {
            for dc in -1...1 {
                let nr = r + dr, nc = c + dc
                if nr >= 0, nr < n, nc >= 0, nc < n,
                   grid[nr][nc] == 0, dist[nr][nc] == 0 {
                    dist[nr][nc] = dist[r][c] + 1; q.append((nr, nc))
                }
            }
        }
    }
    return -1
}"""},
  {"title": "A* with the Chebyshev distance", "time": "O(n² log n)", "space": "O(n²)",
   "intuition": "order the frontier by g + h, where g is the path so far and h = max(rows left, columns left) is the fewest moves still possible with diagonals. h never overestimates, so the first time the corner is popped its g is optimal.",
   "steps": ["Heap of (g + h, g, r, c), smallest first.", "Pop; stale (g &gt; best) → skip; corner → return g.", "Neighbour improves best → push with g + 1."],
   "note": "Same worst case as BFS, but heads toward the goal on open grids.",
   "code": """func shortestPathBinaryMatrix(_ grid: [[Int]]) -> Int {
    let n = grid.count
    guard grid[0][0] == 0, grid[n - 1][n - 1] == 0 else { return -1 }
    func h(_ r: Int, _ c: Int) -> Int { max(n - 1 - r, n - 1 - c) }
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: n)
    var open = Heap<(Int, Int, Int, Int)> { $0 < $1 }  // f, g, r, c
    best[0][0] = 1
    open.push((1 + h(0, 0), 1, 0, 0))
    while let t = open.pop() {
        let (g, r, c) = (t.1, t.2, t.3)
        if r == n - 1 && c == n - 1 { return g }
        if g > best[r][c] { continue }  // a stale entry
        for dr in -1...1 {
            for dc in -1...1 {
                let nr = r + dr, nc = c + dc
                guard nr >= 0, nr < n, nc >= 0, nc < n,
                      grid[nr][nc] == 0, g + 1 < best[nr][nc]
                else { continue }
                best[nr][nc] = g + 1
                open.push((g + 1 + h(nr, nc), g + 1, nr, nc))
            }
        }
    }
    return -1
}"""},
 ],
 "dry": {"intro": "[[0, 0, 0], [1, 1, 0], [1, 1, 0]] · approach 2",
  "headers": ["Pop (f, g, cell)", "Pushed"],
  "rows": [["(3, 1, (0, 0))","(4, 2, (0, 1))"],["(4, 2, (0, 1))","(5, 3, (0, 2)), (4, 3, (1, 2))"],["(4, 3, (1, 2))","(4, 4, (2, 2))"],["(4, 4, (2, 2))","corner → 4 ✓"]],
  "hit": 3},
 "side": [["BFS", "O(n²)", "O(n²)", "Default answer"],
          ["A*", "O(n² log n)", "O(n²)", "Large open grids"]],
 "trigger": "Fewest steps on an unweighted grid → <b>BFS</b>; add an admissible heuristic → <b>A*</b>.",
 "edges": "Blocked start or end → −1 · n = 1 → 1 · diagonal-only path.",
 "related": "#1293 Shortest Path in a Grid with Obstacles Elimination · #994 Rotting Oranges · #1730 Shortest Path to Get Food",
 "recall": "BFS over 8 directions; dist counts cells; first arrival at the corner.",
}

OPEN_LOCK = {
 "id": "open-the-lock", "lc": 752, "title": "Open the Lock", "diff": "Medium",
 "tags": ["BFS on states", "Bidirectional BFS"], "tech": "Each combination is a node with 8 neighbours",
 "problem": ["A lock with four wheels starts at \"0000\". One move turns one wheel up or down by one (9 ↔ 0 wraps). Avoiding every combination in deadends, return the fewest moves to reach target, or −1.",
             "There are only 10 000 combinations, each with exactly 8 neighbours: an implicit graph. BFS from 0000 gives the fewest moves. Searching from both ends and always growing the smaller frontier meets in the middle with far fewer states."],
 "bullets": ["1 ≤ deadends.length ≤ 500; target is not a dead end."],
 "example": "deadends = [\"0201\", \"0101\", \"0102\",\n            \"1212\", \"2002\"]\ntarget = \"0202\" → 6\ndeadends = [\"8888\"], \"0009\" → 1",
 "example_note": "0000 → 1000 → 1100 → 1200 → 1201 → 1202 → 0202.",
 "approaches": [
  {"title": "BFS over combinations as integers", "time": "O(10⁴ · 8)", "space": "O(10⁴)",
   "intuition": "treat a combination as 0 … 9999. Dead ends start out as visited, so BFS never enters them. turns(x) changes one digit by ±1.",
   "steps": ["seen = dead ends; 0000 dead → −1.", "Level by level; x == goal → steps.", "Queue unseen turns(x)."],
   "note": "Integers avoid building strings for every state.",
   "code": """func openLock(_ deadends: [String], _ target: String) -> Int {
    var seen = [Bool](repeating: false, count: 10_000)
    for d in deadends { seen[Int(d)!] = true }  // never enter
    let goal = Int(target)!
    if seen[0] { return -1 }
    seen[0] = true
    var q = [0], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {  // one BFS level
            let x = q[head]; head += 1
            if x == goal { return steps }
            for y in turns(x) where !seen[y] {
                seen[y] = true; q.append(y)
            }
        }
        steps += 1
    }
    return -1
}

func turns(_ x: Int) -> [Int] {  // one wheel ±1, with wrap
    var out: [Int] = []
    for p in [1, 10, 100, 1000] {
        let d = x / p % 10
        out.append(x + ((d + 1) % 10 - d) * p)
        out.append(x + ((d + 9) % 10 - d) * p)
    }
    return out
}"""},
  {"title": "Bidirectional BFS", "time": "O(10⁴ · 8)", "space": "O(10⁴)",
   "intuition": "keep a frontier from 0000 and one from the target. Expand the smaller one by a level; if a new state is in the other frontier, the two searches have met.",
   "steps": ["front = {0}, back = {goal}; both marked visited.", "Expand the smaller; neighbour in the other set → steps + 1.", "Else add unvisited neighbours to the next frontier."],
   "note": "Same worst case, but typically explores a fraction of the states.",
   "code": """func openLock(_ deadends: [String], _ target: String) -> Int {
    var visited = Set(deadends.map { Int($0)! })
    let goal = Int(target)!
    if visited.contains(0) { return -1 }
    if goal == 0 { return 0 }
    var front: Set = [0], back: Set = [goal], steps = 0
    visited.insert(0); visited.insert(goal)
    while !front.isEmpty && !back.isEmpty {
        if front.count > back.count { (front, back) = (back, front) }
        var next = Set<Int>()
        for x in front {
            for y in turns(x) {
                if back.contains(y) { return steps + 1 }  // met
                if visited.insert(y).inserted { next.insert(y) }
            }
        }
        front = next; steps += 1
    }
    return -1
}"""},
 ],
 "dry": {"intro": "the first example · approach 1",
  "headers": ["steps", "States on this level", "Target?"],
  "rows": [["0","1 (0000)","no"],["1","8","no"],["2","31","no"],["3 … 5","86, 190, 356","no"],["6","576","0202 found → 6 ✓"]],
  "hit": 4},
 "side": [["BFS", "O(10⁴ · 8)", "O(10⁴)", "Default answer"],
          ["Bidirectional BFS", "O(10⁴ · 8)", "O(10⁴)", "Faster in practice"]],
 "trigger": "Fewest moves between <b>states</b> with a fixed move set → BFS on the implicit graph; known goal → bidirectional.",
 "edges": "0000 is a dead end → −1 · target 0000 → 0 · target fully walled in → −1.",
 "related": "#127 Word Ladder · #433 Minimum Genetic Mutation · #773 Sliding Puzzle",
 "recall": "dead ends pre-visited; BFS levels over turns(x); bidirectional: grow the smaller side.",
}

MUTATION = {
 "id": "minimum-genetic-mutation", "lc": 433, "title": "Minimum Genetic Mutation", "diff": "Medium",
 "tags": ["BFS on states"], "tech": "One mutation = change one letter, staying inside the bank",
 "problem": ["Genes are 8-letter strings over A, C, G, T. One mutation changes one letter, and every intermediate gene must be in bank. Return the fewest mutations from startGene to endGene, or −1.",
             "Genes are nodes; two genes are linked when they differ in one letter and the target is in the bank. BFS levels count mutations. Neighbours can be found by comparing against every bank gene, or by trying all 8 × 3 single-letter changes."],
 "bullets": ["0 ≤ bank.length ≤ 10; all genes have length 8."],
 "example": "start = \"AACCGGTT\"\nend   = \"AAACGGTA\"\nbank  = [\"AACCGGTA\", \"AACCGCTA\",\n         \"AAACGGTA\"] → 2",
 "example_note": "AACCGGTT → AACCGGTA → AAACGGTA.",
 "approaches": [
  {"title": "BFS comparing with every bank gene", "time": "O(b² · 8)", "space": "O(b)",
   "intuition": "from each gene, any unused bank gene that differs in exactly one position is a neighbour.",
   "steps": ["Queue start; level = steps.", "Pop; equal to end → steps.", "Unused bank genes at distance 1 → mark, queue."],
   "note": "Ideal when the bank is tiny, as here.",
   "code": """func minMutation(_ startGene: String, _ endGene: String,
                 _ bank: [String]) -> Int {
    let genes = bank.map { Array($0) }, goal = Array(endGene)
    var used = [Bool](repeating: false, count: genes.count)
    var q = [Array(startGene)], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {
            let g = q[head]; head += 1
            if g == goal { return steps }
            for (i, b) in genes.enumerated() where !used[i] {
                if zip(g, b).filter({ $0 != $1 }).count == 1 {
                    used[i] = true; q.append(b)  // one mutation away
                }
            }
        }
        steps += 1
    }
    return -1
}"""},
  {"title": "BFS generating the 24 mutations", "time": "O(b · 8 · 4)", "space": "O(b)",
   "intuition": "try every position × every other letter and keep the results that are still unvisited in the bank. Removing a gene from the set marks it visited.",
   "steps": ["left = Set(bank).", "For each of 8 positions and each other letter: build s.", "left.remove(s) != nil → queue s."],
   "note": "Scales to big banks: the work per gene is fixed.",
   "code": """func minMutation(_ startGene: String, _ endGene: String,
                 _ bank: [String]) -> Int {
    var left = Set(bank)  // bank genes not yet visited
    var q = [startGene], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {
            let g = q[head]; head += 1
            if g == endGene { return steps }
            var chars = Array(g)
            for i in chars.indices {
                let original = chars[i]
                for x in "ACGT" where x != original {
                    chars[i] = x
                    let s = String(chars)
                    if left.remove(s) != nil { q.append(s) }
                }
                chars[i] = original
            }
        }
        steps += 1
    }
    return -1
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["steps", "Level", "Found in bank"],
  "rows": [["0","AACCGGTT","AACCGGTA"],["1","AACCGGTA","AACCGCTA, AAACGGTA"],["2","AACCGCTA, AAACGGTA","AAACGGTA = end → 2 ✓"]],
  "hit": 2, "mono": [1, 2]},
 "side": [["Compare with bank", "O(b² · 8)", "O(b)", "Tiny bank"],
          ["Generate mutations", "O(b · 32)", "O(b)", "Default answer"]],
 "trigger": "Word/string transformation one character at a time through a dictionary → <b>BFS</b>, neighbours by generating edits.",
 "edges": "start == end → 0 · end not in bank → −1 · empty bank.",
 "related": "#127 Word Ladder · #752 Open the Lock · #2059 Minimum Operations to Convert Number",
 "recall": "BFS; neighbours = 8 positions × 3 letters that are still in the bank set.",
}

KNIGHT = {
 "id": "minimum-knight-moves", "lc": 1197, "title": "Minimum Knight Moves", "diff": "Medium",
 "tags": ["BFS", "Symmetry", "Memoised DFS", "Premium"], "tech": "Fold the target into one quadrant",
 "problem": ["On an infinite chessboard a knight starts at (0, 0). Return the minimum number of moves to reach (x, y).",
             "The board is symmetric, so (x, y) needs as many moves as (|x|, |y|). BFS in that quadrant, allowing a small margin below 0 because some shortest paths dip slightly past the axes. A memoised recursion that always steps back toward the origin is even smaller."],
 "bullets": ["|x| + |y| ≤ 300.", "LeetCode Premium problem."],
 "example": "(2, 1) → 1\n(5, 5) → 4",
 "example_note": "Near the origin, (1, 1) takes 2 moves and (1, 0) takes 3.",
 "approaches": [
  {"title": "BFS in one quadrant with a margin", "time": "O(|x| · |y|)", "space": "O(|x| · |y|)",
   "intuition": "search from (0, 0) toward (|x|, |y|) but keep positions within −2 … target + 2 on both axes; going further away can't help.",
   "steps": ["tx = |x|, ty = |y|.", "BFS levels over the 8 knight moves.", "Skip positions below −2 or beyond the target + 2."],
   "note": "Encode a position as a·1024 + b for the visited set.",
   "code": """func minKnightMoves(_ x: Int, _ y: Int) -> Int {
    let tx = abs(x), ty = abs(y)  // symmetric in every quadrant
    let moves = [(1, 2), (2, 1), (2, -1), (1, -2),
                 (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
    var seen: Set = [0], q = [(0, 0)], head = 0, steps = 0
    while true {
        for _ in head..<q.count {
            let (a, b) = q[head]; head += 1
            if a == tx && b == ty { return steps }
            for (da, db) in moves {
                let na = a + da, nb = b + db
                guard na >= -2, nb >= -2, na <= tx + 2, nb <= ty + 2,
                      seen.insert(na * 1024 + nb).inserted
                else { continue }
                q.append((na, nb))
            }
        }
        steps += 1
    }
}"""},
  {"title": "Memoised DFS toward the origin", "time": "O(|x| · |y|)", "space": "O(|x| · |y|)",
   "intuition": "from (x, y) in the first quadrant, the best first move back is (−1, −2) or (−2, −1), folded back with abs. Base cases: x + y = 0 → 0 and x + y = 2 (i.e. (1, 1), (2, 0), (0, 2)) → 2.",
   "steps": ["dfs(0, 0) = 0; x + y == 2 → 2.", "dfs(x, y) = 1 + min(dfs(|x − 1|, |y − 2|), dfs(|x − 2|, |y − 1|)).", "Memoise by x · 1024 + y."],
   "note": "Visits only states on the way back, far fewer than BFS.",
   "code": """func minKnightMoves(_ x: Int, _ y: Int) -> Int {
    var memo: [Int: Int] = [:]
    func dfs(_ x: Int, _ y: Int) -> Int {
        if x + y == 0 { return 0 }
        if x + y == 2 { return 2 }  // (1, 1), (2, 0), (0, 2)
        if let v = memo[x * 1024 + y] { return v }
        let v = 1 + min(dfs(abs(x - 1), abs(y - 2)),
                        dfs(abs(x - 2), abs(y - 1)))
        memo[x * 1024 + y] = v
        return v
    }
    return dfs(abs(x), abs(y))
}"""},
 ],
 "dry": {"intro": "(5, 5) · approach 2 (values bottom-up)",
  "headers": ["Call", "Children", "Value"],
  "rows": [["dfs(2, 1)","(1, 1) → 2, (0, 0) → 0","1"],["dfs(3, 1)","(2, 1) → 1, (1, 0) → 3","2"],["dfs(4, 3)","(3, 1) → 2, (2, 2) → 4","3"],["dfs(5, 5)","(4, 3) → 3, (3, 4) → 3","4 ✓"]],
  "hit": 3},
 "side": [["Quadrant BFS", "O(|x| · |y|)", "O(|x| · |y|)", "Safe default"],
          ["Memoised DFS", "O(|x| · |y|)", "O(|x| · |y|)", "Smallest search"]],
 "trigger": "Shortest moves on an <b>infinite symmetric board</b> → fold into one quadrant and bound the search (or recurse toward the origin).",
 "edges": "(0, 0) → 0 · (1, 1) → 2 · (1, 0) → 3 · negative coordinates.",
 "related": "#688 Knight Probability in Chessboard · #752 Open the Lock · #1091 Shortest Path in Binary Matrix",
 "recall": "use (|x|, |y|); BFS within −2 … target + 2; or dfs = 1 + min of the two backward moves.",
}

SNAKES = {
 "id": "snakes-and-ladders", "lc": 909, "title": "Snakes and Ladders", "diff": "Medium",
 "tags": ["BFS", "Board mapping"], "tech": "Flatten the zigzag board, then BFS over squares",
 "problem": ["An n × n board is numbered 1 … n² in a zigzag starting bottom-left. From square s you roll 1–6; if you land on a snake or ladder (board value ≠ −1) you must take it. Return the fewest rolls to reach n², or −1.",
             "Squares are nodes and each roll is an edge of cost 1, so BFS gives the fewest rolls. The fiddly part is the numbering: convert it once into jump[s] = where landing on s finally puts you."],
 "bullets": ["2 ≤ n ≤ 20; squares 1 and n² have no snake or ladder; you only follow one snake/ladder per roll."],
 "example": "6 × 6 board with a ladder 2 → 15,\na snake 17 → 13, a ladder 14 → 35\n→ 4",
 "example_note": "1 → 2 (to 15) → 17 (to 13) → 14 (to 35) → 36.",
 "approaches": [
  {"title": "Relax every roll until nothing improves", "time": "O(n⁴ · 6)", "space": "O(n²)",
   "intuition": "Bellman-Ford style: repeatedly sweep all squares and lower dist[target] through any roll that gives a shorter count. Snakes can send you backwards, so one sweep isn't enough.",
   "steps": ["dist[1] = 0, others ∞.", "Sweep squares; for each roll, dist[jump[s + d]] = min(…, dist[s] + 1).", "Repeat until a sweep changes nothing."],
   "note": "Correct, but each improvement may need another full sweep.",
   "code": """func snakesAndLadders(_ board: [[Int]]) -> Int {
    let last = board.count * board.count, jump = flatten(board)
    var dist = [Int](repeating: .max, count: last + 1)
    dist[1] = 0
    var changed = true
    while changed {  // relax every roll until stable
        changed = false
        for s in 1..<last where dist[s] != .max {
            for d in 1...6 where s + d <= last {
                let t = jump[s + d]
                if dist[s] + 1 < dist[t] {
                    dist[t] = dist[s] + 1; changed = true
                }
            }
        }
    }
    return dist[last] == .max ? -1 : dist[last]
}

func flatten(_ board: [[Int]]) -> [Int] {  // jump[s] = landing
    let n = board.count
    var jump = [Int](repeating: 0, count: n * n + 1)
    for s in 1...n * n {
        let row = (s - 1) / n  // counted from the bottom
        var col = (s - 1) % n
        if row % 2 == 1 { col = n - 1 - col }  // zigzag rows
        let v = board[n - 1 - row][col]
        jump[s] = v == -1 ? s : v
    }
    return jump
}"""},
  {"title": "BFS over squares", "time": "O(n² · 6)", "space": "O(n²)",
   "intuition": "every roll costs 1, so BFS from square 1 reaches each square first by the fewest rolls. A square's neighbours are jump[s + 1 … s + 6].",
   "steps": ["jump = flatten(board); dist[1] = 0.", "Pop s; s == n² → dist.", "For t in s + 1 … min(s + 6, n²): unvisited jump[t] → dist + 1."],
   "note": "Mark the destination after the jump, not the square you rolled onto.",
   "code": """func snakesAndLadders(_ board: [[Int]]) -> Int {
    let last = board.count * board.count, jump = flatten(board)
    var dist = [Int](repeating: -1, count: last + 1)
    dist[1] = 0
    var q = [1], head = 0
    while head < q.count {
        let s = q[head]; head += 1
        if s == last { return dist[s] }
        for t in s + 1...min(s + 6, last) {
            let dest = jump[t]  // forced snake or ladder
            if dist[dest] == -1 {
                dist[dest] = dist[s] + 1; q.append(dest)
            }
        }
    }
    return -1
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Rolls", "Squares reached", "Note"],
  "rows": [["0","1",""],["1","15 (via 2), 3 … 7","ladder at 2"],["2","13 (via 17), 8 … 21","snake at 17"],["3","35 (via 14), …","ladder at 14"],["4","36","goal → 4 ✓"]],
  "hit": 4},
 "side": [["Relax until stable", "O(n⁴ · 6)", "O(n²)", "Shows why BFS works"],
          ["BFS", "O(n² · 6)", "O(n²)", "Default answer"]],
 "trigger": "Board game with dice and forced jumps → <b>BFS over positions</b> after mapping the board to a 1-D array.",
 "edges": "Ladder straight to the end · snake right before the end · unreachable end → −1.",
 "related": "#1306 Jump Game III · #752 Open the Lock · #1871 Jump Game VII",
 "recall": "flatten zigzag into jump[]; BFS: neighbours jump[s + 1 … s + 6].",
}

WORD_LADDER = {
 "id": "word-ladder", "lc": 127, "title": "Word Ladder", "diff": "Hard",
 "tags": ["BFS", "Bidirectional BFS"], "tech": "Words are nodes; one-letter changes are edges",
 "problem": ["Return the number of words in the shortest transformation sequence from beginWord to endWord, changing one letter at a time, with every word after the first taken from wordList. Return 0 if none exists.",
             "An unweighted shortest path over words. Comparing every pair of words costs n² · L; generating the 25 · L single-letter edits of a word and looking them up in a set is much cheaper. Searching from both ends meets in the middle."],
 "bullets": ["1 ≤ L ≤ 10; up to 5000 words; lowercase; beginWord ≠ endWord."],
 "example": "hit → cog\nwordList = [hot, dot, dog,\n            lot, log, cog] → 5\nwithout \"cog\" → 0",
 "example_note": "hit → hot → dot → dog → cog.",
 "approaches": [
  {"title": "BFS comparing against every word", "time": "O(n² · L)", "space": "O(n)",
   "intuition": "from each word, every unused list word that differs in one position is a neighbour.",
   "steps": ["Queue beginWord; level = 1.", "Pop; equals endWord → level.", "Unused words at distance 1 → mark, queue."],
   "note": "Too slow for 5000 words of length 10.",
   "code": """func ladderLength(_ beginWord: String, _ endWord: String,
                  _ wordList: [String]) -> Int {
    let words = wordList.map { Array($0) }, goal = Array(endWord)
    var used = [Bool](repeating: false, count: words.count)
    var q = [Array(beginWord)], head = 0, level = 1
    while head < q.count {
        for _ in head..<q.count {
            let w = q[head]; head += 1
            if w == goal { return level }
            for (i, x) in words.enumerated() where !used[i] {
                if zip(w, x).filter({ $0 != $1 }).count == 1 {
                    used[i] = true; q.append(x)
                }
            }
        }
        level += 1
    }
    return 0
}"""},
  {"title": "BFS generating one-letter edits", "time": "O(n · L² · 26)", "space": "O(n · L)",
   "intuition": "for each word, try all 26 letters at each position; any result still in the unvisited set is a neighbour. Removing it marks it visited.",
   "steps": ["left = Set(wordList); endWord missing → 0.", "Level BFS; edits(w) found in left → remove, queue.", "Popping endWord → level."],
   "note": "Building each edit costs O(L), hence L².",
   "code": """func ladderLength(_ beginWord: String, _ endWord: String,
                  _ wordList: [String]) -> Int {
    var left = Set(wordList)  // not yet visited
    guard left.contains(endWord) else { return 0 }
    var q = [beginWord], head = 0, level = 1
    while head < q.count {
        for _ in head..<q.count {
            let w = q[head]; head += 1
            if w == endWord { return level }
            for s in edits(w) where left.remove(s) != nil {
                q.append(s)
            }
        }
        level += 1
    }
    return 0
}

func edits(_ w: String) -> [String] {  // every one-letter change
    var chars = Array(w.utf8), out: [String] = []
    for i in chars.indices {
        let original = chars[i]
        for x in UInt8(ascii: "a")...UInt8(ascii: "z")
        where x != original {
            chars[i] = x
            out.append(String(decoding: chars, as: UTF8.self))
        }
        chars[i] = original
    }
    return out
}"""},
  {"title": "Bidirectional BFS", "time": "O(n · L² · 26)", "space": "O(n · L)",
   "intuition": "grow a frontier from each end, always expanding the smaller. An edit that lands in the opposite frontier connects the two halves.",
   "steps": ["front = {begin}, back = {end}; remove both from left.", "Expand the smaller; edit in back → level + 1.", "Else edits in left → next frontier."],
   "note": "Each frontier only grows to about half the depth.",
   "code": """func ladderLength(_ beginWord: String, _ endWord: String,
                  _ wordList: [String]) -> Int {
    var left = Set(wordList)
    guard left.remove(endWord) != nil else { return 0 }
    left.remove(beginWord)
    var front: Set = [beginWord], back: Set = [endWord], level = 1
    while !front.isEmpty && !back.isEmpty {
        if front.count > back.count { (front, back) = (back, front) }
        var next = Set<String>()
        for w in front {
            for s in edits(w) {
                if back.contains(s) { return level + 1 }  // met
                if left.remove(s) != nil { next.insert(s) }
            }
        }
        front = next; level += 1
    }
    return 0
}"""},
 ],
 "dry": {"intro": "the example · approach 3",
  "headers": ["level", "Expand", "Other side", "Result"],
  "rows": [["1","{hit}","{cog}","next {hot}"],["2","{hot}","{cog}","next {dot, lot}"],["3","{cog} (smaller)","{dot, lot}","next {dog, log}"],["4","{dog, log}","{dot, lot}","dog → dot met → 5 ✓"]],
  "hit": 3},
 "side": [["Compare all pairs", "O(n² · L)", "O(n)", "Small lists"],
          ["Generate edits", "O(n · 26L²)", "O(nL)", "Default answer"],
          ["Bidirectional", "O(n · 26L²)", "O(nL)", "Fastest in practice"]],
 "trigger": "Shortest chain of one-edit changes through a dictionary → <b>BFS on generated edits</b>, bidirectional for speed.",
 "edges": "endWord not in the list → 0 · beginWord in the list · no path.",
 "related": "#126 Word Ladder II · #433 Minimum Genetic Mutation · #752 Open the Lock",
 "recall": "set of unvisited words; BFS levels over 26·L edits; bidirectional: expand the smaller.",
}

BUS_ROUTES = {
 "id": "bus-routes", "lc": 815, "title": "Bus Routes", "diff": "Hard",
 "tags": ["BFS", "Bipartite modelling"], "tech": "Count buses, not stops: expand whole routes",
 "problem": ["routes[i] lists the stops bus i loops through. Starting at stop source, return the fewest buses you must take to reach target, or −1.",
             "The cost is per bus, not per stop. BFS where one level = one more bus: from the current stops, board every not-yet-ridden route through them and reach all its stops. Each route is expanded only once."],
 "bullets": ["1 ≤ routes ≤ 500; total stops listed ≤ 10⁵; stop ids &lt; 10⁶."],
 "example": "routes = [[1, 2, 7], [3, 6, 7]]\nsource = 1, target = 6 → 2\n[[7,12],[4,5,15],[6],[15,19],[9,12,13]]\n15 → 12 → -1",
 "example_note": "First: bus 0 to stop 7, then bus 1 to stop 6.",
 "approaches": [
  {"title": "BFS over routes linked by shared stops", "time": "O(R² · S)", "space": "O(R · S)",
   "intuition": "routes are nodes; two routes are linked if they share a stop. Start from every route through source; the answer is the BFS depth of the first route containing target.",
   "steps": ["Sets of stops per route.", "Queue routes containing source at distance 1.", "Pop i; contains target → dist; link to unseen j that intersects i."],
   "note": "Checking every pair of routes is the cost.",
   "code": """func numBusesToDestination(_ routes: [[Int]], _ source: Int,
                           _ target: Int) -> Int {
    if source == target { return 0 }
    let stops = routes.map { Set($0) }
    var dist = [Int](repeating: 0, count: routes.count)
    var q: [Int] = [], head = 0
    for i in routes.indices where stops[i].contains(source) {
        q.append(i); dist[i] = 1
    }
    while head < q.count {
        let i = q[head]; head += 1
        if stops[i].contains(target) { return dist[i] }
        for j in routes.indices
        where dist[j] == 0 && !stops[i].isDisjoint(with: stops[j]) {
            dist[j] = dist[i] + 1; q.append(j)  // transfer
        }
    }
    return -1
}"""},
  {"title": "BFS over stops, each route ridden once", "time": "O(Σ route lengths)", "space": "O(Σ route lengths)",
   "intuition": "map stop → routes through it. Each BFS level boards every unridden route from the current stops and adds all their stops. Marking routes ridden means no route is scanned twice.",
   "steps": ["routesAt[stop] from the input.", "Level: buses += 1; for each stop, each unridden route: mark, scan its stops.", "A scanned stop == target → buses."],
   "note": "Linear in the input size.",
   "code": """func numBusesToDestination(_ routes: [[Int]], _ source: Int,
                           _ target: Int) -> Int {
    if source == target { return 0 }
    var routesAt: [Int: [Int]] = [:]  // stop → routes through it
    for (i, route) in routes.enumerated() {
        for s in route { routesAt[s, default: []].append(i) }
    }
    var rode = [Bool](repeating: false, count: routes.count)
    var seen: Set = [source], q = [source], head = 0, buses = 0
    while head < q.count {
        buses += 1  // board one more bus
        for _ in head..<q.count {
            let stop = q[head]; head += 1
            for i in routesAt[stop, default: []] where !rode[i] {
                rode[i] = true
                for s in routes[i] {
                    if s == target { return buses }
                    if seen.insert(s).inserted { q.append(s) }
                }
            }
        }
    }
    return -1
}"""},
 ],
 "dry": {"intro": "routes [[1, 2, 7], [3, 6, 7]], 1 → 6 · approach 2",
  "headers": ["buses", "From stops", "Routes boarded", "New stops"],
  "rows": [["1","1","0","2, 7"],["2","2, 7","1 (via 7)","3, then 6 = target → 2 ✓"]],
  "hit": 1},
 "side": [["Route graph", "O(R² · S)", "O(R · S)", "Few routes"],
          ["Stops + ridden routes", "O(Σ lengths)", "O(Σ lengths)", "Default answer"]],
 "trigger": "Cost counts <b>groups</b> (buses, lines, colours) rather than single steps → BFS where one level expands a whole group, each group once.",
 "edges": "source == target → 0 · source on no route → −1 · target on the first bus.",
 "related": "#127 Word Ladder · #1345 Jump Game IV · #2092 Find All People With Secret",
 "recall": "stop → routes; level = bus; expand each unridden route's stops once.",
}

OBSTACLES = {
 "id": "shortest-path-obstacles-elimination", "lc": 1293, "title": "Shortest Path in a Grid with Obstacles Elimination", "diff": "Hard",
 "tags": ["BFS on (cell, budget)", "Pruning"], "tech": "State = position plus removals left",
 "problem": ["In an m × n grid of 0 (empty) and 1 (obstacle), you may remove at most k obstacles. Return the fewest steps from the top-left to the bottom-right, or −1.",
             "Position alone isn't enough state: reaching a cell with more removals left is better. BFS over (r, c, removals left) is correct. Prune by remembering, per cell, the most removals anyone arrived with; a later arrival with no more is pointless."],
 "bullets": ["1 ≤ m, n ≤ 40; 1 ≤ k ≤ m · n; start and end are 0."],
 "example": "[[0, 0, 0],\n [1, 1, 0],\n [0, 0, 0],\n [0, 1, 1],\n [0, 0, 0]], k = 1 → 6\n[[0,1,1],[1,1,1],[1,0,0]], k = 1 → -1",
 "example_note": "First: go round the right side and remove the obstacle at (3, 2).",
 "approaches": [
  {"title": "BFS over (r, c, removals left)", "time": "O(m · n · k)", "space": "O(m · n · k)",
   "intuition": "each state is a cell plus how many removals remain. Stepping onto an obstacle uses one. Visit each state once.",
   "steps": ["Queue (0, 0, k).", "Neighbour: left − grid value; ≥ 0 and state unseen → queue.", "Reached the corner → steps."],
   "note": "Up to m · n · (k + 1) states.",
   "code": """func shortestPath(_ grid: [[Int]], _ k: Int) -> Int {
    let m = grid.count, n = grid[0].count
    func key(_ r: Int, _ c: Int, _ left: Int) -> Int {
        (r * n + c) * (k + 1) + left
    }
    var seen: Set = [key(0, 0, k)]
    var q = [(0, 0, k)], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {
            let (r, c, left) = q[head]; head += 1
            if r == m - 1 && c == n - 1 { return steps }
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                guard nr >= 0, nr < m, nc >= 0, nc < n else { continue }
                let nl = left - grid[nr][nc]  // an obstacle costs 1
                if nl >= 0, seen.insert(key(nr, nc, nl)).inserted {
                    q.append((nr, nc, nl))
                }
            }
        }
        steps += 1
    }
    return -1
}"""},
  {"title": "Keep only the best budget per cell + shortcut", "time": "O(m · n · k) worst", "space": "O(m · n)",
   "intuition": "BFS reaches cells in step order, so a later arrival is only useful if it brings more removals left. best[r][c] stores the most seen. If k ≥ m + n − 3, a straight L-shaped path can blast through anything.",
   "steps": ["k ≥ m + n − 3 → m + n − 2.", "best[0][0] = k.", "Neighbour nl &gt; best → update, queue."],
   "note": "The shortcut also handles huge k instantly.",
   "code": """func shortestPath(_ grid: [[Int]], _ k: Int) -> Int {
    let m = grid.count, n = grid[0].count
    if k >= m + n - 3 { return m + n - 2 }  // straight path works
    var best = [[Int]](repeating: [Int](repeating: -1, count: n),
                       count: m)  // most removals left on arrival
    best[0][0] = k
    var q = [(0, 0, k)], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {
            let (r, c, left) = q[head]; head += 1
            if r == m - 1 && c == n - 1 { return steps }
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                guard nr >= 0, nr < m, nc >= 0, nc < n else { continue }
                let nl = left - grid[nr][nc]
                if nl > best[nr][nc] {  // better than any earlier visit
                    best[nr][nc] = nl; q.append((nr, nc, nl))
                }
            }
        }
        steps += 1
    }
    return -1
}"""},
 ],
 "dry": {"intro": "the first example, k = 1 · approach 2",
  "headers": ["steps", "Reaches", "Removals left"],
  "rows": [["1, 2","(0, 1), (0, 2)","1"],["3, 4","(1, 2), (2, 2)","1"],["5","(3, 2) obstacle","0"],["6","(4, 2) corner","0 → 6 ✓"]],
  "hit": 3, "note": "Going down the left side needs two removals ((1, 0) is blocked too), so it can't win."},
 "side": [["BFS on states", "O(mnk)", "O(mnk)", "Clear and safe"],
          ["Best budget + shortcut", "O(mnk) worst", "O(mn)", "Default answer"]],
 "trigger": "Shortest path with a <b>resource</b> (removals, fuel, keys) → BFS on (position, resource); prune dominated states.",
 "edges": "1 × 1 grid → 0 · k large enough for a straight path · start next to the end.",
 "related": "#1091 Shortest Path in Binary Matrix · #864 Shortest Path to Get All Keys · #2290 Minimum Obstacle Removal to Reach Corner",
 "recall": "state (r, c, left); step onto 1 → left − 1; keep the max left per cell.",
}

BIPARTITE = {
 "id": "is-graph-bipartite", "lc": 785, "title": "Is Graph Bipartite?", "diff": "Medium",
 "tags": ["BFS colouring", "DFS", "Union-find"], "tech": "Two-colour every component; a clash means an odd cycle",
 "problem": ["graph is an undirected graph as adjacency lists. Return true if its nodes can be split into two sets so every edge connects the two sets.",
             "Colour a node 0 and its neighbours 1, their neighbours 0, and so on. The graph is bipartite exactly when this never puts the same colour on both ends of an edge (no odd cycle). The graph may be disconnected, so start a colouring from every uncoloured node."],
 "bullets": ["1 ≤ n ≤ 100; no self-loops or parallel edges."],
 "example": "[[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]\n→ false\n[[1, 3], [0, 2], [1, 3], [0, 2]]\n→ true",
 "example_note": "First: 0, 1, 2 form a triangle (an odd cycle).",
 "approaches": [
  {"title": "BFS colouring", "time": "O(V + E)", "space": "O(V)",
   "intuition": "BFS each uncoloured component; give every new neighbour the opposite colour and fail if a coloured neighbour has the same one.",
   "steps": ["color = −1 everywhere.", "Uncoloured s → 0; BFS.", "Neighbour −1 → 1 − colour; same colour → false."],
   "note": "Outer loop covers disconnected graphs.",
   "code": """func isBipartite(_ graph: [[Int]]) -> Bool {
    var color = [Int](repeating: -1, count: graph.count)
    for s in graph.indices where color[s] == -1 {  // each component
        color[s] = 0
        var q = [s], head = 0
        while head < q.count {
            let u = q[head]; head += 1
            for v in graph[u] {
                if color[v] == -1 { color[v] = 1 - color[u]; q.append(v) }
                else if color[v] == color[u] { return false }  // odd cycle
            }
        }
    }
    return true
}"""},
  {"title": "DFS colouring", "time": "O(V + E)", "space": "O(V)",
   "intuition": "paint(u, c) colours u and tries to paint each uncoloured neighbour 1 − c, failing on any clash.",
   "steps": ["paint(u, c): color[u] = c.", "Neighbour with c → false; uncoloured → paint(v, 1 − c).", "Every uncoloured node starts a paint."],
   "note": "Recursion depth ≤ V = 100.",
   "code": """func isBipartite(_ graph: [[Int]]) -> Bool {
    var color = [Int](repeating: -1, count: graph.count)
    func paint(_ u: Int, _ c: Int) -> Bool {
        color[u] = c
        for v in graph[u] {
            if color[v] == c { return false }
            if color[v] == -1 && !paint(v, 1 - c) { return false }
        }
        return true
    }
    return graph.indices.allSatisfy { color[$0] != -1 || paint($0, 0) }
}"""},
  {"title": "Union-find: a node's neighbours share a side", "time": "O((V + E) α(V))", "space": "O(V)",
   "intuition": "all neighbours of u must be on the same side, and u on the other. Union every neighbour with the first one; if u ever ends up in the same set as a neighbour, it's not bipartite.",
   "steps": ["find with path halving.", "For each edge (u, v): find(u) == find(v) → false.", "Union v with graph[u][0]."],
   "note": "Union-find is covered fully in Graphs II.",
   "code": """func isBipartite(_ graph: [[Int]]) -> Bool {
    var parent = Array(graph.indices)
    func find(_ x: Int) -> Int {
        var x = x
        while parent[x] != x { parent[x] = parent[parent[x]]; x = parent[x] }
        return x
    }
    for u in graph.indices {
        for v in graph[u] {
            if find(u) == find(v) { return false }  // same side
            parent[find(v)] = find(graph[u][0])  // neighbours together
        }
    }
    return true
}"""},
 ],
 "dry": {"intro": "[[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]] · approach 1",
  "headers": ["Pop", "Neighbours", "Colours after", "Result"],
  "rows": [["0 (0)","1, 2, 3","1 → 1, 2 → 1, 3 → 1",""],["1 (1)","0 ok, 2 (1)","","clash → false ✓"]],
  "hit": 1},
 "side": [["BFS colouring", "O(V + E)", "O(V)", "Default answer"],
          ["DFS colouring", "O(V + E)", "O(V)", "Short code"],
          ["Union-find", "O((V + E) α)", "O(V)", "Edges arrive online"]],
 "trigger": "\"Split into two groups with no edge inside a group\" → <b>two-colouring</b> by BFS/DFS; clash = odd cycle.",
 "edges": "Disconnected graph · isolated nodes · a single edge → true.",
 "related": "#886 Possible Bipartition · #1042 Flower Planting With No Adjacent · #207 Course Schedule",
 "recall": "colour BFS from each uncoloured node; neighbour same colour → false.",
}

BFS_SP = [ROTTING, ZERO_ONE, WALLS_GATES, BINARY_MATRIX, OPEN_LOCK, MUTATION, KNIGHT, SNAKES, WORD_LADDER, BUS_ROUTES, OBSTACLES]
CYCLE = [BIPARTITE]
