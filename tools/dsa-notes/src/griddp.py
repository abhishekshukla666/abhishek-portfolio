# Topic 31 · Grid DP (AlgoMaster AM-600; no sub-topics → cheat card). 14 problems.
# Tested in /home/claude/tests/grid_ports.py.

PASCAL = {
 "id": "pascals-triangle", "lc": 118, "title": "Pascal's Triangle", "diff": "Easy",
 "tags": ["Grid DP", "Combinatorics"], "tech": "Each inner entry = sum of the two above it",
 "problem": ["Return the first numRows rows of Pascal's triangle.",
             "Every row starts and ends with 1, and each inner entry is the sum of the two entries above it. Entry k of row i is also the binomial coefficient C(i, k), which can be built left to right with C(i, k) = C(i, k − 1) · (i − k + 1) / k."],
 "bullets": ["1 ≤ numRows ≤ 30."],
 "example": "numRows = 5 →\n[1], [1,1], [1,2,1],\n[1,3,3,1], [1,4,6,4,1]",
 "example_note": "Row 4: 1, 4, 6, 4, 1 = C(4, 0 … 4).",
 "approaches": [
  {"title": "Build from the previous row", "time": "O(n²)", "space": "O(n²) output",
   "intuition": "the DP itself: row i = 1, then prev[j − 1] + prev[j] for the inner entries, then 1.",
   "steps": ["rows = [[1]].", "Row i: inner j in 1 ..&lt; i sums two neighbours above.", "Append 1 at both ends."],
   "note": "The output is the table, so O(n²) space is unavoidable.",
   "code": """func generate(_ numRows: Int) -> [[Int]] {
    var rows = [[1]]
    for i in stride(from: 1, to: numRows, by: 1) {
        let p = rows[i - 1]
        var row = [1]
        for j in 1..<i { row.append(p[j - 1] + p[j]) }
        row.append(1)
        rows.append(row)
    }
    return rows
}"""},
  {"title": "Binomial coefficients directly", "time": "O(n²)", "space": "O(n²) output",
   "intuition": "C(i, k) = C(i, k − 1) · (i − k + 1) / k; the division is always exact.",
   "steps": ["Start each row with 1.", "Multiply then divide for k = 1 … i."],
   "note": "Handy when only one row (#119) is needed.",
   "code": """func generate(_ numRows: Int) -> [[Int]] {
    (0..<numRows).map { i in
        var row = [1]
        for k in stride(from: 1, through: i, by: 1) {
            row.append(row[k - 1] * (i - k + 1) / k)  // exact
        }
        return row
    }
}"""},
 ],
 "dry": {"intro": "numRows = 5 · approach 1",
  "headers": ["i", "Inner sums", "Row"],
  "rows": [["0","","1"],["1","","1 1"],["2","1 + 1","1 2 1"],["3","1 + 2, 2 + 1","1 3 3 1"],["4","1 + 3, 3 + 3, 3 + 1","1 4 6 4 1 ✓"]],
  "hit": 4},
 "side": [["Previous row", "O(n²)", "O(n²)", "Default answer"],
          ["Binomials", "O(n²)", "O(n²)", "Single row"]],
 "trigger": "Each cell is the <b>sum of the cells above</b> → build row by row from the previous one.",
 "edges": "numRows = 1 → [[1]] · row 1 has no inner entries.",
 "related": "#119 Pascal's Triangle II · #62 Unique Paths · #120 Triangle",
 "recall": "row = 1, prev[j − 1] + prev[j], 1.",
}

PATHS = {
 "id": "unique-paths", "lc": 62, "title": "Unique Paths", "diff": "Medium",
 "tags": ["Grid DP", "Combinatorics"], "tech": "paths(r, c) = paths from above + paths from the left",
 "problem": ["A robot at the top-left of an m × n grid moves only right or down. Return how many distinct paths reach the bottom-right.",
             "Every path into a cell comes from the cell above or the cell to its left, so paths(r, c) = paths(r − 1, c) + paths(r, c − 1), with the first row and column all 1. Or count directly: a path is m − 1 downs and n − 1 rights in some order, C(m + n − 2, m − 1)."],
 "bullets": ["1 ≤ m, n ≤ 100; the answer ≤ 2 · 10⁹."],
 "example": "m = 3, n = 7 → 28\nm = 3, n = 2 → 3",
 "example_note": "Second: R↓↓, ↓R↓, ↓↓R.",
 "approaches": [
  {"title": "Memoised recursion", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "f(r, c) = ways to reach (r, c). Edge cells have exactly one way.",
   "steps": ["r == 0 or c == 0 → 1.", "Else f(r − 1, c) + f(r, c − 1), cached."],
   "note": "Without the memo it's exponential.",
   "code": """func uniquePaths(_ m: Int, _ n: Int) -> Int {
    var memo: [Int: Int] = [:]
    func f(_ r: Int, _ c: Int) -> Int {
        if r == 0 || c == 0 { return 1 }  // straight line
        if let v = memo[r * 100 + c] { return v }
        let v = f(r - 1, c) + f(r, c - 1)
        memo[r * 100 + c] = v
        return v
    }
    return f(m - 1, n - 1)
}"""},
  {"title": "One row", "time": "O(m · n)", "space": "O(n)",
   "intuition": "dp[c] before the update is \"from above\"; dp[c − 1] after its update is \"from the left\".",
   "steps": ["dp = all 1s (first row).", "Each later row: dp[c] += dp[c − 1].", "Return dp[n − 1]."],
   "note": "The rolling pattern used across this topic.",
   "code": """func uniquePaths(_ m: Int, _ n: Int) -> Int {
    var dp = [Int](repeating: 1, count: n)  // first row
    for _ in 1..<m {
        for c in 1..<n { dp[c] += dp[c - 1] }  // above + left
    }
    return dp[n - 1]
}"""},
  {"title": "Choose the downs", "time": "O(min(m, n))", "space": "O(1)",
   "intuition": "C(m + n − 2, k) with k = min(m, n) − 1. Multiply and divide step by step so every partial result is an integer.",
   "steps": ["N = m + n − 2.", "r = r · (N − k + i) / i for i = 1 … k."],
   "note": "Each partial product is C(N − k + i, i), so the division is exact.",
   "code": """func uniquePaths(_ m: Int, _ n: Int) -> Int {
    let total = m + n - 2, k = min(m, n) - 1
    var r = 1
    for i in stride(from: 1, through: k, by: 1) {
        r = r * (total - k + i) / i  // C(total − k + i, i)
    }
    return r
}"""},
 ],
 "dry": {"intro": "m = 3, n = 7 · approach 2",
  "headers": ["Row", "dp"],
  "rows": [["0","1 1 1 1 1 1 1"],["1","1 2 3 4 5 6 7"],["2","1 3 6 10 15 21 28 ✓"]],
  "hit": 2},
 "side": [["Memo", "O(mn)", "O(mn)", "From the recursion"],
          ["One row", "O(mn)", "O(n)", "Default answer"],
          ["Combinatorics", "O(min)", "O(1)", "Fastest"]],
 "trigger": "Count <b>right/down paths</b> in a grid → above + left, rolled into one row.",
 "edges": "m = 1 or n = 1 → 1 · the answer can be large: multiply before dividing carefully.",
 "related": "#63 Unique Paths II · #64 Minimum Path Sum · #118 Pascal's Triangle",
 "recall": "dp = 1s; for each row: dp[c] += dp[c − 1].",
}

