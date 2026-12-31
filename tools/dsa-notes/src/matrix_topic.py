# Topic 11 · Matrix (AlgoMaster AM-600, Dec 2026). Sub-topics: Matrix Traversal (3), Matrix Transformation (5).
# All solutions ported line by line to Python and checked in /home/claude/tests/mx_ports.py.

SPIRAL = {
 "id": "spiral-matrix", "lc": 54, "title": "Spiral Matrix", "diff": "Medium",
 "tags": ["Matrix", "Simulation", "Boundaries"], "tech": "Walk a side, shrink that side",
 "problem": ["Return all elements of an <code>m × n</code> matrix in spiral order: along the top row, down the right column, back along the bottom, up the left, then the same again one layer in.",
             "Like peeling an onion from the outside: finish the outer ring, then move one layer inward."],
 "bullets": ["1 ≤ m, n ≤ 10; −100 ≤ matrix[i][j] ≤ 100.", "The matrix need not be square."],
 "example": "[[1, 2, 3],\n [4, 5, 6],\n [7, 8, 9]]\n→ [1, 2, 3, 6, 9, 8, 7, 4, 5]\n\n3 × 4: 1…12 row by row\n→ [1, 2, 3, 4, 8, 12, 11, 10,\n   9, 5, 6, 7]",
 "example_note": "Non-square grids are where most bugs show up: a single leftover row or column must not be read twice.",
 "approaches": [
  {"title": "Peel the top row, rotate the rest", "time": "O(m·n·min(m, n))", "space": "O(m·n)",
   "intuition": "the top row is always next in spiral order. Take it, then turn what's left 90° counter-clockwise so its next side becomes the new top row.",
   "steps": ["Append and remove the first row.", "Rotate the remainder counter-clockwise: the last column becomes the first row.", "Repeat until empty."],
   "note": "Short to write, but every rotation copies the rest of the grid.",
   "code": """func spiralOrder(_ matrix: [[Int]]) -> [Int] {
    var m = matrix, out: [Int] = []
    while !m.isEmpty {
        out += m.removeFirst()
        guard let cols = m.first?.count else { break }
        // counter-clockwise: last column becomes the top row
        m = (0..<cols).reversed().map { c in m.map { $0[c] } }
    }
    return out
}"""},
  {"title": "Direction + visited grid", "time": "O(m·n)", "space": "O(m·n)",
   "intuition": "walk like a robot: keep going in the current direction, and turn right whenever the next cell is outside the grid or already visited.",
   "steps": ["Directions right, down, left, up.", "Visit m·n cells; mark each one.", "Blocked ahead → turn right (d = (d + 1) % 4)."],
   "note": "Easy to get right; costs a Bool per cell.",
   "code": """func spiralOrder(_ matrix: [[Int]]) -> [Int] {
    let m = matrix.count, n = matrix[0].count
    let dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]  // R D L U
    let row = [Bool](repeating: false, count: n)
    var seen = [[Bool]](repeating: row, count: m)
    var r = 0, c = 0, d = 0, out: [Int] = []
    for _ in 0..<(m * n) {
        out.append(matrix[r][c])
        seen[r][c] = true
        var nr = r + dirs[d].0, nc = c + dirs[d].1
        if !(0..<m).contains(nr) || !(0..<n).contains(nc)
            || seen[nr][nc] {
            d = (d + 1) % 4  // blocked: turn right
            nr = r + dirs[d].0; nc = c + dirs[d].1
        }
        (r, c) = (nr, nc)
    }
    return out
}"""},
  {"title": "Four shrinking boundaries", "time": "O(m·n)", "space": "O(1) extra",
   "intuition": "keep top, bottom, left and right. Walk one side, then move that boundary inward. Stop as soon as two boundaries cross.",
   "steps": ["Top row left→right; top += 1.", "Right column top→bottom; right −= 1.", "Bottom row right→left; bottom −= 1.", "Left column bottom→top; left += 1.", "Check for a crossing after every side."],
   "note": "Checking after every side is what stops a single leftover row or column from being read twice.",
   "code": """func spiralOrder(_ matrix: [[Int]]) -> [Int] {
    var top = 0, bottom = matrix.count - 1
    var left = 0, right = matrix[0].count - 1
    var out: [Int] = []
    while true {
        for c in left...right { out.append(matrix[top][c]) }
        top += 1
        if top > bottom { break }
        for r in top...bottom { out.append(matrix[r][right]) }
        right -= 1
        if left > right { break }
        for c in (left...right).reversed() {
            out.append(matrix[bottom][c])
        }
        bottom -= 1
        if top > bottom { break }
        for r in (top...bottom).reversed() {
            out.append(matrix[r][left])
        }
        left += 1
        if left > right { break }
    }
    return out
}""",
   "why": "<b>Swift note:</b> <code>a...b</code> crashes when a &gt; b. The break after each side guarantees every closed range below it is valid."},
 ],
 "dry": {"intro": "3 × 4 grid holding 1…12 · approach 3",
  "headers": ["Side", "Cells walked", "Added", "Bounds after"],
  "rows": [["Top", "row 0, c 0…3", "1 2 3 4", "top = 1"],
           ["Right", "col 3, r 1…2", "8 12", "right = 2"],
           ["Bottom", "row 2, c 2…0", "11 10 9", "bottom = 1"],
           ["Left", "col 0, r 1…1", "5", "left = 1"],
           ["Top", "row 1, c 1…2", "6 7", "top = 2 &gt; bottom → stop ✓"]],
  "hit": 4, "mono": [1, 2], "note": "Result: 1 2 3 4 8 12 11 10 9 5 6 7."},
 "side": [["Peel + rotate", "O(m·n·min)", "O(m·n)", "Quick to write"],
          ["Direction + visited", "O(m·n)", "O(m·n)", "Robot-style simulation"],
          ["Boundaries", "O(m·n)", "O(1) extra", "Default answer"]],
 "trigger": "\"Spiral order\" or \"layer by layer\" → <b>four boundaries</b>, check for a crossing after each side.",
 "edges": "1 × n row · m × 1 column · 1 × 1 · m ≠ n.",
 "related": "#59 Spiral Matrix II · #885 Spiral Matrix III · #2326 Spiral Matrix IV",
 "recall": "top row, right col, bottom row, left col; shrink each side and break when bounds cross. O(m·n), O(1).",
}

