---
{
 "title": "Sudoku Solver",
 "lc": 37,
 "difficulty": "Hard",
 "tags": [
  "Backtracking",
  "Bitmask"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Hard backtracking",
 "weight": 16,
 "technique": "Try each legal digit, undo on a dead end",
 "description": "Fill the empty cells (\".\") so every row, column and 3 × 3 box contains 1–9 exactly once. The puzzle has exactly one solution.",
 "problem": [
  "Fill the empty cells (\".\") so every row, column and 3 × 3 box contains 1–9 exactly once. The puzzle has exactly one solution.",
  "Pick an empty cell, try each digit that doesn't clash, recurse; if nothing works further on, undo and try the next digit."
 ],
 "constraints": [
  "9 × 9 board; exactly one solution.",
  "Modify the board in place."
 ],
 "example": "53..7....\n6..195...\n.98....6.\n…\n→ 534678912\n  672195348 …",
 "exampleNote": "Box index = (r / 3) · 3 + c / 3.",
 "approachCount": 2,
 "best": {
  "time": "O(9ᵉ) worst, much faster",
  "space": "O(e)"
 },
 "prev": {
  "title": "N-Queens",
  "url": "/notes/dsa/backtracking/n-queens/"
 },
 "next": {
  "title": "Remove Invalid Parentheses",
  "url": "/notes/dsa/backtracking/remove-invalid-parentheses/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking, scan row / column / box each time" time="O(9ᵉ) worst" space="O(e)" >}}
<p><b>Idea.</b> find the next empty cell; for each digit that's absent from its row, column and box, place it and recurse.</p>

<ol><li>canPlace checks 27 cells.</li><li>First empty cell → try 1…9.</li><li>None works → reset to "." and return false.</li></ol>

```swift
func solveSudoku(_ board: inout [[Character]]) {
    func canPlace(_ r: Int, _ c: Int, _ d: Character) -> Bool {
        for i in 0..<9 {
            if board[r][i] == d || board[i][c] == d { return false }
            if board[3 * (r / 3) + i / 3][3 * (c / 3) + i % 3] == d {
                return false
            }
        }
        return true
    }
    func solve() -> Bool {
        for r in 0..<9 { for c in 0..<9 where board[r][c] == "." {
            for d in "123456789" where canPlace(r, c, d) {
                board[r][c] = d
                if solve() { return true }
                board[r][c] = "."
            }
            return false  // no digit fits here
        } }
        return true  // no empty cell left
    }
    _ = solve()
}
```

<p class="dsa-note">Every placement re-scans the board.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bitmasks per row, column and box" time="O(9ᵉ) worst, much faster" space="O(e)" >}}
<p><b>Idea.</b> keep a 9-bit mask of used digits for each row, column and box, and a list of empty cells. A digit is legal when its bit is free in all three masks.</p>

<ol><li>Build the masks and the empty list.</li><li>solve(k): used = rows | cols | box.</li><li>Try free bits; set them, recurse, clear them with ^.</li></ol>

```swift
func solveSudoku(_ board: inout [[Character]]) {
    var rows = [Int](repeating: 0, count: 9)
    var cols = rows, boxes = rows
    var empty: [(Int, Int)] = []
    for r in 0..<9 { for c in 0..<9 {
        if let d = board[r][c].wholeNumberValue {
            let bit = 1 << d
            rows[r] |= bit; cols[c] |= bit
            boxes[r / 3 * 3 + c / 3] |= bit
        } else { empty.append((r, c)) }
    } }
    func solve(_ k: Int) -> Bool {
        if k == empty.count { return true }
        let (r, c) = empty[k], b = r / 3 * 3 + c / 3
        let used = rows[r] | cols[c] | boxes[b]
        for d in 1...9 where used & (1 << d) == 0 {
            let bit = 1 << d
            rows[r] |= bit; cols[c] |= bit; boxes[b] |= bit
            board[r][c] = Character(String(d))
            if solve(k + 1) { return true }
            rows[r] ^= bit; cols[c] ^= bit; boxes[b] ^= bit
        }
        board[r][c] = "."
        return false
    }
    _ = solve(0)
}
```

<p class="dsa-note">Choosing the empty cell with the fewest options next (MRV) speeds it up further.</p><p class="dsa-why"><b>Swift note:</b> nested functions may capture an <code>inout</code> parameter as long as they don't escape, which is why <code>solve</code> can write to <code>board</code>.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">cell (0, 2) of the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Mask</th><th>Digits used</th></tr></thead><tbody><tr><td>Row 0</td><td>5 3 7</td></tr><tr><td>Column 2</td><td>8</td></tr><tr><td>Box 0</td><td>5 3 6 9 8</td></tr><tr class="hit"><td>Free</td><td>1, 2, 4 → try 1 first, backtrack if needed ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan checks</td><td>Exponential</td><td>O(e)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bitmasks</td><td>Exponential, fast</td><td>O(e)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fill a grid under row / column / box rules → backtracking with <b>bitmask constraints</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already solved · many empties · the box index formula.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/valid-sudoku/">#36 Valid Sudoku</a> · <a href="/notes/dsa/backtracking/n-queens/">#51 N-Queens</a> · #1307 Verbal Arithmetic Puzzle</p></div><div class="tk hue-green"><span class="num">In one line</span><p>used = rows[r] | cols[c] | boxes[b]; try free bits; set, recurse, clear.</p></div></div>