PATHS2 = {
 "id": "unique-paths-ii", "lc": 63, "title": "Unique Paths II", "diff": "Medium",
 "tags": ["Grid DP", "Obstacles"], "tech": "An obstacle cell has 0 paths",
 "problem": ["Same as Unique Paths, but some cells (value 1) are obstacles that can't be entered. Return the number of right/down paths from top-left to bottom-right.",
             "The recurrence is unchanged except that any obstacle cell gets 0 paths. That also handles the first row and column: once an obstacle appears, everything after it in that row or column is unreachable."],
 "bullets": ["1 ≤ m, n ≤ 100; the answer ≤ 2 · 10⁹."],
 "example": "[[0,0,0],[0,1,0],[0,0,0]] → 2\n[[0,1],[0,0]] → 1",
 "example_note": "First: around the centre obstacle, over or under.",
 "approaches": [
  {"title": "Memoised recursion", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "f(r, c) = 0 off the grid or on an obstacle, 1 at the start, otherwise up + left.",
   "steps": ["Out of range or obstacle → 0.", "(0, 0) → 1.", "f(r − 1, c) + f(r, c − 1), cached."],
   "note": "An obstacle at the start gives 0 automatically.",
   "code": """func uniquePathsWithObstacles(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var memo: [Int: Int] = [:]
    func f(_ r: Int, _ c: Int) -> Int {
        if r < 0 || c < 0 || grid[r][c] == 1 { return 0 }
        if r == 0 && c == 0 { return 1 }
        if let v = memo[r * 100 + c] { return v }
        let v = f(r - 1, c) + f(r, c - 1)
        memo[r * 100 + c] = v
        return v
    }
    return f(m - 1, n - 1)
}"""},
  {"title": "One row with resets", "time": "O(m · n)", "space": "O(n)",
   "intuition": "dp[c] holds paths into column c of the current row; an obstacle zeroes it.",
   "steps": ["dp[0] = 1 before the first row.", "Obstacle → dp[c] = 0; else dp[c] += dp[c − 1] (c &gt; 0).", "Return dp[n − 1]."],
   "note": "dp[0] stays 1 until an obstacle hits column 0.",
   "code": """func uniquePathsWithObstacles(_ grid: [[Int]]) -> Int {
    let n = grid[0].count
    var dp = [Int](repeating: 0, count: n)
    dp[0] = 1
    for row in grid {
        for c in 0..<n {
            if row[c] == 1 { dp[c] = 0 }  // blocked
            else if c > 0 { dp[c] += dp[c - 1] }
        }
    }
    return dp[n - 1]
}"""},
 ],
 "dry": {"intro": "[[0,0,0],[0,1,0],[0,0,0]] · approach 2",
  "headers": ["Row", "Cells", "dp after"],
  "rows": [["0","0 0 0","1 1 1"],["1","0 1 0","1 0 1"],["2","0 0 0","1 1 2 ✓"]],
  "hit": 2},
 "side": [["Memo", "O(mn)", "O(mn)", "From the recursion"],
          ["One row", "O(mn)", "O(n)", "Default answer"]],
 "trigger": "Path counting with <b>blocked cells</b> → same table, blocked cells forced to 0.",
 "edges": "Obstacle at start or end → 0 · single cell · a full blocking row.",
 "related": "#62 Unique Paths · #980 Unique Paths III · #64 Minimum Path Sum",
 "recall": "obstacle → 0; else dp[c] += dp[c − 1].",
}

MIN_PATH = {
 "id": "minimum-path-sum", "lc": 64, "title": "Minimum Path Sum", "diff": "Medium",
 "tags": ["Grid DP", "Minimum cost"], "tech": "cost(r, c) = grid[r][c] + min(above, left)",
 "problem": ["Moving only right or down, find a path from top-left to bottom-right that minimises the sum of the numbers on it (both ends included).",
             "The cheapest way into a cell comes from the cheaper of its two possible predecessors, plus the cell's own value. The first row and column have only one predecessor each."],
 "bullets": ["1 ≤ m, n ≤ 200; 0 ≤ grid[i][j] ≤ 200."],
 "example": "[[1,3,1],[1,5,1],[4,2,1]] → 7\n[[1,2,3],[4,5,6]] → 12",
 "example_note": "First: 1 → 3 → 1 → 1 → 1.",
 "approaches": [
  {"title": "Memoised recursion", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "f(r, c) = cheapest sum ending at (r, c).",
   "steps": ["f(0, 0) = grid[0][0].", "min of the existing predecessors + grid[r][c].", "Cache."],
   "note": "Depth up to m + n.",
   "code": """func minPathSum(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var memo: [Int: Int] = [:]
    func f(_ r: Int, _ c: Int) -> Int {
        if r == 0 && c == 0 { return grid[0][0] }
        if let v = memo[r * 200 + c] { return v }
        var best = Int.max
        if r > 0 { best = min(best, f(r - 1, c)) }
        if c > 0 { best = min(best, f(r, c - 1)) }
        memo[r * 200 + c] = best + grid[r][c]
        return best + grid[r][c]
    }
    return f(m - 1, n - 1)
}"""},
  {"title": "One row", "time": "O(m · n)", "space": "O(n)",
   "intuition": "dp[c] = cheapest sum into column c of the current row. Start with dp[0] = 0 and the rest +∞ so the first row only flows left to right.",
   "steps": ["dp[0] += row[0].", "dp[c] = min(dp[c], dp[c − 1]) + row[c].", "Return dp[n − 1]."],
   "note": "Overwriting the grid in place also works if allowed.",
   "code": """func minPathSum(_ grid: [[Int]]) -> Int {
    let n = grid[0].count
    var dp = [Int](repeating: Int.max / 2, count: n)
    dp[0] = 0  // nothing above the first row
    for row in grid {
        dp[0] += row[0]
        for c in 1..<n { dp[c] = min(dp[c], dp[c - 1]) + row[c] }
    }
    return dp[n - 1]
}"""},
 ],
 "dry": {"intro": "[[1,3,1],[1,5,1],[4,2,1]] · approach 2",
  "headers": ["Row", "Values", "dp after"],
  "rows": [["0","1 3 1","1 4 5"],["1","1 5 1","2 7 6"],["2","4 2 1","6 8 7 ✓"]],
  "hit": 2},
 "side": [["Memo", "O(mn)", "O(mn)", "From the recursion"],
          ["One row", "O(mn)", "O(n)", "Default answer"]],
 "trigger": "Cheapest <b>right/down</b> path → own value + min(above, left).",
 "edges": "Single row or column → plain sum · zeros · n = 1 (the inner loop is empty).",
 "related": "#62 Unique Paths · #120 Triangle · #174 Dungeon Game",
 "recall": "dp[c] = min(dp[c], dp[c − 1]) + row[c].",
}