SPIRAL_II = {
 "id": "spiral-matrix-ii", "lc": 59, "title": "Spiral Matrix II", "diff": "Medium",
 "tags": ["Matrix", "Simulation", "Boundaries"], "tech": "Same walk, write instead of read",
 "problem": ["Given n, build an <code>n × n</code> matrix filled with 1…n² in spiral order.",
             "Spiral Matrix in reverse: instead of reading cells along the spiral, write a counter into them."],
 "bullets": ["1 ≤ n ≤ 20."],
 "example": "n = 3\n→ [[1, 2, 3],\n   [8, 9, 4],\n   [7, 6, 5]]\n\nn = 1 → [[1]]",
 "example_note": "The counter runs 1…n² while the walk circles inward.",
 "approaches": [
  {"title": "Direction + the grid as its own visited mark", "time": "O(n²)", "space": "O(1) extra",
   "intuition": "an empty cell holds 0, so the grid itself shows where you've been. Walk; turn right when the next cell is outside or already filled.",
   "steps": ["Write k into (r, c).", "Look ahead; outside or non-zero → turn right.", "Step."],
   "note": "No separate visited array: the output doubles as one.",
   "why": "<b>Swift note:</b> <code>Array(repeating: Array(repeating: 0, count: n), count: n)</code> gives n independent rows, because arrays are values. (Python's <code>[[0] * n] * n</code> famously aliases one row.)",
   "code": """func generateMatrix(_ n: Int) -> [[Int]] {
    var m = Array(repeating: Array(repeating: 0, count: n),
                  count: n)
    let dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    var r = 0, c = 0, d = 0
    for k in 1...(n * n) {
        m[r][c] = k
        let nr = r + dirs[d].0, nc = c + dirs[d].1
        let ok = (0..<n).contains(nr) && (0..<n).contains(nc)
        if !ok || m[nr][nc] != 0 {
            d = (d + 1) % 4  // blocked: turn right
        }
        r += dirs[d].0; c += dirs[d].1
    }
    return m
}"""},
  {"title": "Four shrinking boundaries", "time": "O(n²)", "space": "O(1) extra",
   "intuition": "the Spiral Matrix boundary walk, writing k += 1 into each cell instead of reading it.",
   "steps": ["Top row, right column, bottom row, left column.", "Shrink the side just walked.", "Break when two boundaries cross."],
   "note": "No look-ahead and no zero check, just four loops per layer.",
   "code": """func generateMatrix(_ n: Int) -> [[Int]] {
    var m = Array(repeating: Array(repeating: 0, count: n),
                  count: n)
    var top = 0, bottom = n - 1, left = 0, right = n - 1
    var k = 1
    while true {
        for c in left...right { m[top][c] = k; k += 1 }
        top += 1
        if top > bottom { break }
        for r in top...bottom { m[r][right] = k; k += 1 }
        right -= 1
        if left > right { break }
        for c in (left...right).reversed() {
            m[bottom][c] = k; k += 1
        }
        bottom -= 1
        if top > bottom { break }
        for r in (top...bottom).reversed() {
            m[r][left] = k; k += 1
        }
        left += 1
        if left > right { break }
    }
    return m
}"""},
 ],
 "dry": {"intro": "n = 3 · approach 2",
  "headers": ["Side", "Cells", "Written", "Bounds after"],
  "rows": [["Top", "row 0, c 0…2", "1 2 3", "top = 1"],
           ["Right", "col 2, r 1…2", "4 5", "right = 1"],
           ["Bottom", "row 2, c 1…0", "6 7", "bottom = 1"],
           ["Left", "col 0, r 1…1", "8", "left = 1"],
           ["Top", "row 1, c 1…1", "9", "top = 2 &gt; bottom → stop ✓"]],
  "hit": 4, "mono": [1, 2], "note": "The centre cell is the last top-row walk of length 1."},
 "side": [["Direction + grid", "O(n²)", "O(1) extra", "Reuses the output"],
          ["Boundaries", "O(n²)", "O(1) extra", "Default answer"]],
 "trigger": "\"Fill 1…n² in spiral order\" → the <b>same boundary walk</b>, writing a counter.",
 "edges": "n = 1 · even n (no single centre cell) · odd n (centre filled last).",
 "related": "#54 Spiral Matrix · #885 Spiral Matrix III · #2326 Spiral Matrix IV",
 "recall": "Boundary walk with k += 1 into each cell; break when bounds cross. O(n²).",
}

