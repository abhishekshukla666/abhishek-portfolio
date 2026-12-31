# Topic 23 · Graphs I, part A: Grid DFS and Graph DFS (12 problems).
# Tested in /home/claude/tests/g1_ports.py. `dirs` = [(1, 0), (-1, 0), (0, 1), (0, -1)] (see the topic lead).

FLOOD_FILL = {
 "id": "flood-fill", "lc": 733, "title": "Flood Fill", "diff": "Easy",
 "tags": ["Grid DFS", "BFS"], "tech": "Recolour the connected same-colour region",
 "problem": ["Starting from image[sr][sc], recolour that pixel and every pixel connected to it (up, down, left, right) that has the same original colour. Return the image.",
             "This is the paint-bucket tool. Spread from the start to neighbours with the old colour; painting a pixel also marks it as visited, so no separate visited set is needed. The one trap: if the new colour equals the old one, painting marks nothing and the search never stops."],
 "bullets": ["1 ≤ m, n ≤ 50; colours are 0 … 2¹⁶ − 1."],
 "example": "image = [[1, 1, 1],\n         [1, 1, 0],\n         [1, 0, 1]]\nsr = 1, sc = 1, color = 2\n→ [[2, 2, 2],\n   [2, 2, 0],\n   [2, 0, 1]]",
 "example_note": "The bottom-right 1 isn't connected to the centre.",
 "approaches": [
  {"title": "Recursive DFS", "time": "O(m · n)", "space": "O(m · n) stack",
   "intuition": "paint the pixel if it's in bounds and still the old colour, then recurse in four directions.",
   "steps": ["old == color → return unchanged.", "fill(r, c): out of bounds or not old → stop.", "Paint; recurse on the four neighbours."],
   "note": "Recursion depth can reach m · n on a snake-shaped region.",
   "code": """func floodFill(_ image: [[Int]], _ sr: Int, _ sc: Int,
               _ color: Int) -> [[Int]] {
    var img = image
    let old = img[sr][sc], m = img.count, n = img[0].count
    guard old != color else { return img }  // would loop forever
    func fill(_ r: Int, _ c: Int) {
        guard r >= 0, r < m, c >= 0, c < n,
              img[r][c] == old else { return }
        img[r][c] = color  // painting marks it visited
        fill(r + 1, c); fill(r - 1, c)
        fill(r, c + 1); fill(r, c - 1)
    }
    fill(sr, sc)
    return img
}"""},
  {"title": "BFS with a queue", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "the same spread, level by level. Paint a pixel when it's queued so it can't be queued twice.",
   "steps": ["Paint the start; queue it.", "Pop; for each neighbour with the old colour: paint, queue."],
   "note": "No recursion, so no stack-depth risk.",
   "code": """func floodFill(_ image: [[Int]], _ sr: Int, _ sc: Int,
               _ color: Int) -> [[Int]] {
    var img = image
    let old = img[sr][sc], m = img.count, n = img[0].count
    guard old != color else { return img }
    img[sr][sc] = color
    var q = [(sr, sc)], head = 0
    while head < q.count {
        let (r, c) = q[head]; head += 1
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, img[nr][nc] == old {
                img[nr][nc] = color; q.append((nr, nc))
            }
        }
    }
    return img
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Pop", "Painted neighbours", "Queue after"],
  "rows": [["(1, 1)","(2, 1)? 0 no · (0, 1) (1, 0)","(0, 1) (1, 0)"],["(0, 1)","(0, 0) (0, 2)","(1, 0) (0, 0) (0, 2)"],["(1, 0)","(2, 0)","(0, 0) (0, 2) (2, 0)"],["rest","none","done ✓"]],
  "hit": 3},
 "side": [["Recursive DFS", "O(mn)", "O(mn) stack", "Shortest code"],
          ["BFS", "O(mn)", "O(mn)", "No recursion"]],
 "trigger": "\"Change everything connected to this cell\" → <b>flood fill</b> (DFS/BFS), marking by overwriting.",
 "edges": "New colour equals old colour · 1 × 1 image · whole image one colour.",
 "related": "#200 Number of Islands · #130 Surrounded Regions · #463 Island Perimeter",
 "recall": "old == color → return; paint then spread to 4 neighbours with the old colour.",
}

ISLANDS = {
 "id": "number-of-islands", "lc": 200, "title": "Number of Islands", "diff": "Medium",
 "tags": ["Grid DFS", "BFS", "Connected components"], "tech": "Count flood fills",
 "problem": ["grid has \"1\" (land) and \"0\" (water). Count the islands: groups of land connected horizontally or vertically.",
             "Scan every cell. Each time you find land that hasn't been visited, that's a new island; sink the whole island (turn it to water) so its other cells aren't counted again."],
 "bullets": ["1 ≤ m, n ≤ 300; cells are the Characters \"0\" and \"1\"."],
 "example": "[\"11000\",\n \"11000\",\n \"00100\",\n \"00011\"] → 3",
 "example_note": "Diagonal neighbours don't connect.",
 "approaches": [
  {"title": "DFS: sink each island", "time": "O(m · n)", "space": "O(m · n) stack",
   "intuition": "on finding a \"1\", count it and recursively turn it and all connected land into \"0\".",
   "steps": ["For each cell == \"1\": count += 1; sink(r, c).", "sink: in bounds and \"1\" → set \"0\", recurse 4 ways."],
   "note": "Modifies a copy of the grid instead of keeping a visited set.",
   "code": """func numIslands(_ grid: [[Character]]) -> Int {
    var g = grid, count = 0
    let m = g.count, n = g[0].count
    func sink(_ r: Int, _ c: Int) {
        guard r >= 0, r < m, c >= 0, c < n,
              g[r][c] == "1" else { return }
        g[r][c] = "0"
        sink(r + 1, c); sink(r - 1, c)
        sink(r, c + 1); sink(r, c - 1)
    }
    for r in 0..<m {
        for c in 0..<n where g[r][c] == "1" {
            count += 1  // a new island; sink all of it
            sink(r, c)
        }
    }
    return count
}"""},
  {"title": "BFS per island", "time": "O(m · n)", "space": "O(min(m, n)) queue",
   "intuition": "same counting, but each island is drained with a queue. Mark land as water when it's queued.",
   "steps": ["Find unvisited \"1\": count += 1; mark; queue it.", "Pop; queue every \"1\" neighbour, marking it."],
   "note": "The BFS frontier is at most about the grid's smaller side wide.",
   "code": """func numIslands(_ grid: [[Character]]) -> Int {
    var g = grid, count = 0
    let m = g.count, n = g[0].count
    for sr in 0..<m {
        for sc in 0..<n where g[sr][sc] == "1" {
            count += 1
            g[sr][sc] = "0"
            var q = [(sr, sc)], head = 0
            while head < q.count {
                let (r, c) = q[head]; head += 1
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n,
                       g[nr][nc] == "1" {
                        g[nr][nc] = "0"; q.append((nr, nc))
                    }
                }
            }
        }
    }
    return count
}""",
   "why": "<b>Third option:</b> union-find also counts components (start with one set per land cell, union neighbours, count roots). It's covered in Graphs II and shines when land is added over time (#305)."},
 ],
 "dry": {"intro": "the example · approach 1",
  "headers": ["Scan hits", "count", "Sunk"],
  "rows": [["(0, 0)","1","(0,0) (0,1) (1,0) (1,1)"],["(2, 2)","2","(2,2)"],["(3, 3)","3","(3,3) (3,4) ✓"]],
  "hit": 2},
 "side": [["DFS sink", "O(mn)", "O(mn) stack", "Default answer"],
          ["BFS", "O(mn)", "O(min(m, n))", "Large grids"]],
 "trigger": "Count connected groups in a grid → scan, and <b>flood-fill each new group</b> once.",
 "edges": "All water → 0 · all land → 1 · single row or column.",
 "related": "#694 Number of Distinct Islands · #695 Max Area of Island · #305 Number of Islands II",
 "recall": "for each \"1\": count += 1, sink it (DFS/BFS turning land to water).",
}

ENCLAVES = {
 "id": "number-of-enclaves", "lc": 1020, "title": "Number of Enclaves", "diff": "Medium",
 "tags": ["Grid DFS", "Border flood"], "tech": "Remove land reachable from the edge; count the rest",
 "problem": ["grid has 0 (sea) and 1 (land). Count the land cells from which you can't walk off the grid's edge, moving only across land.",
             "A land cell escapes exactly when its island touches the border. Either check each island for a border cell, or, simpler, flood away every island that touches the border and count whatever land is left."],
 "bullets": ["1 ≤ m, n ≤ 500."],
 "example": "[[0, 0, 0, 0],\n [1, 0, 1, 0],\n [0, 1, 1, 0],\n [0, 0, 0, 0]] → 3",
 "example_note": "The 1 at (1, 0) is on the edge; the other three are enclosed.",
 "approaches": [
  {"title": "BFS each island; keep it if it never touches the edge", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "drain each island with a queue and note whether any of its cells lies on the border. Enclosed islands add their size.",
   "steps": ["New land → BFS, marking cells as sea.", "edge = any cell in row 0 / m − 1 or column 0 / n − 1.", "!edge → total += island size (the queue length)."],
   "note": "The queue itself holds the island's cells, so its length is the size.",
   "code": """func numEnclaves(_ grid: [[Int]]) -> Int {
    var g = grid, total = 0
    let m = g.count, n = g[0].count
    for sr in 0..<m {
        for sc in 0..<n where g[sr][sc] == 1 {
            g[sr][sc] = 0
            var q = [(sr, sc)], head = 0, edge = false
            while head < q.count {
                let (r, c) = q[head]; head += 1
                if r == 0 || c == 0 || r == m - 1 || c == n - 1 {
                    edge = true
                }
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n,
                       g[nr][nc] == 1 {
                        g[nr][nc] = 0; q.append((nr, nc))
                    }
                }
            }
            if !edge { total += q.count }  // fully enclosed
        }
    }
    return total
}"""},
  {"title": "Flood from the border, then count", "time": "O(m · n)", "space": "O(m · n) stack",
   "intuition": "sink every island reachable from a border cell. Whatever land survives is enclosed.",
   "steps": ["sink(r, c) for every cell on the four edges.", "Sum the remaining 1s."],
   "note": "The same \"start from the border\" trick solves Surrounded Regions.",
   "code": """func numEnclaves(_ grid: [[Int]]) -> Int {
    var g = grid
    let m = g.count, n = g[0].count
    func sink(_ r: Int, _ c: Int) {
        guard r >= 0, r < m, c >= 0, c < n,
              g[r][c] == 1 else { return }
        g[r][c] = 0
        sink(r + 1, c); sink(r - 1, c)
        sink(r, c + 1); sink(r, c - 1)
    }
    for r in 0..<m { sink(r, 0); sink(r, n - 1) }  // left, right
    for c in 0..<n { sink(0, c); sink(m - 1, c) }  // top, bottom
    return g.reduce(0) { $0 + $1.reduce(0, +) }  // land left
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Step", "Grid after", "Land left"],
  "rows": [["start","0000 / 1010 / 0110 / 0000","4"],["sink from the edges","0000 / 0010 / 0110 / 0000","3 ✓"]],
  "hit": 1, "mono": [1], "note": "Only (1, 0) touches the edge; the island of three never does."},
 "side": [["BFS + edge flag", "O(mn)", "O(mn)", "One pass"],
          ["Border flood", "O(mn)", "O(mn) stack", "Default answer"]],
 "trigger": "\"Can't reach the boundary\" → flood from the <b>boundary inward</b>, then look at what's untouched.",
 "edges": "1-row or 1-column grid → 0 · no land · land everywhere.",
 "related": "#130 Surrounded Regions · #1254 Number of Closed Islands · #417 Pacific Atlantic Water Flow",
 "recall": "sink everything reachable from the edges; count remaining 1s.",
}

