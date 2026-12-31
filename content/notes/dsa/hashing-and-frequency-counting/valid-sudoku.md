---
{
 "title": "Valid Sudoku",
 "lc": 36,
 "difficulty": "Medium",
 "tags": [
  "Sets per unit",
  "Bitmask"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Lookup and complement",
 "weight": 7,
 "technique": "27 \"seen\" sets, one pass",
 "description": "A 9 × 9 board is partly filled with digits 1–9 (\".\" is empty). Is it valid: no digit repeated in any row, any column, or any of the nine 3 × 3 boxes? Only ",
 "problem": [
  "A 9 × 9 board is partly filled with digits 1–9 (\".\" is empty). Is it <b>valid</b>: no digit repeated in any row, any column, or any of the nine 3 × 3 boxes? Only filled cells are checked; the board doesn't have to be solvable.",
  "Like a seating chart with three rules: nobody shares a row, a column or a table. Keep one guest list per row, column and table, and the first repeat breaks it."
 ],
 "constraints": [
  "board is 9 × 9; cells are \"1\"–\"9\" or \".\".",
  "Box index = (r / 3) · 3 + c / 3."
 ],
 "example": "8 3 . | . 7 . | . . .\n6 . . | 1 9 5 | . . .\n. 9 8 | . . . | . 6 .\n8 . . | . 6 . | . . 3\n  … rows 5–9 …\n→ false",
 "exampleNote": "Example 2: two 8s in the top-left box (and in column 0). With a 5 in the corner it's valid.",
 "approachCount": 3,
 "best": {
  "time": "O(81)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Longest Consecutive Sequence",
  "url": "/notes/dsa/hashing-and-frequency-counting/longest-consecutive-sequence/"
 },
 "next": {
  "title": "Valid Anagram",
  "url": "/notes/dsa/hashing-and-frequency-counting/valid-anagram/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="For each digit, scan its row, column and box" time="O(81 · 27)" space="O(1)" >}}
<p><b>Idea.</b> for every filled cell, look along its row, down its column and around its box for the same digit at any other position.</p>

<ol><li>Skip empty cells.</li><li>k = 0…8 walks the row, the column and the box together.</li><li>Same digit elsewhere → false.</li></ol>

```swift
func isValidSudoku(_ board: [[Character]]) -> Bool {
    for r in 0..<9 {
        for c in 0..<9 where board[r][c] != "." {
            let d = board[r][c]
            for k in 0..<9 {
                if k != c && board[r][k] == d { return false }
                if k != r && board[k][c] == d { return false }
                let br = 3 * (r / 3) + k / 3
                let bc = 3 * (c / 3) + k % 3
                if (br, bc) != (r, c) && board[br][bc] == d {
                    return false
                }
            }
        }
    }
    return true
}
```

<p class="dsa-note">Constant for a 9 × 9 board, but each check is repeated many times.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="One pass with 27 Sets" time="O(81)" space="O(81)" >}}
<p><b>Idea.</b> keep a "seen" Set for each row, column and box. Visit each filled cell once; if its digit is already in any of its three Sets, there's a repeat.</p>

<ol><li>Box index b = (r / 3) · 3 + c / 3.</li><li><code>insert(d).inserted</code> false in any Set → false.</li><li>Every cell inserted → true.</li></ol>

```swift
func isValidSudoku(_ board: [[Character]]) -> Bool {
    var rows = [Set<Character>](repeating: [], count: 9)
    var cols = rows, boxes = rows
    for r in 0..<9 {
        for c in 0..<9 where board[r][c] != "." {
            let d = board[r][c], b = (r / 3) * 3 + c / 3
            if !rows[r].insert(d).inserted
                || !cols[c].insert(d).inserted
                || !boxes[b].insert(d).inserted {
                return false
            }
        }
    }
    return true
}
```

<p class="dsa-note">Each cell is checked once.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bitmask per row, column and box" time="O(81)" space="O(1)" >}}
<p><b>Idea.</b> digits are 1–9, so a Set of digits fits in the bits of one Int. Bit d set means "d already used" in that unit.</p>

<ol><li>bit = 1 &lt;&lt; d.</li><li>Already set in the row, column or box mask → false.</li><li>OR the bit into all three masks.</li></ol>

```swift
func isValidSudoku(_ board: [[Character]]) -> Bool {
    var rows = [Int](repeating: 0, count: 9)
    var cols = rows, boxes = rows
    for r in 0..<9 {
        for c in 0..<9 {
            guard let d = board[r][c].wholeNumberValue else {
                continue  // "." has no digit value
            }
            let bit = 1 << d, b = (r / 3) * 3 + c / 3
            if (rows[r] | cols[c] | boxes[b]) & bit != 0 {
                return false
            }
            rows[r] |= bit; cols[c] |= bit; boxes[b] |= bit
        }
    }
    return true
}
```

<p class="dsa-note">27 integers instead of 27 Sets; no hashing at all.</p><p class="dsa-why"><b>Swift detail:</b> <code>&amp;</code> binds tighter than <code>!=</code> in Swift (unlike C), so <code>x &amp; bit != 0</code> means <code>(x &amp; bit) != 0</code>. <b>Box index:</b> r / 3 picks the band of boxes, c / 3 the box within it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">example 2 (8 in the corner) · approach 2, scanning row by row</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Cell (r, c)</th><th>Digit</th><th>Box</th><th>Result</th></tr></thead><tbody><tr><td>(0, 0)</td><td class=mono>8</td><td class=mono>0</td><td class=mono>rows[0], cols[0], boxes[0] get 8</td></tr><tr><td>(0, 1), (0, 4)</td><td class=mono>3, 7</td><td class=mono>0, 1</td><td class=mono>added</td></tr><tr><td>(1, 0), (1, 3–5)</td><td class=mono>6, 1, 9, 5</td><td class=mono>0, 1</td><td class=mono>added</td></tr><tr><td>(2, 1)</td><td class=mono>9</td><td class=mono>0</td><td class=mono>added</td></tr><tr class="hit"><td>(2, 2)</td><td class=mono>8</td><td class=mono>0</td><td class=mono>8 already in boxes[0] → false ✓</td></tr></tbody></table></div>

<p class="dsa-note">The column-0 clash at (3, 0) is never reached: the box clash comes first.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan per cell</td><td>O(81 · 27)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>27 Sets</td><td>O(81)</td><td>O(81)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>27 bitmasks</td><td>O(81)</td><td>O(1)</td><td>Small fixed value range</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Several <b>uniqueness rules</b> over overlapping groups → one "seen" set (or bitmask) per group, checked in a single pass.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty board → true · valid but unsolvable boards are still valid · the box formula · digits as Characters, not Ints.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/sudoku-solver/">#37 Sudoku Solver</a> · #2133 Check if Every Row and Column Contains All Numbers · #1001 Grid Illumination</p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each filled cell: b = (r / 3) · 3 + c / 3; if d is in rows[r], cols[c] or boxes[b] → false; else add it to all three.</p></div></div>
