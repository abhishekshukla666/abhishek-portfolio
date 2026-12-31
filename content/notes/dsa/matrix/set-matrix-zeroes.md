---
{
 "title": "Set Matrix Zeroes",
 "lc": 73,
 "difficulty": "Medium",
 "tags": [
  "Matrix",
  "In place",
  "Marker row"
 ],
 "chapter": "Matrix",
 "chapterNum": "11",
 "chapterSlug": "matrix",
 "hue": "teal",
 "subtopic": "Matrix transformation",
 "weight": 6,
 "technique": "Row 0 and column 0 hold the marks",
 "description": "If a cell is 0, set its entire row and column to 0. Do it in place.",
 "problem": [
  "If a cell is 0, set its entire row and column to 0. Do it in place.",
  "The catch: zeroes you write must not trigger more zeroing. Only zeroes that were in the <i>original</i> grid count."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 200.",
  "Follow-up: O(1) extra space."
 ],
 "example": "[[0, 1, 2, 0],\n [3, 4, 5, 2],\n [1, 3, 1, 5]]\n→ [[0, 0, 0, 0],\n   [0, 4, 5, 0],\n   [0, 3, 1, 0]]",
 "exampleNote": "Zeroes at (0, 0) and (0, 3) clear row 0 and columns 0 and 3.",
 "approachCount": 3,
 "best": {
  "time": "O(m·n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Rotate Image",
  "url": "/notes/dsa/matrix/rotate-image/"
 },
 "next": {
  "title": "Game of Life",
  "url": "/notes/dsa/matrix/game-of-life/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Copy, then clear from the original" time="O(m·n·(m + n))" space="O(m·n)" >}}
<p><b>Idea.</b> read zeroes from an untouched copy so newly written zeroes can't spread.</p>

<ol><li>original = matrix.</li><li>For each original zero, clear its row and column in matrix.</li></ol>

```swift
func setZeroes(_ matrix: inout [[Int]]) {
    let original = matrix
    let m = matrix.count, n = matrix[0].count
    for r in 0..<m {
        for c in 0..<n where original[r][c] == 0 {
            for k in 0..<n { matrix[r][k] = 0 }
            for k in 0..<m { matrix[k][c] = 0 }
        }
    }
}
```

<p class="dsa-note">A grid full of zeroes clears each line many times over.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Row flags and column flags" time="O(m·n)" space="O(m + n)" >}}
<p><b>Idea.</b> you only need to know which rows and which columns had a zero, not where exactly.</p>

<ol><li>Pass 1: mark zeroRow[r] and zeroCol[c].</li><li>Pass 2: zero any cell whose row or column is marked.</li></ol>

```swift
func setZeroes(_ matrix: inout [[Int]]) {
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
}
```

<p class="dsa-note">Two passes and m + n Bools; the usual real-world answer before the follow-up.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Use row 0 and column 0 as the flags" time="O(m·n)" space="O(1)" >}}
<p><b>Idea.</b> the first row and first column can store the flags for the rest of the grid. Their own zeroes are remembered in two Bools first, and they are cleared last so the flags survive while being read.</p>

<ol><li>firstRowZero, firstColZero = does row 0 / column 0 hold a 0?</li><li>Inner zero at (r, c) → matrix[r][0] = 0, matrix[0][c] = 0.</li><li>Inner cells: zero if their row or column flag is 0.</li><li>Finally clear row 0 / column 0 if their Bool says so.</li></ol>

```swift
func setZeroes(_ matrix: inout [[Int]]) {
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
}
```

<p class="dsa-note">The order matters: clear row 0 and column 0 too early and every flag reads as set.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example grid · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>What happens</th></tr></thead><tbody><tr><td>Bools</td><td>firstRowZero = true, firstColZero = true</td></tr><tr><td>Mark inner zeroes</td><td>none in rows 1…2, cols 1…3</td></tr><tr><td>Inner cells</td><td>column 3's flag (row 0) is 0 → (1, 3), (2, 3) = 0</td></tr><tr><td>Row 0</td><td>firstRowZero → whole row 0 = 0</td></tr><tr class="hit"><td>Column 0</td><td>firstColZero → whole column 0 = 0 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Result: [[0,0,0,0],[0,4,5,0],[0,3,1,0]].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Copy</td><td>O(mn(m + n))</td><td>O(m·n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Row + col flags</td><td>O(m·n)</td><td>O(m + n)</td><td>Clear and fast</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Row 0 / col 0 flags</td><td>O(m·n)</td><td>O(1)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"In place, O(1) space" with per-row or per-column state → <b>store the flags in row 0 / column 0</b>, and save their own state first.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × 1 · single row or column · zero at (0, 0) · no zeroes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/matrix/game-of-life/">#289 Game of Life</a> · #2482 Difference Between Ones and Zeros in Row and Column</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Remember row 0 / col 0 in two Bools; mark inner zeroes in row 0 / col 0; clear inner cells; clear row 0 / col 0 last. O(1) extra.</p></div></div>