SURROUNDED = {
 "id": "surrounded-regions", "lc": 130, "title": "Surrounded Regions", "diff": "Medium",
 "tags": ["Grid DFS", "Border flood"], "tech": "Protect O's connected to the border; capture the rest",
 "problem": ["board has \"X\" and \"O\". Capture every region of O's that is completely surrounded by X's by flipping it to X, in place. A region touching the border is not surrounded.",
             "Same idea as Number of Enclaves: the O's that survive are exactly those connected to an edge. Mark those first, then flip every unmarked O."],
 "bullets": ["1 ≤ m, n ≤ 200; modify board in place."],
 "example": "X X X X        X X X X\nX O O X   →   X X X X\nX X O X        X X X X\nX O X X        X O X X",
 "example_note": "The bottom O touches the edge, so it stays.",
 "approaches": [
  {"title": "BFS each region, flip if it never touches the edge", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "collect each region of O's with a queue, noting whether any cell lies on the border. If not, flip all of them.",
   "steps": ["Unseen O → BFS its region, mark seen.", "Track edge = touches the border.", "!edge → every queued cell becomes X."],
   "note": "Needs a seen grid because survivors keep their O.",
   "code": """func solve(_ board: inout [[Character]]) {
    let m = board.count, n = board[0].count
    var seen = [[Bool]](repeating: [Bool](repeating: false,
                                          count: n), count: m)
    for sr in 0..<m {
        for sc in 0..<n where board[sr][sc] == "O" && !seen[sr][sc] {
            seen[sr][sc] = true
            var q = [(sr, sc)], head = 0, edge = false
            while head < q.count {
                let (r, c) = q[head]; head += 1
                if r == 0 || c == 0 || r == m - 1 || c == n - 1 {
                    edge = true
                }
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n,
                       board[nr][nc] == "O", !seen[nr][nc] {
                        seen[nr][nc] = true; q.append((nr, nc))
                    }
                }
            }
            if !edge { for (r, c) in q { board[r][c] = "X" } }
        }
    }
}"""},
  {"title": "Mark from the border, then flip", "time": "O(m · n)", "space": "O(m · n) stack",
   "intuition": "turn every O reachable from an edge into a temporary \"#\". Afterwards, remaining O's are captured (→ X) and # goes back to O.",
   "steps": ["mark(r, c) on every border cell: O → #, recurse.", "Final pass: # → O, everything else → X."],
   "note": "The temporary marker replaces a seen grid.",
   "code": """func solve(_ board: inout [[Character]]) {
    let m = board.count, n = board[0].count
    func mark(_ r: Int, _ c: Int) {  // safe: connected to the edge
        guard r >= 0, r < m, c >= 0, c < n,
              board[r][c] == "O" else { return }
        board[r][c] = "#"
        mark(r + 1, c); mark(r - 1, c)
        mark(r, c + 1); mark(r, c - 1)
    }
    for r in 0..<m { mark(r, 0); mark(r, n - 1) }
    for c in 0..<n { mark(0, c); mark(m - 1, c) }
    for r in 0..<m {
        for c in 0..<n {
            board[r][c] = board[r][c] == "#" ? "O" : "X"
        }
    }
}""",
   "why": "<b>Swift note:</b> a nested func may read and write an <code>inout</code> parameter as long as it doesn't escape, which is why <code>mark</code> can change <code>board</code> directly."},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Step", "Board (rows)", "Note"],
  "rows": [["border marks","XXXX / XOOX / XXOX / X#XX","only (3, 1) is reachable"],["final pass","XXXX / XXXX / XXXX / XOXX","# → O, O → X ✓"]],
  "hit": 1, "mono": [1]},
 "side": [["BFS + edge flag", "O(mn)", "O(mn)", "No marker value"],
          ["Mark from border", "O(mn)", "O(mn) stack", "Default answer"]],
 "trigger": "\"Surrounded / enclosed\" regions → find the <b>escapees from the border</b> first; everything else is captured.",
 "edges": "Board of one row · all O · O's only on the border.",
 "related": "#1020 Number of Enclaves · #1254 Number of Closed Islands · #200 Number of Islands",
 "recall": "border O's → #; then # → O, other O → X.",
}

