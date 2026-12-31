---
{
 "title": "N-Queens",
 "lc": 51,
 "difficulty": "Hard",
 "tags": [
  "Backtracking",
  "Constraint sets"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Hard backtracking",
 "weight": 15,
 "technique": "One queen per row; columns and diagonals in sets",
 "description": "Place n queens on an n × n board so that no two attack each other; return every distinct board.",
 "problem": [
  "Place n queens on an n × n board so that no two attack each other; return every distinct board.",
  "One queen per row, so recurse over rows and choose a column. Squares on one diagonal share r − c; on one anti-diagonal they share r + c."
 ],
 "constraints": [
  "1 ≤ n ≤ 9."
 ],
 "example": "n = 4 →\n[\".Q..\", \"...Q\",\n \"Q...\", \"..Q.\"]\n[\"..Q.\", \"Q...\",\n \"...Q\", \".Q..\"]",
 "exampleNote": "n = 2 and n = 3 have no solutions; n = 8 has 92.",
 "approachCount": 2,
 "best": {
  "time": "O(n!)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Word Search",
  "url": "/notes/dsa/backtracking/word-search/"
 },
 "next": {
  "title": "Sudoku Solver",
  "url": "/notes/dsa/backtracking/sudoku-solver/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check earlier rows for each square" time="O(n! · n)" space="O(n)" >}}
<p><b>Idea.</b> before placing in (r, c), compare with every queen already placed: same column, or |Δcol| == Δrow.</p>

<ol><li>queens[r'] = column for earlier rows.</li><li>safe(r, c) scans them.</li><li>Recurse on r + 1.</li></ol>

```swift
func solveNQueens(_ n: Int) -> [[String]] {
    var queens: [Int] = [], result: [[String]] = []
    func row(_ c: Int) -> String {
        String(repeating: ".", count: c) + "Q"
            + String(repeating: ".", count: n - c - 1)
    }
    func safe(_ r: Int, _ c: Int) -> Bool {
        queens.enumerated().allSatisfy { pr, pc in
            pc != c && abs(pc - c) != r - pr
        }
    }
    func place(_ r: Int) {
        if r == n { result.append(queens.map(row)); return }
        for c in 0..<n where safe(r, c) {
            queens.append(c); place(r + 1); queens.removeLast()
        }
    }
    place(0)
    return result
}
```

<p class="dsa-note">An O(n) check at every square.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sets for columns, diagonals and anti-diagonals" time="O(n!)" space="O(n)" >}}
<p><b>Idea.</b> record taken columns, r − c values and r + c values. A square is free when none of its three keys is taken.</p>

<ol><li>Free if c, r − c and r + c are all unused.</li><li>Insert the three keys, recurse, remove them.</li></ol>

```swift
func solveNQueens(_ n: Int) -> [[String]] {
    var cols = Set<Int>(), diag = Set<Int>(), anti = Set<Int>()
    var queens = [Int](repeating: 0, count: n)
    var result: [[String]] = []
    func row(_ c: Int) -> String {
        String(repeating: ".", count: c) + "Q"
            + String(repeating: ".", count: n - c - 1)
    }
    func place(_ r: Int) {
        if r == n { result.append(queens.map(row)); return }
        for c in 0..<n where !cols.contains(c)
            && !diag.contains(r - c) && !anti.contains(r + c) {
            cols.insert(c); diag.insert(r - c); anti.insert(r + c)
            queens[r] = c
            place(r + 1)
            cols.remove(c); diag.remove(r - c); anti.remove(r + c)
        }
    }
    place(0)
    return result
}
```

<p class="dsa-note">O(1) safety check; bitmasks make it faster still.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 4 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>Column tried</th><th>Result</th></tr></thead><tbody><tr><td>0</td><td>0</td><td>→ row 1: 2; row 2: none → back</td></tr><tr><td>1</td><td>3</td><td>row 2: 1; row 3: none → back</td></tr><tr class="hit"><td>0</td><td>1</td><td>row 1: 3; row 2: 0; row 3: 2 ✓</td></tr><tr><td>0</td><td>2</td><td>mirror solution ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan earlier rows</td><td>O(n! · n)</td><td>O(n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Three sets</td><td>O(n!)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Place pieces with row / column / diagonal conflicts → one per row; track <b>c, r − c, r + c</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 (one board) · n = 2, 3 (none).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#52 N-Queens II · <a href="/notes/dsa/backtracking/sudoku-solver/">#37 Sudoku Solver</a> · #1001 Grid Illumination</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Recurse on rows; free if c, r − c, r + c unused; insert, recurse, remove.</p></div></div>