TRIANGLE = {
 "id": "triangle", "lc": 120, "title": "Triangle", "diff": "Medium",
 "tags": ["Grid DP", "Bottom-up"], "tech": "From the bottom: dp[j] = t[i][j] + min(dp[j], dp[j + 1])",
 "problem": ["Return the minimum path sum from the top of a triangle to the bottom, where from index j you move to index j or j + 1 on the next row.",
             "Top-down, the edges of each row have only one parent and need special cases. Bottom-up is cleaner: start with the last row and fold each row into the one above, each entry taking the cheaper of its two children. The top cell is the answer."],
 "bullets": ["1 ≤ rows ≤ 200; −10⁴ ≤ values ≤ 10⁴. Follow-up: O(n) extra space."],
 "example": "[[2],[3,4],[6,5,7],[4,1,8,3]] → 11\n[[-10]] → -10",
 "example_note": "2 → 3 → 5 → 1.",
 "approaches": [
  {"title": "Top-down rows", "time": "O(n²)", "space": "O(n)",
   "intuition": "dp[j] for row i = t[i][j] + min of the parents j − 1 and j that exist. The answer is the minimum of the last row.",
   "steps": ["dp = [t[0][0]].", "New row: edges use their single parent.", "Return min(dp)."],
   "note": "Works, but needs edge handling and a final min.",
   "code": """func minimumTotal(_ triangle: [[Int]]) -> Int {
    var dp = [triangle[0][0]]
    for i in stride(from: 1, to: triangle.count, by: 1) {
        var next = [Int](repeating: 0, count: i + 1)
        for j in 0...i {
            let left = j > 0 ? dp[j - 1] : Int.max  // parents
            let right = j < i ? dp[j] : Int.max
            next[j] = triangle[i][j] + min(left, right)
        }
        dp = next
    }
    return dp.min()!
}"""},
  {"title": "Bottom-up in one array", "time": "O(n²)", "space": "O(n)",
   "intuition": "dp starts as the last row. For each row above, dp[j] = t[i][j] + min(dp[j], dp[j + 1]); dp[j + 1] isn't overwritten yet when it's read.",
   "steps": ["dp = last row.", "Rows from second-to-last up to 0.", "Return dp[0]."],
   "note": "No edge cases and no final min.",
   "code": """func minimumTotal(_ triangle: [[Int]]) -> Int {
    var dp = triangle.last!
    for i in stride(from: triangle.count - 2, through: 0, by: -1) {
        for j in 0...i {
            dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])  // children
        }
    }
    return dp[0]
}"""},
 ],
 "dry": {"intro": "[[2],[3,4],[6,5,7],[4,1,8,3]] · approach 2",
  "headers": ["Row i", "Values", "dp after"],
  "rows": [["start","4 1 8 3","4 1 8 3"],["2","6 5 7","7 6 10"],["1","3 4","9 10"],["0","2","11 ✓"]],
  "hit": 3},
 "side": [["Top-down", "O(n²)", "O(n)", "Natural direction"],
          ["Bottom-up", "O(n²)", "O(n)", "Default answer"]],
 "trigger": "Paths in a <b>triangle</b> (or any shape that narrows) → go bottom-up so every cell has two children.",
 "edges": "One row · negative values · wide last row.",
 "related": "#64 Minimum Path Sum · #931 Minimum Falling Path Sum · #118 Pascal's Triangle",
 "recall": "dp = last row; dp[j] = t[i][j] + min(dp[j], dp[j + 1]) upward.",
}

FALLING = {
 "id": "minimum-falling-path-sum", "lc": 931, "title": "Minimum Falling Path Sum", "diff": "Medium",
 "tags": ["Grid DP", "Rolling rows"], "tech": "dp[c] = a[r][c] + min of three cells above",
 "problem": ["In an n × n matrix, a falling path starts in any cell of the first row and moves to the row below, at the same column or one column left or right. Return the minimum sum of a falling path.",
             "Each cell is reached from up to three cells in the row above. Keep the best sums for the previous row and build the next one; the answer is the minimum of the last row."],
 "bullets": ["1 ≤ n ≤ 100; −100 ≤ values ≤ 100."],
 "example": "[[2,1,3],[6,5,4],[7,8,9]] → 13\n[[-19,57],[-40,-5]] → -59",
 "example_note": "First: 1 → 5 → 7 or 1 → 4 → 8.",
 "approaches": [
  {"title": "Memoised recursion downward", "time": "O(n²)", "space": "O(n²)",
   "intuition": "f(r, c) = cheapest fall starting at (r, c) = a[r][c] + min of the three cells below.",
   "steps": ["Off the grid → +∞.", "Last row → its value.", "Answer = min over starting columns."],
   "note": "Each state is computed once.",
   "code": """func minFallingPathSum(_ matrix: [[Int]]) -> Int {
    let n = matrix.count
    var memo: [Int: Int] = [:]
    func f(_ r: Int, _ c: Int) -> Int {
        if c < 0 || c >= n { return Int.max / 2 }
        if r == n - 1 { return matrix[r][c] }
        if let v = memo[r * n + c] { return v }
        let v = matrix[r][c]
            + min(f(r + 1, c - 1), f(r + 1, c), f(r + 1, c + 1))
        memo[r * n + c] = v
        return v
    }
    return (0..<n).map { f(0, $0) }.min()!
}"""},
  {"title": "Roll the previous row", "time": "O(n²)", "space": "O(n)",
   "intuition": "dp = first row. Each new row: value + min of the clamped window dp[c − 1 … c + 1].",
   "steps": ["Window = max(0, c − 1) … min(n − 1, c + 1).", "Build the new row from the old.", "Return min(dp)."],
   "note": "A new array per row avoids reading updated values.",
   "code": """func minFallingPathSum(_ matrix: [[Int]]) -> Int {
    let n = matrix.count
    var dp = matrix[0]
    for r in 1..<n {
        dp = (0..<n).map { c in
            matrix[r][c] + dp[max(0, c - 1)...min(n - 1, c + 1)].min()!
        }
    }
    return dp.min()!
}"""},
 ],
 "dry": {"intro": "[[2,1,3],[6,5,4],[7,8,9]] · approach 2",
  "headers": ["Row", "Values", "dp after"],
  "rows": [["0","2 1 3","2 1 3"],["1","6 5 4","7 6 5"],["2","7 8 9","13 13 14 → 13 ✓"]],
  "hit": 2},
 "side": [["Memo", "O(n²)", "O(n²)", "From the recursion"],
          ["Rolling row", "O(n²)", "O(n)", "Default answer"]],
 "trigger": "Move down choosing among <b>nearby columns</b> → row-to-row DP over a small window.",
 "edges": "n = 1 · negative values · edge columns have two parents.",
 "related": "#120 Triangle · #1289 Minimum Falling Path Sum II · #1937 Maximum Number of Points with Cost",
 "recall": "dp[c] = a[r][c] + min(dp[c − 1 … c + 1]); answer min(dp).",
}