DIAGONAL = {
 "id": "diagonal-traverse", "lc": 498, "title": "Diagonal Traverse", "diff": "Medium",
 "tags": ["Matrix", "Simulation", "r + c"], "tech": "Cells on one diagonal share r + c",
 "problem": ["Return all elements of an <code>m × n</code> matrix in zigzag diagonal order: up-right along the first diagonal, down-left along the next, and so on.",
             "Every cell on one anti-diagonal has the same r + c. Diagonal s = r + c runs up when s is even, down when s is odd."],
 "bullets": ["1 ≤ m, n ≤ 10⁴; m · n ≤ 10⁴."],
 "example": "[[1, 2, 3],\n [4, 5, 6],\n [7, 8, 9]]\n→ [1, 2, 4, 7, 5, 3, 6, 8, 9]\n\n[[1, 2], [3, 4]] → [1, 2, 3, 4]",
 "example_note": "Diagonals: 1 | 2 4 | 7 5 3 | 6 8 | 9, with every other one reversed.",
 "approaches": [
  {"title": "Sort cells by diagonal", "time": "O(mn log mn)", "space": "O(m·n)",
   "intuition": "the order is just a sort: first by s = r + c, then inside a diagonal by row, descending when s is even and ascending when s is odd.",
   "steps": ["List every (r, c).", "Sort by s, then by row with the direction s decides.", "Map to values."],
   "note": "A correct rule, but sorting is far more than the problem needs.",
   "code": """func findDiagonalOrder(_ mat: [[Int]]) -> [Int] {
    var cells: [(Int, Int)] = []
    for r in mat.indices {
        for c in mat[0].indices { cells.append((r, c)) }
    }
    cells.sort { a, b in
        let sa = a.0 + a.1, sb = b.0 + b.1
        if sa != sb { return sa < sb }
        return sa % 2 == 0 ? a.0 > b.0 : a.0 < b.0  // up : down
    }
    return cells.map { mat[$0.0][$0.1] }
}"""},
  {"title": "Collect each diagonal, reverse the even ones", "time": "O(m·n)", "space": "O(min(m, n)) temp",
   "intuition": "for s = 0…m + n − 2, the rows on diagonal s run from max(0, s − n + 1) to min(s, m − 1). Read them top-down and reverse when s is even.",
   "steps": ["rows = max(0, s − n + 1)…min(s, m − 1).", "diag = mat[r][s − r] for each row.", "Append reversed if s is even."],
   "note": "Clear and linear; the temporary diagonal is at most min(m, n) long.",
   "code": """func findDiagonalOrder(_ mat: [[Int]]) -> [Int] {
    let m = mat.count, n = mat[0].count
    var out: [Int] = []
    for s in 0..<(m + n - 1) {
        let rows = max(0, s - n + 1)...min(s, m - 1)
        let diag = rows.map { mat[$0][s - $0] }
        out += s % 2 == 0 ? Array(diag.reversed()) : diag
    }
    return out
}"""},
  {"title": "Walk and bounce off the walls", "time": "O(m·n)", "space": "O(1) extra",
   "intuition": "move one cell at a time. Even s goes up-right; odd s goes down-left. When a step would leave the grid, slide along the wall instead, which starts the next diagonal.",
   "steps": ["Up-right: on the right wall go down; on the top go right; else (r − 1, c + 1).", "Down-left: on the bottom go right; on the left wall go down; else (r + 1, c − 1)."],
   "note": "Check the right wall before the top (and the bottom before the left) so corners turn the right way.",
   "code": """func findDiagonalOrder(_ mat: [[Int]]) -> [Int] {
    let m = mat.count, n = mat[0].count
    var r = 0, c = 0, out: [Int] = []
    out.reserveCapacity(m * n)
    for _ in 0..<(m * n) {
        out.append(mat[r][c])
        if (r + c) % 2 == 0 {               // moving up-right
            if c == n - 1 { r += 1 }        // right wall
            else if r == 0 { c += 1 }       // top wall
            else { r -= 1; c += 1 }
        } else {                            // moving down-left
            if r == m - 1 { c += 1 }        // bottom wall
            else if c == 0 { r += 1 }       // left wall
            else { r += 1; c -= 1 }
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "3 × 3, values 1…9 · approach 3",
  "headers": ["(r, c)", "Value", "r + c", "Next move"],
  "rows": [["(0, 0)","1","0 up","top wall → right"],["(0, 1)","2","1 down","→ (1, 0)"],["(1, 0)","4","1 down","left wall → down"],
           ["(2, 0)","7","2 up","→ (1, 1)"],["(1, 1)","5","2 up","→ (0, 2)"],["(0, 2)","3","2 up","right wall → down"],
           ["(1, 2)","6","3 down","→ (2, 1)"],["(2, 1)","8","3 down","bottom wall → right"],["(2, 2)","9","4","done ✓"]],
  "hit": 5, "mono": [0, 1]},
 "side": [["Sort by diagonal", "O(mn log mn)", "O(m·n)", "States the rule"],
          ["Collect + reverse", "O(m·n)", "O(min(m, n))", "Clearest linear"],
          ["Walk + bounce", "O(m·n)", "O(1) extra", "Default answer"]],
 "trigger": "Diagonals → group cells by <b>r + c</b> (anti) or <b>r − c</b> (main).",
 "edges": "1 × n · m × 1 · 1 × 1 · corners (two walls).",
 "related": "#1424 Diagonal Traverse II · #1329 Sort the Matrix Diagonally",
 "recall": "Even r + c: up-right; odd: down-left; at a wall slide along it (right / bottom first). O(m·n).",
}

TRANSPOSE = {
 "id": "transpose-matrix", "lc": 867, "title": "Transpose Matrix", "diff": "Easy",
 "tags": ["Matrix", "Index swap"], "tech": "out[c][r] = matrix[r][c]",
 "problem": ["Return the transpose of an <code>m × n</code> matrix: rows become columns, so the result is <code>n × m</code>.",
             "Flip the grid over its main diagonal (top-left to bottom-right): the cell at (r, c) moves to (c, r)."],
 "bullets": ["1 ≤ m, n ≤ 1000; m · n ≤ 10⁵.", "Not necessarily square, so a new matrix is needed."],
 "example": "[[1, 2, 3],\n [4, 5, 6]]\n→ [[1, 4],\n   [2, 5],\n   [3, 6]]",
 "example_note": "A 2 × 3 input gives a 3 × 2 output.",
 "approaches": [
  {"title": "Allocate n × m and copy each cell", "time": "O(m·n)", "space": "O(m·n) output",
   "intuition": "build an n × m grid of zeros and write each value to its flipped position.",
   "steps": ["out = n rows of m zeros.", "out[c][r] = matrix[r][c]."],
   "note": "Every cell is visited once; the output is the only extra memory.",
   "code": """func transpose(_ matrix: [[Int]]) -> [[Int]] {
    let m = matrix.count, n = matrix[0].count
    var out = Array(repeating: Array(repeating: 0, count: m),
                    count: n)
    for r in 0..<m {
        for c in 0..<n { out[c][r] = matrix[r][c] }
    }
    return out
}"""},
  {"title": "Column c becomes row c", "time": "O(m·n)", "space": "O(m·n) output",
   "intuition": "row c of the answer is column c of the input, read top to bottom, which is one map per column.",
   "steps": ["For each column index c, map every row to row[c]."],
   "note": "Same cost, one expression, and no zero-filled grid first.",
   "code": """func transpose(_ matrix: [[Int]]) -> [[Int]] {
    matrix[0].indices.map { c in matrix.map { $0[c] } }
}""",
   "why": "<b>Square follow-up:</b> transpose in place by swapping (i, j) with (j, i) for j &gt; i only; swapping the whole grid would undo itself. This is step one of Rotate Image."},
 ],
 "dry": {"intro": "<code>[[1, 2, 3], [4, 5, 6]]</code> · approach 2",
  "headers": ["c", "Column c, top to bottom", "Becomes"],
  "rows": [["0","1, 4","row 0 = [1, 4]"],["1","2, 5","row 1 = [2, 5]"],["2","3, 6","row 2 = [3, 6] ✓"]],
  "hit": 2, "note": "Result is 3 × 2."},
 "side": [["Copy each cell", "O(m·n)", "O(m·n)", "Explicit indices"],
          ["Map columns", "O(m·n)", "O(m·n)", "Idiomatic Swift"]],
 "trigger": "\"Rows become columns\" → <b>out[c][r] = in[r][c]</b>; in place only when square, swapping j &gt; i.",
 "edges": "1 × n → n × 1 · square · 1 × 1.",
 "related": "#48 Rotate Image · #566 Reshape the Matrix · #1886 Determine Whether Matrix Can Be Obtained by Rotation",
 "recall": "out[c][r] = matrix[r][c], or matrix[0].indices.map { c in matrix.map { $0[c] } }. O(m·n).",
}

ROTATE = {
 "id": "rotate-image", "lc": 48, "title": "Rotate Image", "diff": "Medium",
 "tags": ["Matrix", "In place", "Transpose + reverse"], "tech": "Transpose, then reverse each row",
 "problem": ["Rotate an <code>n × n</code> matrix 90° clockwise, <b>in place</b>: no second matrix.",
             "The cell at (r, c) moves to (c, n − 1 − r). That move is a flip over the diagonal (transpose) followed by a left-right mirror."],
 "bullets": ["1 ≤ n ≤ 20; −1000 ≤ matrix[i][j] ≤ 1000.", "The signature is <code>inout</code>; allocating another n × n matrix is not allowed."],
 "example": "[[1, 2, 3],\n [4, 5, 6],\n [7, 8, 9]]\n→ [[7, 4, 1],\n   [8, 5, 2],\n   [9, 6, 3]]",
 "example_note": "The first column, read bottom-up (7 4 1), becomes the first row.",
 "approaches": [
  {"title": "Rotate into a copy", "time": "O(n²)", "space": "O(n²)",
   "intuition": "write each value to its rotated spot in a second grid, then copy it back.",
   "steps": ["out[c][n − 1 − r] = matrix[r][c].", "matrix = out."],
   "note": "Breaks the in-place rule, but the index formula is worth knowing.",
   "code": """func rotate(_ matrix: inout [[Int]]) {
    let n = matrix.count
    var out = matrix
    for r in 0..<n {
        for c in 0..<n { out[c][n - 1 - r] = matrix[r][c] }
    }
    matrix = out
}"""},
  {"title": "Transpose, then reverse each row", "time": "O(n²)", "space": "O(1)",
   "intuition": "transposing sends (r, c) to (c, r); mirroring each row then sends (c, r) to (c, n − 1 − r), which is exactly the 90° clockwise move.",
   "steps": ["Swap (i, j) with (j, i) for every j &gt; i.", "Reverse every row."],
   "note": "Two simple passes that are easy to explain. For counter-clockwise, reverse each column instead (or reverse the rows first, then transpose).",
   "code": """func rotate(_ matrix: inout [[Int]]) {
    let n = matrix.count
    for i in 0..<n {
        for j in (i + 1)..<n {  // upper triangle only
            (matrix[i][j], matrix[j][i]) =
                (matrix[j][i], matrix[i][j])
        }
    }
    for i in 0..<n { matrix[i].reverse() }
}""",
   "why": "<b>Swift note:</b> <code>swap(&amp;matrix[i][j], &amp;matrix[j][i])</code> is an exclusivity error, because it takes two inout accesses to the same array. Tuple assignment reads both values first, so it's allowed."},
  {"title": "Four-way cycle, layer by layer", "time": "O(n²)", "space": "O(1)",
   "intuition": "each cell belongs to a cycle of four (top → right → bottom → left). Save the top one, then shift the other three along. Do this for every cell in the top edge of each layer.",
   "steps": ["Layers 0…n/2 − 1; first = layer, last = n − 1 − layer.", "For i in first..&lt;last, off = i − first.", "left → top, bottom → left, right → bottom, saved top → right."],
   "note": "Each cell is moved exactly once (no double pass), but the indices take care.",
   "code": """func rotate(_ matrix: inout [[Int]]) {
    let n = matrix.count
    for layer in 0..<(n / 2) {
        let first = layer, last = n - 1 - layer
        for i in first..<last {
            let off = i - first
            let top = matrix[first][i]
            // left → top, bottom → left, right → bottom
            matrix[first][i] = matrix[last - off][first]
            matrix[last - off][first] = matrix[last][last - off]
            matrix[last][last - off] = matrix[i][last]
            matrix[i][last] = top  // saved top → right
        }
    }
}"""},
 ],
 "dry": {"intro": "3 × 3, values 1…9 · approach 2",
  "headers": ["Step", "Grid"],
  "rows": [["Start","[1 2 3] [4 5 6] [7 8 9]"],["Swap (0,1)↔(1,0), (0,2)↔(2,0), (1,2)↔(2,1)","[1 4 7] [2 5 8] [3 6 9]"],["Reverse each row","[7 4 1] [8 5 2] [9 6 3] ✓"]],
  "hit": 2, "mono": [1], "note": "Only the three pairs above the diagonal are swapped; the diagonal stays put."},
 "side": [["Copy", "O(n²)", "O(n²)", "Not in place"],
          ["Transpose + reverse", "O(n²)", "O(1)", "Default answer"],
          ["Four-way cycle", "O(n²)", "O(1)", "One move per cell"]],
 "trigger": "Rotate a square grid in place → <b>transpose + reverse rows</b> (clockwise) or <b>reverse rows + transpose</b> (counter-clockwise).",
 "edges": "n = 1 · n = 2 · odd n (centre fixed) · rotating 180° = reverse rows and each row.",
 "related": "#867 Transpose Matrix · #1886 Determine Whether Matrix Can Be Obtained by Rotation · #189 Rotate Array",
 "recall": "Swap (i, j) with (j, i) for j &gt; i, then reverse each row. O(n²), O(1).",
}

SET_ZEROES = {
 "id": "set-matrix-zeroes", "lc": 73, "title": "Set Matrix Zeroes", "diff": "Medium",
 "tags": ["Matrix", "In place", "Marker row"], "tech": "Row 0 and column 0 hold the marks",
 "problem": ["If a cell is 0, set its entire row and column to 0. Do it in place.",
             "The catch: zeroes you write must not trigger more zeroing. Only zeroes that were in the <i>original</i> grid count."],
 "bullets": ["1 ≤ m, n ≤ 200.", "Follow-up: O(1) extra space."],
 "example": "[[0, 1, 2, 0],\n [3, 4, 5, 2],\n [1, 3, 1, 5]]\n→ [[0, 0, 0, 0],\n   [0, 4, 5, 0],\n   [0, 3, 1, 0]]",
 "example_note": "Zeroes at (0, 0) and (0, 3) clear row 0 and columns 0 and 3.",
 "approaches": [
  {"title": "Copy, then clear from the original", "time": "O(m·n·(m + n))", "space": "O(m·n)",
   "intuition": "read zeroes from an untouched copy so newly written zeroes can't spread.",
   "steps": ["original = matrix.", "For each original zero, clear its row and column in matrix."],
   "note": "A grid full of zeroes clears each line many times over.",
   "code": """func setZeroes(_ matrix: inout [[Int]]) {
    let original = matrix
    let m = matrix.count, n = matrix[0].count
    for r in 0..<m {
        for c in 0..<n where original[r][c] == 0 {
            for k in 0..<n { matrix[r][k] = 0 }
            for k in 0..<m { matrix[k][c] = 0 }
        }
    }
}"""},
  {"title": "Row flags and column flags", "time": "O(m·n)", "space": "O(m + n)",
   "intuition": "you only need to know which rows and which columns had a zero, not where exactly.",
   "steps": ["Pass 1: mark zeroRow[r] and zeroCol[c].", "Pass 2: zero any cell whose row or column is marked."],
   "note": "Two passes and m + n Bools; the usual interview answer before the follow-up.",
   "code": """func setZeroes(_ matrix: inout [[Int]]) {
    let m = matrix.count, n = matrix[0].count
    var zeroRow = [Bool](repeating: false, count: m)
    var zeroCol = [Bool](repeating: false, count: n)
    for r in 0..<m {
        for c in 0..<n where matrix[r][c] == 0 {
            zeroRow[r] = true; zeroCol[c] = true
        }
    }
    for r in 0..<m {
        for c in 0..<n where zeroRow[r] || zeroCol[c] {
            matrix[r][c] = 0
        }
    }
}"""},
  {"title": "Use row 0 and column 0 as the flags", "time": "O(m·n)", "space": "O(1)",
   "intuition": "the first row and first column can store the flags for the rest of the grid. Their own zeroes are remembered in two Bools first, and they are cleared last so the flags survive while being read.",
   "steps": ["firstRowZero, firstColZero = does row 0 / column 0 hold a 0?", "Inner zero at (r, c) → matrix[r][0] = 0, matrix[0][c] = 0.", "Inner cells: zero if their row or column flag is 0.", "Finally clear row 0 / column 0 if their Bool says so."],
   "note": "The order matters: clear row 0 and column 0 too early and every flag reads as set.",
   "code": """func setZeroes(_ matrix: inout [[Int]]) {
    let m = matrix.count, n = matrix[0].count
    let firstRowZero = matrix[0].contains(0)
    let firstColZero = matrix.contains { $0[0] == 0 }
    for r in 1..<m {
        for c in 1..<n where matrix[r][c] == 0 {
            matrix[r][0] = 0; matrix[0][c] = 0  // flags
        }
    }
    for r in 1..<m {
        let rowFlag = matrix[r][0] == 0
        for c in 1..<n where rowFlag || matrix[0][c] == 0 {
            matrix[r][c] = 0
        }
    }
    if firstRowZero { for c in 0..<n { matrix[0][c] = 0 } }
    if firstColZero { for r in 0..<m { matrix[r][0] = 0 } }
}"""},
 ],
 "dry": {"intro": "the example grid · approach 3",
  "headers": ["Step", "What happens"],
  "rows": [["Bools","firstRowZero = true, firstColZero = true"],["Mark inner zeroes","none in rows 1…2, cols 1…3"],["Inner cells","column 3's flag (row 0) is 0 → (1, 3), (2, 3) = 0"],["Row 0","firstRowZero → whole row 0 = 0"],["Column 0","firstColZero → whole column 0 = 0 ✓"]],
  "hit": 4, "mono": [], "note": "Result: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]."},
 "side": [["Copy", "O(mn(m + n))", "O(m·n)", "Opening answer"],
          ["Row + col flags", "O(m·n)", "O(m + n)", "Clear and fast"],
          ["Row 0 / col 0 flags", "O(m·n)", "O(1)", "Follow-up answer"]],
 "trigger": "\"In place, O(1) space\" with per-row or per-column state → <b>store the flags in row 0 / column 0</b>, and save their own state first.",
 "edges": "1 × 1 · single row or column · zero at (0, 0) · no zeroes.",
 "related": "#289 Game of Life · #2482 Difference Between Ones and Zeros in Row and Column",
 "recall": "Remember row 0 / col 0 in two Bools; mark inner zeroes in row 0 / col 0; clear inner cells; clear row 0 / col 0 last. O(1) extra.",
}

GAME_OF_LIFE = {
 "id": "game-of-life", "lc": 289, "title": "Game of Life", "diff": "Medium",
 "tags": ["Matrix", "In place", "Bit encoding"], "tech": "Bit 0 = now, bit 1 = next",
 "problem": ["Each cell is live (1) or dead (0). Update the board to the next generation <b>in place</b>, with all cells changing at the same time:",
             "A live cell with 2 or 3 live neighbours lives on; with fewer it dies of loneliness, with more it dies of overcrowding. A dead cell with exactly 3 live neighbours comes alive."],
 "bullets": ["1 ≤ m, n ≤ 25.", "Neighbours are the 8 surrounding cells.", "Follow-up: what if the board is infinite?"],
 "example": "[[0, 1, 0],\n [0, 0, 1],\n [1, 1, 1],\n [0, 0, 0]]\n→ [[0, 0, 0],\n   [1, 0, 1],\n   [0, 1, 1],\n   [0, 1, 0]]",
 "example_note": "Every cell counts neighbours from the old board, which is what makes in-place tricky.",
 "approaches": [
  {"title": "Count from a copy", "time": "O(m·n)", "space": "O(m·n)",
   "intuition": "keep an untouched copy of the board; count neighbours there and write the next state into the board.",
   "steps": ["old = board.", "live = sum of the 3 × 3 block in old, minus the cell itself.", "Apply the rules."],
   "note": "Always correct; costs a second board.",
   "code": """func gameOfLife(_ board: inout [[Int]]) {
    let old = board, m = old.count, n = old[0].count
    for r in 0..<m {
        for c in 0..<n {
            var live = -old[r][c]  // 3 × 3 sum includes it
            for i in max(0, r - 1)...min(m - 1, r + 1) {
                for j in max(0, c - 1)...min(n - 1, c + 1) {
                    live += old[i][j]
                }
            }
            let on = old[r][c] == 1
            board[r][c] = live == 3 || (on && live == 2) ? 1 : 0
        }
    }
}"""},
  {"title": "Two states in one Int", "time": "O(m·n)", "space": "O(1)",
   "intuition": "each cell only needs one bit, so keep the current state in bit 0 and write the next state into bit 1. Neighbours read <code>& 1</code>, which ignores bit 1. A final pass shifts right by one.",
   "steps": ["Count live neighbours with <code>board[i][j] & 1</code>.", "Next is alive → <code>board[r][c] |= 2</code>.", "Afterwards <code>board[r][c] >>= 1</code> everywhere."],
   "note": "Same idea as markers like −1 / 2 (\"was live\" / \"was dead\"), but with plain bit operations.",
   "code": """func gameOfLife(_ board: inout [[Int]]) {
    let m = board.count, n = board[0].count
    for r in 0..<m {
        for c in 0..<n {
            var live = 0
            for i in max(0, r - 1)...min(m - 1, r + 1) {
                for j in max(0, c - 1)...min(n - 1, c + 1)
                where (i, j) != (r, c) {
                    live += board[i][j] & 1  // bit 0 = now
                }
            }
            let on = board[r][c] & 1 == 1
            if live == 3 || (on && live == 2) {
                board[r][c] |= 2  // bit 1 = next
            }
        }
    }
    for r in 0..<m { for c in 0..<n { board[r][c] >>= 1 } }
}""",
   "why": "<b>Infinite board:</b> keep a <code>Set</code> of live cells and count neighbours in a dictionary. <b>Swift note:</b> <code>&amp;</code> binds tighter than <code>==</code>, so <code>x &amp; 1 == 1</code> means <code>(x &amp; 1) == 1</code>."},
 ],
 "dry": {"intro": "the example board · approach 2 (first pass, selected cells)",
  "headers": ["Cell", "Now", "Live nbrs (& 1)", "Value after pass 1"],
  "rows": [["(0, 1)","1","1","1 (dies)"],["(1, 0)","0","3","2 (born)"],["(1, 2)","1","3","3 (lives)"],["(2, 1)","1","3 · (1, 0) reads 2 & 1 = 0","3 (lives)"],["(3, 1)","0","3","2 (born)"],["Pass 2","","",">>= 1 → [[0,0,0],[1,0,1],[0,1,1],[0,1,0]] ✓"]],
  "hit": 3, "mono": [1, 2, 3]},
 "side": [["Copy", "O(m·n)", "O(m·n)", "Simplest"],
          ["Bit encoding", "O(m·n)", "O(1)", "In-place answer"]],
 "trigger": "\"Update all cells at once, in place\" → keep the <b>old state in bit 0 and the new state in bit 1</b>, then shift.",
 "edges": "1 × 1 · edges and corners (fewer neighbours) · all dead.",
 "related": "#73 Set Matrix Zeroes · #723 Candy Crush · #2061 Number of Spaces Cleaning Robot Cleaned",
 "recall": "Count neighbours with & 1; alive next → |= 2; finish with >>= 1. O(m·n), O(1).",
}

CANDY_CRUSH = {
 "id": "candy-crush", "lc": 723, "title": "Candy Crush", "diff": "Medium",
 "tags": ["Matrix", "Simulation", "Gravity"], "tech": "Mark negative, then drop",
 "problem": ["A board of candies (positive ints; 0 = empty). Repeat until stable: crush every run of 3+ equal candies in a row or column (all at once), then let candies fall down to fill the gaps. Return the stable board.",
             "Runs can cross (an L or T shape crushes all its cells). A drop can create new runs, hence the repetition."],
 "bullets": ["3 ≤ m, n ≤ 50; 1 ≤ board[i][j] ≤ 2000.", "LeetCode Premium problem."],
 "example": "[[1, 1, 1, 2],\n [3, 2, 2, 2],\n [3, 4, 5, 6]]\n→ [[0, 0, 0, 0],\n   [3, 0, 0, 2],\n   [3, 4, 5, 6]]",
 "example_note": "Row 0's three 1s and row 1's three 2s crush together; the 3 and the 2 above the gaps fall.",
 "approaches": [
  {"title": "Collect crush cells in a Set, rebuild columns", "time": "O((m·n)²)", "space": "O(m·n)",
   "intuition": "first find every cell to crush (into a Set, so crossing runs are fine), then zero them, then rebuild each column with its non-zero candies at the bottom.",
   "steps": ["Scan rows and columns for 3 equal non-zero cells; insert r · n + c.", "Empty Set → return.", "Zero them; per column, pad zeros above the survivors."],
   "note": "Each round is O(m·n); there can be up to O(m·n) rounds. The Set and column copies cost memory.",
   "code": """func candyCrush(_ board: [[Int]]) -> [[Int]] {
    var b = board
    let m = b.count, n = b[0].count
    while true {
        var crush = Set<Int>()  // key r * n + c
        for r in 0..<m {
            for c in 0..<(n - 2) {
                let v = b[r][c]
                if v != 0 && b[r][c + 1] == v
                    && b[r][c + 2] == v {
                    for k in 0...2 { crush.insert(r*n + c+k) }
                }
            }
        }
        for c in 0..<n {
            for r in 0..<(m - 2) {
                let v = b[r][c]
                if v != 0 && b[r + 1][c] == v
                    && b[r + 2][c] == v {
                    for k in 0...2 { crush.insert((r+k)*n + c) }
                }
            }
        }
        if crush.isEmpty { return b }
        for k in crush { b[k / n][k % n] = 0 }
        for c in 0..<n {  // gravity: survivors to the bottom
            let col = (0..<m).map { b[$0][c] }.filter { $0 > 0 }
            let pad = [Int](repeating: 0, count: m - col.count)
            let full = pad + col
            for r in 0..<m { b[r][c] = full[r] }
        }
    }
}"""},
  {"title": "Mark with a minus sign, drop with a write pointer", "time": "O((m·n)²)", "space": "O(1) extra",
   "intuition": "mark a crushed cell by making it negative: abs() still reveals its candy, so runs that cross are still found. Then drop each column with a write pointer from the bottom that keeps only positive values.",
   "steps": ["Compare abs values; mark a run of 3 as −v.", "Nothing marked → stable, return.", "Each column: copy positives down from the bottom, fill the rest with 0."],
   "note": "Same rounds as before, but no Set and no column copies: everything happens in the board.",
   "code": """func candyCrush(_ board: [[Int]]) -> [[Int]] {
    var b = board
    let m = b.count, n = b[0].count
    while true {
        var found = false
        for r in 0..<m {
            for c in 0..<(n - 2) {
                let v = abs(b[r][c])
                if v != 0 && abs(b[r][c + 1]) == v
                    && abs(b[r][c + 2]) == v {
                    for k in 0..<3 { b[r][c + k] = -v }
                    found = true
                }
            }
        }
        for c in 0..<n {
            for r in 0..<(m - 2) {
                let v = abs(b[r][c])
                if v != 0 && abs(b[r + 1][c]) == v
                    && abs(b[r + 2][c]) == v {
                    for k in 0..<3 { b[r + k][c] = -v }
                    found = true
                }
            }
        }
        if !found { return b }
        for c in 0..<n {  // gravity with a write pointer
            var w = m - 1
            for r in (0..<m).reversed() where b[r][c] > 0 {
                b[w][c] = b[r][c]; w -= 1
            }
            while w >= 0 { b[w][c] = 0; w -= 1 }
        }
    }
}""",
   "why": "<b>Why the minus sign works:</b> a cell can belong to a row run and a column run. Marking it 0 straight away would hide it from the second scan; −v keeps the candy readable through abs() until the drop."},
 ],
 "dry": {"intro": "the example board · approach 2",
  "headers": ["Phase", "Board"],
  "rows": [["Row scan","row 0: 1 1 1 → −1 −1 −1 · row 1: 2 2 2 (c 1…3) → −2 −2 −2"],["Column scan","no vertical run of 3"],["Drop col 0","3, 3 survive → [0, 3, 3]"],["Drop col 3","2, 6 survive → [0, 2, 6]"],["Round 2","no runs → stable ✓"]],
  "hit": 4, "mono": [], "note": "Result: [[0,0,0,0],[3,0,0,2],[3,4,5,6]]."},
 "side": [["Set + rebuild", "O((m·n)²)", "O(m·n)", "Easy to reason about"],
          ["Negative marks", "O((m·n)²)", "O(1) extra", "Default answer"]],
 "trigger": "\"Simultaneous\" removals that can overlap → <b>mark first (keep the value readable), then apply</b>; gravity → a <b>write pointer from the bottom</b>.",
 "edges": "No crush at all · L/T shapes · runs longer than 3 · chain reactions over many rounds.",
 "related": "#289 Game of Life · #283 Move Zeroes · #1958 Check if Move is Legal",
 "recall": "Mark runs as −v (compare abs), drop positives with a bottom write pointer, repeat until nothing is marked.",
}

TRAVERSAL = [SPIRAL, SPIRAL_II, DIAGONAL]
TRANSFORM = [TRANSPOSE, ROTATE, SET_ZEROES, GAME_OF_LIFE, CANDY_CRUSH]

TOPIC = {
    "num": "11",
    "name": "Matrix",
    "slug": "matrix",
    "lead": "A matrix is an array of rows: <code>grid[r][c]</code>, with m rows and n columns. Two families of problems: <b>traversal orders</b> (spiral, diagonal), driven by four boundaries or by direction rules at the walls, and <b>in-place transformations</b> (transpose, rotate, zero, next generation), which reuse the grid itself as scratch space.",
    "subtopics": [
        {"name": "Matrix Traversal",
         "spot": "return or fill cells in a set order: spiral rings, zigzag diagonals.",
         "move": "keep four boundaries and shrink the side you just walked, or move in a direction and turn at a wall. Cells on one anti-diagonal share r + c.",
         "template": """while true {
    for c in left...right { visit(top, c) }
    top += 1
    if top > bottom { break }
    // right col, bottom row, left col
    // likewise, each followed by a check
}""",
         "ids": [p["id"] for p in TRAVERSAL]},
        {"name": "Matrix Transformation",
         "spot": "change the grid in place: transpose, rotate, clear rows and columns, update every cell at once.",
         "move": "build the change from simple steps (transpose + reverse), or keep the old value readable while writing the new one: spare bits, a minus sign, or row 0 / column 0 as flags.",
         "template": """// rotate 90° clockwise
for i in 0..<n { for j in (i + 1)..<n {
    (m[i][j], m[j][i]) = (m[j][i], m[i][j])
} }
for i in 0..<n { m[i].reverse() }
// all-at-once update: next in bit 1
cell |= next << 1  // later: cell >>= 1""",
         "ids": [p["id"] for p in TRANSFORM]},
    ],
}

PROBLEMS = TRAVERSAL + TRANSFORM