PACIFIC = {
 "id": "pacific-atlantic-water-flow", "lc": 417, "title": "Pacific Atlantic Water Flow", "diff": "Medium",
 "tags": ["Grid DFS", "Reverse flood"], "tech": "Flood uphill from each ocean; intersect",
 "problem": ["heights is an island map. The Pacific touches the top and left edges, the Atlantic the bottom and right. Water flows to a neighbour of equal or lower height. Return every cell from which water can reach both oceans.",
             "Checking each cell separately repeats the same searches. Reverse the flow: start at each ocean's shore and climb to neighbours of equal or greater height. Those are the cells that drain into that ocean. The answer is where both floods meet."],
 "bullets": ["1 ≤ m, n ≤ 200; 0 ≤ heights ≤ 10⁵."],
 "example": "[[1, 2, 3],\n [8, 9, 4],\n [7, 6, 5]]\n→ every cell except (0, 0), (0, 1)",
 "example_note": "(0, 0) and (0, 1) are low cells that can't reach the Atlantic side.",
 "approaches": [
  {"title": "Search downhill from every cell", "time": "O((m · n)²)", "space": "O(m · n)",
   "intuition": "from each cell, DFS to neighbours of height ≤ current and record whether you ever reach a Pacific or an Atlantic edge.",
   "steps": ["Stack from (sr, sc); seen set.", "Row 0 or column 0 → Pacific; last row or column → Atlantic.", "Both → add the cell."],
   "note": "Each search can visit the whole grid.",
   "code": """func pacificAtlantic(_ heights: [[Int]]) -> [[Int]] {
    let m = heights.count, n = heights[0].count
    var out: [[Int]] = []
    for sr in 0..<m {
        for sc in 0..<n {
            var seen: Set = [sr * n + sc], stack = [(sr, sc)]
            var pac = false, atl = false
            while let p = stack.popLast() {
                let (r, c) = p
                if r == 0 || c == 0 { pac = true }
                if r == m - 1 || c == n - 1 { atl = true }
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    guard nr >= 0, nr < m, nc >= 0, nc < n,
                          heights[nr][nc] <= heights[r][c],
                          seen.insert(nr * n + nc).inserted
                    else { continue }
                    stack.append((nr, nc))
                }
            }
            if pac && atl { out.append([sr, sc]) }
        }
    }
    return out
}"""},
  {"title": "Reverse flood from both oceans", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "from all Pacific shore cells, move to neighbours that are at least as high (water could flow back down). Do the same from the Atlantic shore. Cells marked by both floods are the answer.",
   "steps": ["flood(starts) → reachable grid, climbing to ≥ heights.", "Pacific starts: row 0 and column 0; Atlantic: last row and column.", "Return cells true in both."],
   "note": "Each flood visits every cell at most once.",
   "code": """func pacificAtlantic(_ heights: [[Int]]) -> [[Int]] {
    let m = heights.count, n = heights[0].count
    func flood(_ starts: [(Int, Int)]) -> [[Bool]] {
        var seen = [[Bool]](repeating: [Bool](repeating: false,
                                              count: n), count: m)
        for (r, c) in starts { seen[r][c] = true }
        var stack = starts
        while let p = stack.popLast() {
            for (dr, dc) in dirs {
                let r = p.0 + dr, c = p.1 + dc
                guard r >= 0, r < m, c >= 0, c < n, !seen[r][c],
                      heights[r][c] >= heights[p.0][p.1]  // uphill
                else { continue }
                seen[r][c] = true; stack.append((r, c))
            }
        }
        return seen
    }
    let pac = flood((0..<m).map { ($0, 0) } + (0..<n).map { (0, $0) })
    let atl = flood((0..<m).map { ($0, n - 1) }
                    + (0..<n).map { (m - 1, $0) })
    var out: [[Int]] = []
    for r in 0..<m {
        for c in 0..<n where pac[r][c] && atl[r][c] {
            out.append([r, c])
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "the example · approach 2 (P = Pacific, A = Atlantic)",
  "headers": ["Row", "Pacific reach", "Atlantic reach", "Both"],
  "rows": [["0","P P P","· · A","(0, 2)"],["1","P P P","A A A","all three"],["2","P P P","A A A","all three ✓"]],
  "hit": 2, "mono": [1, 2]},
 "side": [["Search from each cell", "O((mn)²)", "O(mn)", "Brute force"],
          ["Reverse flood", "O(mn)", "O(mn)", "Default answer"]],
 "trigger": "\"Which cells can reach target X?\" → start at <b>X and search backwards</b> (reverse the edge direction).",
 "edges": "1 × 1 grid → that cell · all equal heights → every cell · strictly increasing rows.",
 "related": "#1020 Number of Enclaves · #130 Surrounded Regions · #778 Swim in Rising Water",
 "recall": "flood uphill (≥) from each ocean's shore; answer = cells in both floods.",
}

DISTINCT_ISLANDS = {
 "id": "number-of-distinct-islands", "lc": 694, "title": "Number of Distinct Islands", "diff": "Medium",
 "tags": ["Grid DFS", "Hashing shapes", "Premium"], "tech": "Describe each island by a translation-free key",
 "problem": ["Count islands of 1s that have different shapes. Two islands are the same if one can be shifted (not rotated or reflected) onto the other.",
             "Give every island a key that ignores where it sits. Either list its cells relative to its first scanned cell, or record the DFS path itself (directions plus \"back\" markers). Equal shapes produce equal keys; a set counts them."],
 "bullets": ["1 ≤ m, n ≤ 50.", "LeetCode Premium problem."],
 "example": "[[1, 1, 0, 1, 1],\n [1, 0, 0, 0, 0],\n [0, 0, 0, 0, 1],\n [1, 1, 0, 1, 1]] → 3",
 "example_note": "The top-left and bottom-right L shapes are mirror images, so they differ.",
 "approaches": [
  {"title": "Relative cell offsets as the key", "time": "O(m · n log(m · n))", "space": "O(m · n)",
   "intuition": "the first cell found by the row-major scan is the same corner for every copy of a shape. Store each cell's offset from it (encoded as one Int), sorted.",
   "steps": ["DFS the island; offset = (r − sr, c − sc).", "Encode dr · 2n + (dc + n); sort.", "Insert the array into a Set; return its size."],
   "note": "dc can be negative, hence the + n shift.",
   "code": """func numDistinctIslands(_ grid: [[Int]]) -> Int {
    var g = grid, shapes = Set<[Int]>()
    let m = g.count, n = g[0].count
    for sr in 0..<m {
        for sc in 0..<n where g[sr][sc] == 1 {
            var cells: [Int] = [], stack = [(sr, sc)]
            g[sr][sc] = 0
            while let p = stack.popLast() {
                // offset from the island's first cell
                cells.append((p.0 - sr) * 2 * n + (p.1 - sc + n))
                for (dr, dc) in dirs {
                    let r = p.0 + dr, c = p.1 + dc
                    if r >= 0, r < m, c >= 0, c < n, g[r][c] == 1 {
                        g[r][c] = 0; stack.append((r, c))
                    }
                }
            }
            shapes.insert(cells.sorted())
        }
    }
    return shapes.count
}"""},
  {"title": "DFS path signature", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "record the move taken into each cell (d, u, r, l) and a \"b\" when leaving it. Same shape and same scan start → same string. The b markers stop different shapes from producing the same move sequence.",
   "steps": ["dfs(r, c, move): append move, recurse in a fixed order, append \"b\".", "Start each island with \"s\".", "Count distinct strings."],
   "note": "No sorting; the fixed direction order makes the walk deterministic.",
   "code": """func numDistinctIslands(_ grid: [[Int]]) -> Int {
    var g = grid, shapes = Set<String>(), path = ""
    let m = g.count, n = g[0].count
    func dfs(_ r: Int, _ c: Int, _ move: Character) {
        guard r >= 0, r < m, c >= 0, c < n,
              g[r][c] == 1 else { return }
        g[r][c] = 0
        path.append(move)
        dfs(r + 1, c, "d"); dfs(r - 1, c, "u")
        dfs(r, c + 1, "r"); dfs(r, c - 1, "l")
        path.append("b")  // backtrack: this branch is done
    }
    for r in 0..<m {
        for c in 0..<n where g[r][c] == 1 {
            path = ""; dfs(r, c, "s"); shapes.insert(path)
        }
    }
    return shapes.count
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Island start", "Signature", "New?"],
  "rows": [["(0, 0)","s d b r b b","yes"],["(0, 3)","s r b b","yes"],["(2, 4)","s d l b b b","yes"],["(3, 0)","s r b b","no (same as (0, 3))"]],
  "hit": 3, "mono": [1], "note": "3 distinct shapes ✓"},
 "side": [["Sorted offsets", "O(mn log mn)", "O(mn)", "Easy to extend"],
          ["Path signature", "O(mn)", "O(mn)", "Default answer"]],
 "trigger": "Count <b>distinct shapes</b> → canonical key per component (offsets from a fixed anchor, or a DFS path string) in a set.",
 "edges": "One cell islands all match · mirrored shapes differ · no land → 0.",
 "related": "#200 Number of Islands · #711 Number of Distinct Islands II · #49 Group Anagrams",
 "recall": "key = DFS moves + \"b\" on return (or sorted offsets from the first cell); count distinct keys.",
}

LARGE_ISLAND = {
 "id": "making-a-large-island", "lc": 827, "title": "Making A Large Island", "diff": "Hard",
 "tags": ["Grid DFS", "Component labels"], "tech": "Label islands with ids and sizes; try each 0",
 "problem": ["In an n × n grid of 0s and 1s you may change at most one 0 into 1. Return the size of the largest island possible.",
             "Flipping a 0 joins the islands around it. Label every island once with an id and remember its size; then a 0's result is 1 plus the sizes of its distinct neighbouring islands. Use a set, because one island can touch the 0 from two sides."],
 "bullets": ["1 ≤ n ≤ 500."],
 "example": "[[1, 0], [0, 1]] → 3\n[[1, 1], [1, 0]] → 4\n[[1, 1], [1, 1]] → 4",
 "example_note": "With no 0 to flip, the answer is n².",
 "approaches": [
  {"title": "Flip each 0 and measure", "time": "O(n⁴)", "space": "O(n²)",
   "intuition": "try every 0: set it to 1, BFS the island containing it, and put it back.",
   "steps": ["For each 0: flip, size = BFS from it, unflip.", "No 0 at all → n²."],
   "note": "Re-measures the same islands for every 0.",
   "code": """func largestIsland(_ grid: [[Int]]) -> Int {
    var g = grid
    let n = g.count
    func size(_ sr: Int, _ sc: Int) -> Int {  // BFS island size
        var seen: Set = [sr * n + sc], q = [(sr, sc)], head = 0
        while head < q.count {
            let (r, c) = q[head]; head += 1
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                if nr >= 0, nr < n, nc >= 0, nc < n, g[nr][nc] == 1,
                   seen.insert(nr * n + nc).inserted {
                    q.append((nr, nc))
                }
            }
        }
        return q.count
    }
    var best = 0, hasZero = false
    for r in 0..<n {
        for c in 0..<n where g[r][c] == 0 {
            hasZero = true
            g[r][c] = 1; best = max(best, size(r, c)); g[r][c] = 0
        }
    }
    return hasZero ? best : n * n
}"""},
  {"title": "Label islands, then combine around each 0", "time": "O(n²)", "space": "O(n²)",
   "intuition": "give each island an id starting at 2 (so ids don't clash with 0 and 1) and store area[id]. For each 0, collect the ids of its up to four neighbours in a set and add their areas plus one.",
   "steps": ["Iterative DFS labels cells with id; area.append(size).", "best = largest island (covers the no-0 case).", "Each 0: 1 + sum of area over distinct neighbour ids."],
   "note": "An explicit stack avoids deep recursion on a 500 × 500 grid.",
   "code": """func largestIsland(_ grid: [[Int]]) -> Int {
    var g = grid, area = [0, 0]  // area[id]; ids start at 2
    let n = g.count
    for sr in 0..<n {
        for sc in 0..<n where g[sr][sc] == 1 {
            let id = area.count
            g[sr][sc] = id
            var stack = [(sr, sc)], size = 0
            while let p = stack.popLast() {
                size += 1
                for (dr, dc) in dirs {
                    let r = p.0 + dr, c = p.1 + dc
                    if r >= 0, r < n, c >= 0, c < n, g[r][c] == 1 {
                        g[r][c] = id; stack.append((r, c))
                    }
                }
            }
            area.append(size)
        }
    }
    var best = area.max()!  // no 0 → the biggest island
    for r in 0..<n {
        for c in 0..<n where g[r][c] == 0 {
            var ids = Set<Int>()  // an island may touch twice
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                if nr >= 0, nr < n, nc >= 0, nc < n, g[nr][nc] > 1 {
                    ids.insert(g[nr][nc])
                }
            }
            best = max(best, 1 + ids.reduce(0) { $0 + area[$1] })
        }
    }
    return best
}"""},
 ],
 "dry": {"intro": "[[1, 0], [0, 1]] · approach 2",
  "headers": ["Step", "Grid", "area", "best"],
  "rows": [["label","2 0 / 0 3","[0, 0, 1, 1]","1"],["0 at (0, 1)","neighbours 2, 3","1 + 1 + 1","3"],["0 at (1, 0)","neighbours 2, 3","1 + 1 + 1","3 ✓"]],
  "hit": 2, "mono": [1]},
 "side": [["Flip and measure", "O(n⁴)", "O(n²)", "Brute force"],
          ["Label + combine", "O(n²)", "O(n²)", "Default answer"]],
 "trigger": "\"Change one cell to merge components\" → <b>label components with ids and sizes</b>, then evaluate each candidate cell locally.",
 "edges": "All 1s → n² · all 0s → 1 · the same island on two sides of a 0.",
 "related": "#200 Number of Islands · #695 Max Area of Island · #305 Number of Islands II",
 "recall": "label islands id ≥ 2 with area[id]; each 0 → 1 + Σ area of distinct neighbour ids.",
}

CLONE_GRAPH = {
 "id": "clone-graph", "lc": 133, "title": "Clone Graph", "diff": "Medium",
 "tags": ["Graph DFS", "BFS", "Hash map"], "tech": "Map original node → copy; create before recursing",
 "problem": ["Given a node of a connected undirected graph, return a deep copy of the graph. Each Node has val and a list of neighbors.",
             "The graph has cycles, so a naive recursive copy would loop forever. Keep a dictionary from each original node to its copy and register the copy <b>before</b> visiting neighbours; when a cycle leads back, the existing copy is reused."],
 "bullets": ["0 ≤ nodes ≤ 100; values are unique 1 … 100; no repeated edges or self-loops."],
 "example": "adjList = [[2, 4], [1, 3],\n           [2, 4], [1, 3]]\n→ the same structure, new nodes",
 "example_note": "Node 1 links to 2 and 4, and so on.",
 "approaches": [
  {"title": "DFS with a copies map", "time": "O(V + E)", "space": "O(V)",
   "intuition": "clone(n): return the existing copy if there is one; otherwise create it, store it, then fill its neighbours by cloning each.",
   "steps": ["copies[ObjectIdentifier(n)] hit → return it.", "Create, store, then copy neighbours recursively."],
   "note": "Storing before recursing is what breaks cycles.",
   "code": """func cloneGraph(_ node: Node?) -> Node? {
    var copies: [ObjectIdentifier: Node] = [:]
    func clone(_ n: Node) -> Node {
        if let c = copies[ObjectIdentifier(n)] { return c }
        let c = Node(n.val)
        copies[ObjectIdentifier(n)] = c  // register before recursing
        c.neighbors = n.neighbors.compactMap { $0 }.map(clone)
        return c
    }
    return node.map(clone)
}"""},
  {"title": "BFS with a copies map", "time": "O(V + E)", "space": "O(V)",
   "intuition": "copy the start node and queue it. For each popped node, create copies for unseen neighbours (queueing them) and link the copy to each neighbour's copy.",
   "steps": ["copies[start] = Node(start.val); queue start.", "Pop n; for each neighbour: create + queue if new; append its copy to copies[n].neighbors."],
   "note": "No recursion; same map trick.",
   "code": """func cloneGraph(_ node: Node?) -> Node? {
    guard let start = node else { return nil }
    var copies = [ObjectIdentifier(start): Node(start.val)]
    var q = [start], head = 0
    while head < q.count {
        let n = q[head]; head += 1
        let copy = copies[ObjectIdentifier(n)]!
        for case let nb? in n.neighbors {
            let id = ObjectIdentifier(nb)
            if copies[id] == nil {  // first time we see nb
                copies[id] = Node(nb.val); q.append(nb)
            }
            copy.neighbors.append(copies[id]!)
        }
    }
    return copies[ObjectIdentifier(start)]
}""",
   "why": "<b>Swift note:</b> <code>ObjectIdentifier</code> keys a dictionary by object identity, so the solution doesn't depend on values being unique. Here values are unique, so <code>[Int: Node]</code> would also work."},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Pop", "New copies", "Links added to its copy"],
  "rows": [["1","2, 4","2′, 4′"],["2","3","1′, 3′"],["4","","1′, 3′"],["3","","2′, 4′ ✓"]],
  "hit": 3},
 "side": [["DFS + map", "O(V + E)", "O(V)", "Shortest code"],
          ["BFS + map", "O(V + E)", "O(V)", "No recursion"]],
 "trigger": "Deep-copy anything with <b>cycles or shared nodes</b> → old → new map, created before following edges.",
 "edges": "nil input → nil · single node with no neighbours · two nodes pointing at each other.",
 "related": "#138 Copy List with Random Pointer · #1490 Clone N-ary Tree · #1485 Clone Binary Tree With Random Pointer",
 "recall": "map[old] = new before visiting neighbours; reuse map hits.",
}

ALL_PATHS = {
 "id": "all-paths-source-target", "lc": 797, "title": "All Paths From Source to Target", "diff": "Medium",
 "tags": ["Graph DFS", "Backtracking", "DAG"], "tech": "DFS with a path stack; no visited set needed in a DAG",
 "problem": ["graph is a directed acyclic graph of n nodes, given as adjacency lists. Return every path from node 0 to node n − 1.",
             "Because there are no cycles, a DFS can't loop, so it can explore freely without a visited set. Push a node onto the current path, recurse, pop it: classic backtracking. Every arrival at n − 1 records a copy of the path."],
 "bullets": ["2 ≤ n ≤ 15; the number of paths can be exponential."],
 "example": "[[1, 2], [3], [3], []]\n→ [[0, 1, 3], [0, 2, 3]]\n[[4, 3, 1], [3, 2, 4], [3], [4], []]\n→ 5 paths",
 "example_note": "Any order of paths is accepted.",
 "approaches": [
  {"title": "Backtracking DFS", "time": "O(2ⁿ · n)", "space": "O(n) + output",
   "intuition": "keep one path array; extend it with each neighbour, recurse, remove it.",
   "steps": ["u == target → append a copy.", "Else for v in graph[u]: append v, dfs(v), removeLast."],
   "note": "Output size dominates; nothing faster is possible in the worst case.",
   "code": """func allPathsSourceTarget(_ graph: [[Int]]) -> [[Int]] {
    let target = graph.count - 1
    var out: [[Int]] = [], path = [0]
    func dfs(_ u: Int) {
        if u == target { out.append(path); return }
        for v in graph[u] {
            path.append(v); dfs(v); path.removeLast()
        }
    }
    dfs(0)
    return out
}"""},
  {"title": "Memoised paths from each node", "time": "O(2ⁿ · n)", "space": "O(2ⁿ · n)",
   "intuition": "paths(u) = every path from u to the target. It's [[target]] at the target, otherwise u prepended to paths(v) for each child. Memoise so shared suffixes are built once.",
   "steps": ["paths(target) = [[target]].", "paths(u) = flatMap over v of [u] + p for p in paths(v).", "Cache per node."],
   "note": "Helps when many routes share the same tails.",
   "code": """func allPathsSourceTarget(_ graph: [[Int]]) -> [[Int]] {
    var memo: [Int: [[Int]]] = [:]
    func paths(_ u: Int) -> [[Int]] {
        if u == graph.count - 1 { return [[u]] }
        if let m = memo[u] { return m }
        let res = graph[u].flatMap { v in paths(v).map { [u] + $0 } }
        memo[u] = res
        return res
    }
    return paths(0)
}"""},
 ],
 "dry": {"intro": "[[1, 2], [3], [3], []] · approach 1",
  "headers": ["Call", "path", "Action"],
  "rows": [["dfs(0)","0","try 1"],["dfs(1)","0 1","try 3"],["dfs(3)","0 1 3","record"],["back to 0","0","try 2"],["dfs(2) → dfs(3)","0 2 3","record ✓"]],
  "hit": 4, "mono": [1]},
 "side": [["Backtracking", "O(2ⁿ · n)", "O(n)", "Default answer"],
          ["Memoised suffixes", "O(2ⁿ · n)", "O(2ⁿ · n)", "Shared tails"]],
 "trigger": "<b>Enumerate all paths</b> in a DAG → backtracking DFS with a path stack (no visited set).",
 "edges": "Direct edge 0 → n − 1 · node with no outgoing edges (dead end) · many parallel routes.",
 "related": "#46 Permutations · #1971 Find if Path Exists in Graph · #112 Path Sum",
 "recall": "path.append(v); dfs(v); path.removeLast(); record at the target.",
}

EMPLOYEE = {
 "id": "employee-importance", "lc": 690, "title": "Employee Importance", "diff": "Medium",
 "tags": ["Graph DFS", "BFS", "Hash map"], "tech": "Index employees by id, then sum the subtree",
 "problem": ["Each Employee has an id, an importance value and a list of direct subordinates' ids. Return the total importance of employee id and everyone under them, directly or indirectly.",
             "The org chart is a tree given as id references. The work is a subtree sum; what makes it fast is looking employees up by id in O(1) instead of searching the array each time."],
 "bullets": ["1 ≤ n ≤ 2000; ids are unique; no cycles."],
 "example": "[[1, 5, [2, 3]],\n [2, 3, []],\n [3, 3, []]], id = 1 → 11",
 "example_note": "5 + 3 + 3.",
 "approaches": [
  {"title": "DFS with a linear search per id", "time": "O(n²)", "space": "O(n)",
   "intuition": "find the employee by scanning the array, add their importance and recurse into subordinates.",
   "steps": ["e = employees.first { $0.id == id }.", "importance + sum of total(sub)."],
   "note": "Each lookup scans the whole list.",
   "code": """func getImportance(_ employees: [Employee], _ id: Int) -> Int {
    let e = employees.first { $0.id == id }!
    return e.importance + e.subordinates.reduce(0) {
        $0 + getImportance(employees, $1)
    }
}"""},
  {"title": "Dictionary + BFS", "time": "O(n)", "space": "O(n)",
   "intuition": "build id → employee once, then walk the subtree with a queue, adding importance as you go.",
   "steps": ["byId = Dictionary(uniqueKeysWithValues:).", "Queue id; pop, add importance, queue subordinates."],
   "note": "A recursive DFS over byId works just as well.",
   "code": """func getImportance(_ employees: [Employee], _ id: Int) -> Int {
    let byId = Dictionary(uniqueKeysWithValues:
                          employees.map { ($0.id, $0) })
    var q = [id], head = 0, total = 0
    while head < q.count {
        let e = byId[q[head]]!; head += 1
        total += e.importance
        q += e.subordinates
    }
    return total
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Pop id", "Importance", "Queue adds", "total"],
  "rows": [["1","5","2, 3","5"],["2","3","","8"],["3","3","","11 ✓"]],
  "hit": 2},
 "side": [["Linear search", "O(n²)", "O(n)", "Tiny inputs"],
          ["Dictionary + BFS", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Tree given as <b>id references</b> → build an id → node map first, then DFS/BFS.",
 "edges": "Employee with no subordinates · deep chain · negative importance values.",
 "related": "#1376 Time Needed to Inform All Employees · #339 Nested List Weight Sum · #559 Maximum Depth of N-ary Tree",
 "recall": "byId map; BFS from id summing importance, queueing subordinates.",
}

INFORM = {
 "id": "time-needed-inform-employees", "lc": 1376, "title": "Time Needed to Inform All Employees", "diff": "Medium",
 "tags": ["Tree DFS", "BFS"], "tech": "Answer = the costliest root-to-leaf path",
 "problem": ["n employees form a tree under headID (manager[i] is i's boss, −1 for the head). A manager needs informTime[i] minutes to tell all direct reports at once. Return the minutes until everyone knows.",
             "News reaches an employee after the sum of informTime along the chain of managers above them. Everyone is informed when the slowest such chain finishes, so the answer is the maximum root-to-leaf sum of manager times."],
 "bullets": ["1 ≤ n ≤ 10⁵; informTime[i] = 0 exactly when i has no reports."],
 "example": "n = 7, headID = 6\nmanager    = [1, 2, 3, 4, 5, 6, -1]\ninformTime = [0, 6, 5, 4, 3, 2, 1]\n→ 21",
 "example_note": "A single chain 6 → 5 → … → 0: 1 + 2 + 3 + 4 + 5 + 6.",
 "approaches": [
  {"title": "Walk up from every leaf", "time": "O(n · h)", "space": "O(1)",
   "intuition": "for each employee with no reports, add up informTime of every manager above them.",
   "steps": ["Leaves: informTime[i] == 0.", "Follow manager[] to −1, summing informTime.", "Return the largest sum."],
   "note": "h = tree height; a long chain makes this quadratic.",
   "code": """func numOfMinutes(_ n: Int, _ headID: Int, _ manager: [Int],
                  _ informTime: [Int]) -> Int {
    var best = 0
    for i in 0..<n where informTime[i] == 0 {  // leaves only
        var t = 0, cur = manager[i]
        while cur != -1 { t += informTime[cur]; cur = manager[cur] }
        best = max(best, t)
    }
    return best
}"""},
  {"title": "Children lists + BFS from the head", "time": "O(n)", "space": "O(n)",
   "intuition": "turn manager[] into children lists. BFS from the head carrying the time news arrives; a child hears at its manager's time plus the manager's informTime.",
   "steps": ["kids[manager[i]].append(i).", "Queue (head, 0); pop (u, t); best = max(best, t).", "Queue (v, t + informTime[u]) for each child."],
   "note": "Each employee is processed once; no recursion depth issues.",
   "code": """func numOfMinutes(_ n: Int, _ headID: Int, _ manager: [Int],
                  _ informTime: [Int]) -> Int {
    var kids = [[Int]](repeating: [], count: n)
    for i in 0..<n where manager[i] != -1 { kids[manager[i]].append(i) }
    var q = [(headID, 0)], head = 0, best = 0  // (employee, time)
    while head < q.count {
        let (u, t) = q[head]; head += 1
        best = max(best, t)
        for v in kids[u] { q.append((v, t + informTime[u])) }
    }
    return best
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Pop (u, t)", "Child", "Child hears at"],
  "rows": [["(6, 0)","5","0 + 1 = 1"],["(5, 1)","4","1 + 2 = 3"],["(4, 3)","3","6"],["(3, 6), (2, 10)","2, 1","10, 15"],["(1, 15)","0","15 + 6 = 21"],["(0, 21)","","best = 21 ✓"]],
  "hit": 5},
 "side": [["Walk up from leaves", "O(n · h)", "O(1)", "No extra structure"],
          ["Children + BFS", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Parent array + \"time for something to reach everyone\" → build children, <b>max root-to-leaf path sum</b>.",
 "edges": "n = 1 → 0 · a star (head informs everyone) · a long chain.",
 "related": "#690 Employee Importance · #743 Network Delay Time · #104 Maximum Depth of Binary Tree",
 "recall": "kids from manager[]; BFS (u, t) → children get t + informTime[u]; answer = max t.",
}

DIFF_ADJ = {
 "id": "longest-path-different-adjacent", "lc": 2246, "title": "Longest Path With Different Adjacent Characters", "diff": "Hard",
 "tags": ["Tree DP", "Post-order"], "tech": "At each node, join its two longest valid child chains",
 "problem": ["A tree of n nodes is given by parent[] (root 0) and node i has character s[i]. Return the number of nodes on the longest path in which no two adjacent nodes share a character.",
             "Like the diameter of a tree: every path has a highest node where it bends. At that node, the best path uses the two longest downward chains through children whose character differs from it. Compute those chains bottom-up."],
 "bullets": ["1 ≤ n ≤ 10⁵; s is lowercase."],
 "example": "parent = [-1, 0, 0, 1, 1, 2]\ns = \"abacbe\" → 3\nparent = [-1, 0, 0, 0]\ns = \"aabc\" → 3",
 "example_note": "First: 0 → 1 → 3 (a, b, c).",
 "approaches": [
  {"title": "Longest valid path from every start", "time": "O(n²)", "space": "O(n)",
   "intuition": "build the undirected tree; from each node, DFS along edges whose endpoints differ in character and track the longest path length.",
   "steps": ["adj from parent[].", "Stack (node, from, length) from each start.", "Step only to v ≠ from with s[v] ≠ s[u]."],
   "note": "Every path is found twice, once from each end.",
   "code": """func longestPath(_ parent: [Int], _ s: String) -> Int {
    let ch = Array(s.utf8), n = parent.count
    var adj = [[Int]](repeating: [], count: n)
    for i in 1..<n { adj[i].append(parent[i]); adj[parent[i]].append(i) }
    var best = 1
    for start in 0..<n {
        var stack = [(start, -1, 1)]  // (node, came from, length)
        while let t = stack.popLast() {
            let (u, from, len) = t
            best = max(best, len)
            for v in adj[u] where v != from && ch[v] != ch[u] {
                stack.append((v, u, len + 1))
            }
        }
    }
    return best
}"""},
  {"title": "Bottom-up: two longest child chains", "time": "O(n)", "space": "O(n)",
   "intuition": "down[u] = longest valid chain starting at u and going down. Process nodes children-first (reverse BFS order). Keep the top two down[v] among children with a different character: the path bending at u has 1 + top1 + top2 nodes.",
   "steps": ["BFS order from 0; process it in reverse.", "Top two down[v] over children with ch[v] ≠ ch[u].", "down[u] = 1 + top1; best = max(best, 1 + top1 + top2)."],
   "note": "Reverse BFS order replaces recursion, which could be 10⁵ deep.",
   "code": """func longestPath(_ parent: [Int], _ s: String) -> Int {
    let ch = Array(s.utf8), n = parent.count
    var kids = [[Int]](repeating: [], count: n)
    for i in 1..<n { kids[parent[i]].append(i) }
    var order = [0], i = 0  // BFS order: parents first
    while i < order.count { order += kids[order[i]]; i += 1 }
    var down = [Int](repeating: 1, count: n), best = 1
    for u in order.reversed() {  // children before parents
        var top1 = 0, top2 = 0
        for v in kids[u] where ch[v] != ch[u] {
            if down[v] > top1 { top2 = top1; top1 = down[v] }
            else if down[v] > top2 { top2 = down[v] }
        }
        down[u] = 1 + top1
        best = max(best, 1 + top1 + top2)  // path bends at u
    }
    return best
}"""},
 ],
 "dry": {"intro": "parent [−1, 0, 0, 1, 1, 2], s = \"abacbe\" · approach 2",
  "headers": ["u (char)", "Usable children (down)", "down[u]", "Through u"],
  "rows": [["3 c, 4 b, 5 e","leaves","1","1"],["2 a","5 (1)","2","2"],["1 b","3 (1); 4 is b too","2","2"],["0 a","1 (2); 2 is a too","3","3 ✓"]],
  "hit": 3},
 "side": [["Search from each node", "O(n²)", "O(n)", "Brute force"],
          ["Top-two chains", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Longest path in a tree with a rule on edges → <b>tree diameter DP</b>: best two child chains at each node.",
 "edges": "n = 1 → 1 · all characters equal → 1 · a star with distinct leaves → 3.",
 "related": "#543 Diameter of Binary Tree · #124 Binary Tree Maximum Path Sum · #1245 Tree Diameter",
 "recall": "down[u] = 1 + best child chain (different char); answer = max 1 + top1 + top2.",
}

GRID_DFS = [FLOOD_FILL, ISLANDS, ENCLAVES, SURROUNDED, PACIFIC, DISTINCT_ISLANDS, LARGE_ISLAND]
GRAPH_DFS = [CLONE_GRAPH, ALL_PATHS, EMPLOYEE, INFORM, DIFF_ADJ]