MAX_SQUARE = {
 "id": "maximal-square", "lc": 221, "title": "Maximal Square", "diff": "Medium",
 "tags": ["Grid DP", "Squares"], "tech": "side(r, c) = 1 + min(up, left, up-left)",
 "problem": ["Given a binary matrix of \"0\"s and \"1\"s, return the area of the largest square containing only 1s.",
             "Let dp[r][c] be the side of the largest all-1 square whose bottom-right corner is (r, c). It can only be as big as the smallest of the squares ending above, to the left and diagonally, plus one. Any 0 in those three would cut it."],
 "bullets": ["1 ≤ m, n ≤ 300; entries are \"0\" or \"1\"."],
 "example": "[[1,0,1,0,0],[1,0,1,1,1],\n [1,1,1,1,1],[1,0,0,1,0]] → 4\n[[0,1],[1,0]] → 1",
 "example_note": "First: a 2 × 2 block in rows 1–2, columns 3–4.",
 "approaches": [
  {"title": "Grow a square from each corner", "time": "O(m · n · k²)", "space": "O(1)",
   "intuition": "from each top-left 1, try sides 1, 2, … while the new bottom row and right column are all 1s.",
   "steps": ["For each cell with a 1.", "Grow k while the next row/column stays inside and all 1.", "Track the largest k."],
   "note": "Checking only the new border keeps each step O(k).",
   "code": """func maximalSquare(_ matrix: [[Character]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    var best = 0
    for r in 0..<m {
        for c in 0..<n where matrix[r][c] == "1" {
            var k = 1
            while r + k < m && c + k < n,
                  (0...k).allSatisfy({ matrix[r + k][c + $0] == "1"
                                    && matrix[r + $0][c + k] == "1" }) {
                k += 1  // new border is all 1s
            }
            best = max(best, k)
        }
    }
    return best * best
}"""},
  {"title": "2-D table of sides", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "dp has an extra zero row and column so the three neighbours always exist.",
   "steps": ["matrix[r − 1][c − 1] == 1 → dp[r][c] = 1 + min(three).", "Track the largest side.", "Return side²."],
   "note": "The same table counts squares in #1277.",
   "code": """func maximalSquare(_ matrix: [[Character]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    let row = [Int](repeating: 0, count: n + 1)
    var dp = [[Int]](repeating: row, count: m + 1), best = 0
    for r in 1...m {
        for c in 1...n where matrix[r - 1][c - 1] == "1" {
            dp[r][c] = 1 + min(dp[r - 1][c], dp[r][c - 1],
                               dp[r - 1][c - 1])
            best = max(best, dp[r][c])
        }
    }
    return best * best
}"""},
  {"title": "One row + diagonal", "time": "O(m · n)", "space": "O(n)",
   "intuition": "the same three neighbours: up = old dp[c], left = new dp[c − 1], diagonal saved before overwriting.",
   "steps": ["diag = 0 at each row start.", "dp[c] = 1 + min(up, left, diag) on a 1, else 0.", "diag = up."],
   "note": "Zeros must be written explicitly here (the row is reused).",
   "code": """func maximalSquare(_ matrix: [[Character]]) -> Int {
    let n = matrix[0].count
    var dp = [Int](repeating: 0, count: n + 1), best = 0
    for line in matrix {
        var diag = 0
        for c in 1...n {
            let up = dp[c]
            dp[c] = line[c - 1] == "1" ? 1 + min(up, dp[c - 1], diag) : 0
            best = max(best, dp[c])
            diag = up
        }
    }
    return best * best
}"""},
 ],
 "dry": {"intro": "the 4 × 5 example · approach 2 (dp sides)",
  "headers": ["Row", "c0", "c1", "c2", "c3", "c4"],
  "rows": [["0","1","0","1","0","0"],["1","1","0","1","1","1"],["2","1","1","1","2","2"],["3","1","0","0","1","0"]],
  "hit": 2,
  "note": "Largest side 2 → area 4 ✓."},
 "side": [["Grow squares", "O(mn·k²)", "O(1)", "Brute force"],
          ["2-D table", "O(mn)", "O(mn)", "Easy to trace"],
          ["One row", "O(mn)", "O(n)", "Default answer"]],
 "trigger": "Largest <b>all-1 square</b> → side at bottom-right = 1 + min(up, left, diagonal).",
 "edges": "No 1s → 0 · single cell · a full grid.",
 "related": "#1277 Count Square Submatrices with All Ones · #85 Maximal Rectangle · #64 Minimum Path Sum",
 "recall": "dp = 1 + min(up, left, diag) on a 1; area = best².",
}

COUNT_SQUARES = {
 "id": "count-square-submatrices", "lc": 1277, "title": "Count Square Submatrices with All Ones", "diff": "Medium",
 "tags": ["Grid DP", "Squares"], "tech": "A side-k corner contributes k squares",
 "problem": ["Return how many square submatrices of a 0/1 matrix contain only 1s.",
             "If the largest all-1 square with bottom-right corner (r, c) has side k, then the squares of sides 1 … k ending there are all valid: exactly k of them. So the answer is the sum of the Maximal Square table."],
 "bullets": ["1 ≤ m, n ≤ 300; entries 0 or 1."],
 "example": "[[0,1,1,1],[1,1,1,1],[0,1,1,1]] → 15\n[[1,0,1],[1,1,0],[1,1,0]] → 7",
 "example_note": "First: 10 of side 1, 4 of side 2, 1 of side 3.",
 "approaches": [
  {"title": "Count from every top-left corner", "time": "O(m · n · k²)", "space": "O(1)",
   "intuition": "for each 1, grow the square while the new border stays all 1s, counting each size.",
   "steps": ["count += 1 for the 1 × 1 square.", "Each successful growth adds one more.", "Sum over all corners."],
   "note": "Same growth loop as Maximal Square.",
   "code": """func countSquares(_ matrix: [[Int]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    var count = 0
    for r in 0..<m {
        for c in 0..<n where matrix[r][c] == 1 {
            var k = 1
            count += 1
            while r + k < m && c + k < n,
                  (0...k).allSatisfy({ matrix[r + k][c + $0] == 1
                                    && matrix[r + $0][c + k] == 1 }) {
                k += 1
                count += 1  // one more size from this corner
            }
        }
    }
    return count
}"""},
  {"title": "Side table, summed", "time": "O(m · n)", "space": "O(1) extra",
   "intuition": "reuse the matrix as the table: a 1 that isn't on the first row or column becomes 1 + min(up, left, diag). Add every value.",
   "steps": ["Skip zeros and border cells (they stay 0/1).", "Update in place.", "Sum all cells."],
   "note": "In-place works because each cell reads only already-final neighbours.",
   "code": """func countSquares(_ matrix: [[Int]]) -> Int {
    var a = matrix, total = 0
    for r in a.indices {
        for c in a[r].indices {
            if a[r][c] == 1 && r > 0 && c > 0 {
                a[r][c] = 1 + min(a[r - 1][c], a[r][c - 1],
                                  a[r - 1][c - 1])
            }
            total += a[r][c]  // squares ending here
        }
    }
    return total
}"""},
 ],
 "dry": {"intro": "[[0,1,1,1],[1,1,1,1],[0,1,1,1]] · approach 2",
  "headers": ["Row", "Sides after", "Row sum"],
  "rows": [["0","0 1 1 1","3"],["1","1 1 2 2","6"],["2","0 1 2 3","6"],["","","15 ✓"]],
  "hit": 3},
 "side": [["Grow and count", "O(mn·k²)", "O(1)", "Brute force"],
          ["Side table sum", "O(mn)", "O(1)", "Default answer"]],
 "trigger": "<b>Count</b> all-1 squares → the Maximal Square table; each value k adds k squares.",
 "edges": "All zeros → 0 · single row → number of 1s · full matrix.",
 "related": "#221 Maximal Square · #1504 Count Submatrices With All Ones · #1139 Largest 1-Bordered Square",
 "recall": "a = 1 + min(up, left, diag) on 1s; sum all a.",
}

PAINT_HOUSE = {
 "id": "paint-house", "lc": 256, "title": "Paint House", "diff": "Medium",
 "tags": ["DP over rows", "Three states"], "tech": "Best total ending in each colour",
 "problem": ["costs[i][k] is the cost to paint house i colour k (red, blue, green). Adjacent houses must differ. Return the minimum total cost.",
             "Treat costs as an n × 3 grid where each step moves down to a different column. Keep the best total for each colour of the previous house: painting house i red costs its red price plus the cheaper of the other two colours before it."],
 "bullets": ["1 ≤ n ≤ 100; 1 ≤ costs[i][k] ≤ 20."],
 "example": "[[17,2,17],[16,16,5],[14,3,19]] → 10\n[[7,6,2]] → 2",
 "example_note": "First: blue 2, green 5, blue 3.",
 "approaches": [
  {"title": "Memo on (house, last colour)", "time": "O(n · 9)", "space": "O(n · 3)",
   "intuition": "f(i, last) = cheapest way to paint houses i… when house i − 1 had colour last.",
   "steps": ["Past the end → 0.", "Try each colour ≠ last.", "Cache on (i, last)."],
   "note": "last = 3 means no previous house.",
   "code": """func minCost(_ costs: [[Int]]) -> Int {
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ last: Int) -> Int {  // last = 3: none
        if i == costs.count { return 0 }
        if let v = memo[i * 4 + last] { return v }
        let v = (0..<3).filter { $0 != last }
            .map { costs[i][$0] + f(i + 1, $0) }.min()!
        memo[i * 4 + last] = v
        return v
    }
    return f(0, 3)
}"""},
  {"title": "Three rolling totals", "time": "O(n)", "space": "O(1)",
   "intuition": "r, b, g = best total if the current house is red, blue, green. Each update uses the other two from before.",
   "steps": ["Start at 0, 0, 0.", "(r, b, g) = (x + min(b, g), y + min(r, g), z + min(r, b)).", "Return min of the three."],
   "note": "The tuple assignment reads all old values first.",
   "code": """func minCost(_ costs: [[Int]]) -> Int {
    var r = 0, b = 0, g = 0  // best total ending in each colour
    for c in costs {
        (r, b, g) = (c[0] + min(b, g), c[1] + min(r, g),
                     c[2] + min(r, b))
    }
    return min(r, b, g)
}"""},
 ],
 "dry": {"intro": "[[17,2,17],[16,16,5],[14,3,19]] · approach 2",
  "headers": ["House", "r", "b", "g"],
  "rows": [["0","17","2","17"],["1","16 + 2 = 18","16 + 17 = 33","5 + 2 = 7"],["2","14 + 7 = 21","3 + 7 = 10","19 + 18 = 37"],["","","min = 10 ✓",""]],
  "hit": 3},
 "side": [["Memo", "O(9n)", "O(3n)", "From the recursion"],
          ["Three totals", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Sequence of choices where <b>neighbours must differ</b> → best total per choice, rolled forward.",
 "edges": "One house → cheapest colour · equal costs · n = 100.",
 "related": "#265 Paint House II · #1411 Ways to Paint N × 3 Grid · #198 House Robber",
 "recall": "(r, b, g) = (x + min(b, g), y + min(r, g), z + min(r, b)).",
}

POINTS_COST = {
 "id": "max-points-with-cost", "lc": 1937, "title": "Maximum Number of Points with Cost", "diff": "Medium",
 "tags": ["Grid DP", "Prefix max sweeps"], "tech": "max over k of dp[k] − |k − c| via left and right sweeps",
 "problem": ["Pick one cell per row of an m × n points matrix. You gain the cell values, but lose |c₁ − c₂| for the columns picked in each pair of adjacent rows. Return the maximum score.",
             "dp[c] = best score with the current row's pick at column c = points[r][c] + max over k of (prev[k] − |k − c|). Done naively that's O(n²) per row. Split the max by side: from the left it's max(prev[k] + k) − c, from the right max(prev[k] − k) + c, both running maxima, so two sweeps give O(n) per row."],
 "bullets": ["1 ≤ m, n ≤ 10⁵; m · n ≤ 10⁵; 0 ≤ points ≤ 10⁵."],
 "example": "[[1,2,3],[1,5,1],[3,1,1]] → 9\n[[1,5],[2,3],[4,2]] → 11",
 "example_note": "First: 3 + 5 + 3 − 1 − 1.",
 "approaches": [
  {"title": "Try every previous column", "time": "O(m · n²)", "space": "O(n)",
   "intuition": "straight from the definition: for each column, scan the whole previous row.",
   "steps": ["dp = first row.", "next[c] = row[c] + max over k (dp[k] − |k − c|).", "Return max(dp)."],
   "note": "Too slow when n is large.",
   "code": """func maxPoints(_ points: [[Int]]) -> Int {
    let n = points[0].count
    var dp = points[0]
    for row in points.dropFirst() {
        dp = (0..<n).map { c in
            row[c] + (0..<n).map { dp[$0] - abs($0 - c) }.max()!
        }
    }
    return dp.max()!
}"""},
  {"title": "Left and right running maxima", "time": "O(m · n)", "space": "O(n)",
   "intuition": "left[c] = best of prev[k] − (c − k) for k ≤ c: each step right costs 1, so left[c] = max(left[c − 1] − 1, prev[c]). right[] is the mirror. Then dp[c] = row[c] + max(left[c], right[c]).",
   "steps": ["Sweep left to right for left[].", "Sweep right to left for right[].", "Combine with the row's points."],
   "note": "The \"−1 per step\" trick removes the absolute value.",
   "code": """func maxPoints(_ points: [[Int]]) -> Int {
    let n = points[0].count
    var dp = points[0]
    for row in points.dropFirst() {
        var left = dp, right = dp
        for c in stride(from: 1, to: n, by: 1) {
            left[c] = max(left[c - 1] - 1, dp[c])  // from the left
        }
        for c in stride(from: n - 2, through: 0, by: -1) {
            right[c] = max(right[c + 1] - 1, dp[c])  // from the right
        }
        dp = (0..<n).map { row[$0] + max(left[$0], right[$0]) }
    }
    return dp.max()!
}"""},
 ],
 "dry": {"intro": "[[1,2,3],[1,5,1],[3,1,1]] · approach 2",
  "headers": ["Row", "left", "right", "dp after"],
  "rows": [["0","","","1 2 3"],["1","1 2 3","1 2 3","2 7 4"],["2","2 7 6","6 7 4","9 8 7 → 9 ✓"]],
  "hit": 2},
 "side": [["All pairs", "O(mn²)", "O(n)", "Brute force"],
          ["Two sweeps", "O(mn)", "O(n)", "Default answer"]],
 "trigger": "Row-to-row DP with a <b>distance penalty</b> |k − c| → split into left and right running maxima.",
 "edges": "One row → its max · one column → column sum · large n with small m.",
 "related": "#931 Minimum Falling Path Sum · #1014 Best Sightseeing Pair · #2304 Minimum Path Cost in a Grid",
 "recall": "left[c] = max(left[c − 1] − 1, prev[c]); right mirrored; dp = row + max.",
}

DUNGEON = {
 "id": "dungeon-game", "lc": 174, "title": "Dungeon Game", "diff": "Hard",
 "tags": ["Grid DP", "Backwards DP", "Binary search"], "tech": "need(r, c) = max(1, min(need below, need right) − cell)",
 "problem": ["A knight starts top-left and moves only right or down to the princess at bottom-right. Cells add or remove health; health must stay ≥ 1 at all times. Return the minimum starting health.",
             "Going forward fails: the best path so far depends on both current health and the lowest point reached. Going backward works: need(r, c) is the health required on entering (r, c). It's the smaller requirement of the two next cells, minus this cell's effect, but never below 1."],
 "bullets": ["1 ≤ m, n ≤ 200; −1000 ≤ dungeon[i][j] ≤ 1000."],
 "example": "[[-2,-3,3],[-5,-10,1],[10,30,-5]] → 7\n[[0]] → 1",
 "example_note": "First: right, right, down, down: 7 → 5 → 2 → 5 → 6 → 1.",
 "approaches": [
  {"title": "Binary search + forward check", "time": "O(m · n · log S)", "space": "O(m · n)",
   "intuition": "for a fixed starting health h, forward DP of the best health on arrival, dropping any cell where health falls to 0, says whether h works. Feasibility is monotone in h, so binary search it.",
   "steps": ["ok(h): best[r][c] = max(from above, from left) + cell, if &gt; 0.", "Search h in 1 … 1 + total damage.", "Smallest feasible h."],
   "note": "Shows why a single forward pass isn't enough without fixing h.",
   "code": """func calculateMinimumHP(_ dungeon: [[Int]]) -> Int {
    let m = dungeon.count, n = dungeon[0].count
    func ok(_ h: Int) -> Bool {  // can start health h survive?
        let row = [Int](repeating: 0, count: n)
        var best = [[Int]](repeating: row, count: m)  // 0 = dead
        for r in 0..<m {
            for c in 0..<n {
                let prev = r == 0 && c == 0 ? h
                    : max(r > 0 ? best[r - 1][c] : 0,
                          c > 0 ? best[r][c - 1] : 0)
                if prev > 0 { best[r][c] = max(0, prev + dungeon[r][c]) }
            }
        }
        return best[m - 1][n - 1] > 0
    }
    var lo = 1
    var hi = 1 + dungeon.joined().reduce(0) { $0 + max(0, -$1) }
    while lo < hi {
        let mid = (lo + hi) / 2
        if ok(mid) { hi = mid } else { lo = mid + 1 }
    }
    return lo
}"""},
  {"title": "Backwards from the princess", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "need has a padding row and column of +∞, except the two cells next to the princess set to 1 so the formula works at the corner.",
   "steps": ["need[m][n − 1] = need[m − 1][n] = 1.", "need[r][c] = max(1, min(down, right) − dungeon[r][c]).", "Return need[0][0]."],
   "note": "Rolls to one row from the right as well.",
   "code": """func calculateMinimumHP(_ dungeon: [[Int]]) -> Int {
    let m = dungeon.count, n = dungeon[0].count
    let row = [Int](repeating: Int.max, count: n + 1)
    var need = [[Int]](repeating: row, count: m + 1)
    need[m][n - 1] = 1  // just after the princess
    need[m - 1][n] = 1
    for r in stride(from: m - 1, through: 0, by: -1) {
        for c in stride(from: n - 1, through: 0, by: -1) {
            let next = min(need[r + 1][c], need[r][c + 1])
            need[r][c] = max(1, next - dungeon[r][c])
        }
    }
    return need[0][0]
}"""},
 ],
 "dry": {"intro": "[[-2,-3,3],[-5,-10,1],[10,30,-5]] · approach 2 (need table)",
  "headers": ["Row", "c0", "c1", "c2"],
  "rows": [["2","max(1, 6 − 10) = 1","max(1, 6 − 30) = 1","max(1, 1 + 5) = 6"],["1","6","11","5"],["0","7 ✓","5","2"]],
  "hit": 2},
 "side": [["Binary search", "O(mn log S)", "O(mn)", "Forward thinking"],
          ["Backwards DP", "O(mn)", "O(mn)", "Default answer"]],
 "trigger": "Need a <b>minimum starting resource</b> that must stay positive → DP backwards from the goal.",
 "edges": "All positive → 1 · single cell negative → 1 − value · princess cell negative.",
 "related": "#64 Minimum Path Sum · #741 Cherry Pickup · #1514 Path with Maximum Probability",
 "recall": "need = max(1, min(down, right) − cell), from bottom-right.",
}

LIP = {
 "id": "longest-increasing-path-matrix", "lc": 329, "title": "Longest Increasing Path in a Matrix", "diff": "Hard",
 "tags": ["DFS + memo", "Topological sort"], "tech": "f(cell) = 1 + max f(larger neighbour)",
 "problem": ["Return the length of the longest strictly increasing path in a matrix, moving up, down, left or right.",
             "A strictly increasing path can never revisit a cell, so the \"larger neighbour\" relation forms a DAG. The longest path from a cell is 1 + the longest from its best larger neighbour, which never changes: memoise it. Or peel the DAG in layers from the local minima (Kahn's algorithm); the number of layers is the answer."],
 "bullets": ["1 ≤ m, n ≤ 200; 0 ≤ values ≤ 2³¹ − 1."],
 "example": "[[9,9,4],[6,6,8],[2,1,1]] → 4\n[[3,4,5],[3,2,6],[2,2,1]] → 4",
 "example_note": "First: 1 → 2 → 6 → 9. Second: 3 → 4 → 5 → 6.",
 "approaches": [
  {"title": "Plain DFS from every cell", "time": "exponential", "space": "O(m · n) stack",
   "intuition": "explore every increasing path; no state is remembered.",
   "steps": ["dfs(cell) = 1 + max dfs(larger neighbours).", "Run from every cell."],
   "note": "Long increasing snakes make it blow up.",
   "code": """func longestIncreasingPath(_ matrix: [[Int]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    func dfs(_ r: Int, _ c: Int) -> Int {
        var best = 1
        for (dr, dc) in dirs {
            let x = r + dr, y = c + dc
            guard x >= 0, x < m, y >= 0, y < n,
                  matrix[x][y] > matrix[r][c] else { continue }
            best = max(best, 1 + dfs(x, y))
        }
        return best
    }
    var ans = 0
    for r in 0..<m { for c in 0..<n { ans = max(ans, dfs(r, c)) } }
    return ans
}"""},
  {"title": "DFS with memo", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "the answer from a cell doesn't depend on how you got there (strictness rules out cycles), so cache it.",
   "steps": ["memo[r][c] = 0 means unknown.", "Same DFS, store the result.", "Max over all cells."],
   "note": "No visited set is needed: the increasing rule prevents loops.",
   "code": """func longestIncreasingPath(_ matrix: [[Int]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    let row = [Int](repeating: 0, count: n)
    var memo = [[Int]](repeating: row, count: m)  // 0 = unknown
    func dfs(_ r: Int, _ c: Int) -> Int {
        if memo[r][c] > 0 { return memo[r][c] }
        var best = 1
        for (dr, dc) in dirs {
            let x = r + dr, y = c + dc
            guard x >= 0, x < m, y >= 0, y < n,
                  matrix[x][y] > matrix[r][c] else { continue }
            best = max(best, 1 + dfs(x, y))
        }
        memo[r][c] = best
        return best
    }
    var ans = 0
    for r in 0..<m { for c in 0..<n { ans = max(ans, dfs(r, c)) } }
    return ans
}"""},
  {"title": "Peel layers from the minima", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "indegree = number of smaller neighbours. Start from cells with none and BFS level by level, releasing a cell when all its smaller neighbours are done. Levels = longest path.",
   "steps": ["Count smaller neighbours.", "Queue the zeros; each level: decrement larger neighbours.", "Return the number of levels."],
   "note": "Kahn's algorithm on the implicit DAG; no recursion.",
   "code": """func longestIncreasingPath(_ matrix: [[Int]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    func nbrs(_ r: Int, _ c: Int) -> [(Int, Int)] {
        dirs.map { (r + $0.0, c + $0.1) }
            .filter { $0.0 >= 0 && $0.0 < m && $0.1 >= 0 && $0.1 < n }
    }
    let row = [Int](repeating: 0, count: n)
    var deg = [[Int]](repeating: row, count: m), level: [(Int, Int)] = []
    for r in 0..<m {
        for c in 0..<n {
            deg[r][c] = nbrs(r, c).filter { matrix[$0.0][$0.1] < matrix[r][c] }.count
            if deg[r][c] == 0 { level.append((r, c)) }  // local minimum
        }
    }
    var layers = 0
    while !level.isEmpty {
        layers += 1
        var next: [(Int, Int)] = []
        for (r, c) in level {
            for (x, y) in nbrs(r, c) where matrix[x][y] > matrix[r][c] {
                deg[x][y] -= 1
                if deg[x][y] == 0 { next.append((x, y)) }
            }
        }
        level = next
    }
    return layers
}"""},
 ],
 "dry": {"intro": "[[9,9,4],[6,6,8],[2,1,1]] · approach 2 (memo values)",
  "headers": ["Row", "c0", "c1", "c2"],
  "rows": [["0","1 (9)","1 (9)","2 (4 → 8)"],["1","2 (6 → 9)","2 (6 → 9)","1 (8)"],["2","3 (2 → 6)","4 (1 → 2) ✓","2 (1 → 8)"]],
  "hit": 2},
 "side": [["Plain DFS", "exponential", "O(mn)", "Brute force"],
          ["DFS + memo", "O(mn)", "O(mn)", "Default answer"],
          ["Topological layers", "O(mn)", "O(mn)", "No recursion"]],
 "trigger": "Longest path where each step must <b>increase</b> → the moves form a DAG: memo DFS or topological layers.",
 "edges": "All equal → 1 · single cell · long snake (deep recursion).",
 "related": "#2328 Number of Increasing Paths in a Grid · #207 Course Schedule · #1048 Longest String Chain",
 "recall": "f(cell) = 1 + max f(larger neighbour), memoised.",
}

CHERRY = {
 "id": "cherry-pickup", "lc": 741, "title": "Cherry Pickup", "diff": "Hard",
 "tags": ["Grid DP", "Two walkers"], "tech": "Round trip = two walkers moving together; state (step, r1, r2)",
 "problem": ["An n × n grid has 1 (cherry), 0 (empty) or −1 (thorn). Walk from top-left to bottom-right moving right/down, then back moving left/up, collecting cherries (each picked once). Return the most cherries, or 0 if no valid path.",
             "Taking the best first path greedily and then the best second one can fail. Instead, send two walkers from the top-left at the same time. After k steps both are on the anti-diagonal r + c = k, so (k, r1, r2) is the whole state; if they share a cell, count its cherry once."],
 "bullets": ["1 ≤ n ≤ 50; grid[0][0] and grid[n − 1][n − 1] are not −1."],
 "example": "[[0,1,-1],[1,0,-1],[1,1,1]] → 5\n[[1,1,-1],[1,-1,1],[-1,1,1]] → 0",
 "example_note": "First: down-down-right-right picks 4, the way back picks the 1 at (0, 1).",
 "approaches": [
  {"title": "Memo on (r1, c1, r2)", "time": "O(n³)", "space": "O(n³)",
   "intuition": "c2 = r1 + c1 − r2 because both walkers took the same number of steps. Each step both move down or right: four combinations.",
   "steps": ["Off grid or thorn → −∞.", "Both at the end → its value.", "Cherries here (once if same cell) + best of 4 moves."],
   "note": "max(0, …) turns \"no path\" into 0.",
   "code": """func cherryPickup(_ grid: [[Int]]) -> Int {
    let n = grid.count, NEG = Int.min / 4
    var memo: [Int: Int] = [:]
    func f(_ r1: Int, _ c1: Int, _ r2: Int) -> Int {
        let c2 = r1 + c1 - r2  // same number of steps
        if r1 >= n || c1 >= n || r2 >= n || c2 >= n { return NEG }
        if grid[r1][c1] < 0 || grid[r2][c2] < 0 { return NEG }
        if r1 == n - 1 && c1 == n - 1 { return grid[r1][c1] }
        let key = (r1 * 50 + c1) * 50 + r2
        if let v = memo[key] { return v }
        let here = grid[r1][c1] + (r1 == r2 ? 0 : grid[r2][c2])
        let v = here + max(f(r1 + 1, c1, r2 + 1), f(r1 + 1, c1, r2),
                           f(r1, c1 + 1, r2 + 1), f(r1, c1 + 1, r2))
        memo[key] = v
        return v
    }
    return max(0, f(0, 0, 0))
}"""},
  {"title": "Bottom-up by step, rolling (r1, r2)", "time": "O(n³)", "space": "O(n²)",
   "intuition": "dp[r1][r2] after k steps; the next layer reads the four previous combinations. Keeping r1 ≤ r2 halves the work since the walkers are interchangeable.",
   "steps": ["dp[0][0] = grid[0][0].", "For k = 1 … 2n − 2: valid r1 ≤ r2 on the diagonal.", "best of 4 previous + cherries; answer max(0, dp[n − 1][n − 1])."],
   "note": "Only one layer of history is needed.",
   "code": """func cherryPickup(_ grid: [[Int]]) -> Int {
    let n = grid.count, NEG = Int.min / 4
    let row = [Int](repeating: NEG, count: n)
    var dp = [[Int]](repeating: row, count: n)
    dp[0][0] = grid[0][0]
    for k in stride(from: 1, through: 2 * n - 2, by: 1) {
        var next = [[Int]](repeating: row, count: n)
        for r1 in max(0, k - n + 1)...min(n - 1, k) {
            for r2 in r1...min(n - 1, k) {
                let c1 = k - r1, c2 = k - r2
                if grid[r1][c1] < 0 || grid[r2][c2] < 0 { continue }
                var best = dp[r1][r2]  // both moved right
                if r1 > 0 { best = max(best, dp[r1 - 1][r2]) }
                if r2 > 0 { best = max(best, dp[r1][r2 - 1]) }
                if r1 > 0 && r2 > 0 { best = max(best, dp[r1 - 1][r2 - 1]) }
                if best == NEG { continue }
                next[r1][r2] = best + grid[r1][c1]
                    + (r1 == r2 ? 0 : grid[r2][c2])  // shared cell once
            }
        }
        dp = next
    }
    return max(0, dp[n - 1][n - 1])
}"""},
 ],
 "dry": {"intro": "[[0,1,-1],[1,0,-1],[1,1,1]] · approach 2 (non-empty states (r1, r2) → cherries)",
  "headers": ["Step k", "States"],
  "rows": [["0","(0, 0) → 0"],["1","(0, 0) → 1 · (0, 1) → 2 · (1, 1) → 1"],["2","(1, 1) → 2 · (1, 2) → 3 · (2, 2) → 2"],["3","(2, 2) → 4"],["4","(2, 2) → 5 ✓"]],
  "hit": 4},
 "side": [["Memo (r1, c1, r2)", "O(n³)", "O(n³)", "From the recursion"],
          ["Rolling by step", "O(n³)", "O(n²)", "Default answer"]],
 "trigger": "A <b>round trip</b> or two paths sharing rewards → two walkers in lockstep, state (step, r1, r2).",
 "edges": "No path → 0 · walkers on the same cell count it once · n = 1.",
 "related": "#1463 Cherry Pickup II · #64 Minimum Path Sum · #174 Dungeon Game",
 "recall": "two walkers, r + c = k; best of 4 previous + cherries (once if same cell).",
}

TELEPORT = {
 "id": "min-cost-path-teleportations", "lc": 3651, "title": "Minimum Cost Path with Teleportations", "diff": "Hard",
 "tags": ["Grid DP", "Layers", "Sorting by value"], "tech": "Layer t = paths with t teleports; a teleport lands on any cell with value ≤ the source",
 "problem": ["Move right or down from (0, 0) to (m − 1, n − 1); each move costs the value of the cell entered. You may also teleport at most k times, for free, from any cell to any cell whose value is ≤ the current cell's value. Return the minimum cost.",
             "Add the number of teleports to the state. Layer 0 is plain Minimum Path Sum. To build layer t, each cell first gets the cheapest layer-(t − 1) cost among all cells of value ≥ its own (a teleport into it), then ordinary right/down walking is applied on top. Sorting cells by value turns the teleport step into a running minimum."],
 "bullets": ["2 ≤ m, n ≤ 80; 0 ≤ grid[i][j] ≤ 10⁴; 0 ≤ k ≤ 10."],
 "example": "[[1,3,3],[2,5,4],[4,3,5]], k = 2 → 7\n[[1,2],[2,3],[3,4]], k = 1 → 9",
 "example_note": "First: down (2), right (5), then teleport from 5 to the corner (5 ≤ 5).",
 "approaches": [
  {"title": "Dijkstra on (cell, teleports used)", "time": "O(k · (mn)² log)", "space": "O(k · mn)",
   "intuition": "states are (r, c, t). Walking edges cost the next cell; teleport edges cost 0 to every cell with a smaller or equal value and increase t.",
   "steps": ["Push (0, 0, 0) with cost 0.", "Pop the cheapest; relax right/down and all teleports.", "First pop of the target is the answer."],
   "note": "The all-cells teleport edges make it slow; it's the correctness reference.",
   "code": """func minCost(_ grid: [[Int]], _ k: Int) -> Int {
    let m = grid.count, n = grid[0].count
    let cells = (0..<m * n).map { ($0 / n, $0 % n) }
    var done = Set<Int>()
    var h = Heap<(Int, Int, Int, Int)> { $0.0 < $1.0 }  // (cost, r, c, t)
    h.push((0, 0, 0, 0))
    while let (d, r, c, t) = h.pop() {
        guard done.insert((r * n + c) * 11 + t).inserted else { continue }
        if r == m - 1 && c == n - 1 { return d }
        if r + 1 < m { h.push((d + grid[r + 1][c], r + 1, c, t)) }
        if c + 1 < n { h.push((d + grid[r][c + 1], r, c + 1, t)) }
        if t < k {
            for (x, y) in cells where grid[x][y] <= grid[r][c] {
                h.push((d, x, y, t + 1))  // free teleport
            }
        }
    }
    return -1
}"""},
  {"title": "Teleport layers with a running minimum", "time": "O(k · mn + mn log mn)", "space": "O(mn)",
   "intuition": "walk(start) is Minimum Path Sum seeded with start costs. Sort cells by value descending; groups of equal value share the minimum of the previous layer over all cells with value ≥ theirs. Seed the next walk with those values.",
   "steps": ["dp = walk(only (0, 0) = 0).", "k times: tele[cell] = running min over value ≥ cell's; dp = walk(tele).", "Return dp[m − 1][n − 1]."],
   "note": "tele[cell] ≤ dp[cell], so extra teleports never hurt.",
   "code": """func minCost(_ grid: [[Int]], _ k: Int) -> Int {
    let m = grid.count, n = grid[0].count, INF = Int.max / 2
    func walk(_ start: [[Int]]) -> [[Int]] {  // right/down moves
        var dp = start
        for r in 0..<m {
            for c in 0..<n {
                if r > 0 { dp[r][c] = min(dp[r][c], dp[r - 1][c] + grid[r][c]) }
                if c > 0 { dp[r][c] = min(dp[r][c], dp[r][c - 1] + grid[r][c]) }
            }
        }
        return dp
    }
    let row = [Int](repeating: INF, count: n)
    var start = [[Int]](repeating: row, count: m)
    start[0][0] = 0
    var dp = walk(start)
    let order = (0..<m * n).map { ($0 / n, $0 % n) }
        .sorted { grid[$0.0][$0.1] > grid[$1.0][$1.1] }  // value ↓
    for _ in 0..<k {
        var tele = start, best = INF, i = 0
        while i < order.count {
            let v = grid[order[i].0][order[i].1]
            var j = i
            while j < order.count && grid[order[j].0][order[j].1] == v {
                best = min(best, dp[order[j].0][order[j].1])
                j += 1
            }
            for (r, c) in order[i..<j] { tele[r][c] = best }  // same group
            i = j
        }
        dp = walk(tele)
    }
    return dp[m - 1][n - 1]
}"""},
 ],
 "dry": {"intro": "[[1,3,3],[2,5,4],[4,3,5]], k = 2 · approach 2 (rows shown left to right)",
  "headers": ["Layer", "Row 0", "Row 1", "Row 2"],
  "rows": [["t = 0 (walk)","0 3 6","2 7 10","6 9 14"],["teleport","0 3 3","2 7 6","6 3 7"],["t = 1 (walk)","0 3 3","2 7 6","6 3 7 ✓"],["t = 2","no change","",""]],
  "hit": 2,
  "note": "The corner (value 5) takes the best cost among values ≥ 5: cell (1, 1) at 7."},
 "side": [["Dijkstra", "O(k(mn)² log)", "O(k·mn)", "Reference"],
          ["Layered DP", "O(k·mn + sort)", "O(mn)", "Default answer"]],
 "trigger": "Grid path with a <b>limited number of special jumps</b> → one DP layer per jump used; batch the jump step by sorting.",
 "edges": "k = 0 → Minimum Path Sum (without the start cell) · equal values teleport both ways · start value counts as 0.",
 "related": "#64 Minimum Path Sum · #787 Cheapest Flights Within K Stops · #1293 Shortest Path with Obstacles Elimination",
 "recall": "dp = walk(start); k times: tele = running min by value ↓; dp = walk(tele).",
}

PROBLEMS = [PASCAL, PATHS, PATHS2, MIN_PATH, TRIANGLE, FALLING, MAX_SQUARE, COUNT_SQUARES,
            PAINT_HOUSE, POINTS_COST, DUNGEON, LIP, CHERRY, TELEPORT]

TOPIC = {
    "num": "31",
    "name": "Grid DP",
    "slug": "griddp",
    "lead": "Grid DP stores one answer per <b>cell</b>, built from the cells you could have come from: above and left for right/down moves, a small window for falling paths, three neighbours for squares. Fill in an order where those cells are ready, usually row by row, and roll the table down to <b>one row</b>. Two twists recur: go <b>backwards</b> when the answer is a requirement at the start (Dungeon Game), and add to the state when one cell isn't enough (two walkers, teleports used). <code>Heap&lt;T&gt;</code> is the struct from topic 19.",
    "cheat_title": "Grid DP at a glance",
    "cheat": {
        "headers": ["Problem shape", "Cell comes from", "Order / trick"],
        "rows": [
            ["Count or cost of right/down paths", "up, left", "row by row; one row"],
            ["Triangle / falling path", "2–3 cells below or above", "bottom-up or rolling row"],
            ["All-1 squares", "up, left, diagonal", "1 + min; sum to count"],
            ["Row choices with a rule", "previous row", "per-choice totals; left/right sweeps"],
            ["Minimum starting health", "down, right", "fill backwards from the goal"],
            ["Increasing path, 4 directions", "larger neighbours", "memo DFS / topological layers"],
            ["Two paths or k jumps", "extra state", "(step, r1, r2) or one layer per jump"],
        ],
        "note": "Pad the table with an extra row or column (0 or ∞) so edge cells need no special case. When rolling to one row, the old value is \"up\", the just-written neighbour is \"left\", and the diagonal must be saved before overwriting.",
    },
}
