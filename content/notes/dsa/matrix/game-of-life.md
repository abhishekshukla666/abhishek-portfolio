---
{
 "title": "Game of Life",
 "lc": 289,
 "difficulty": "Medium",
 "tags": [
  "Matrix",
  "In place",
  "Bit encoding"
 ],
 "chapter": "Matrix",
 "chapterNum": "11",
 "chapterSlug": "matrix",
 "hue": "teal",
 "subtopic": "Matrix transformation",
 "weight": 7,
 "technique": "Bit 0 = now, bit 1 = next",
 "description": "Each cell is live (1) or dead (0). Update the board to the next generation in place, with all cells changing at the same time:",
 "problem": [
  "Each cell is live (1) or dead (0). Update the board to the next generation <b>in place</b>, with all cells changing at the same time:",
  "A live cell with 2 or 3 live neighbours lives on; with fewer it dies of loneliness, with more it dies of overcrowding. A dead cell with exactly 3 live neighbours comes alive."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 25.",
  "Neighbours are the 8 surrounding cells.",
  "Follow-up: what if the board is infinite?"
 ],
 "example": "[[0, 1, 0],\n [0, 0, 1],\n [1, 1, 1],\n [0, 0, 0]]\n→ [[0, 0, 0],\n   [1, 0, 1],\n   [0, 1, 1],\n   [0, 1, 0]]",
 "exampleNote": "Every cell counts neighbours from the old board, which is what makes in-place tricky.",
 "approachCount": 2,
 "best": {
  "time": "O(m·n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Set Matrix Zeroes",
  "url": "/notes/dsa/matrix/set-matrix-zeroes/"
 },
 "next": {
  "title": "Candy Crush",
  "url": "/notes/dsa/matrix/candy-crush/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count from a copy" time="O(m·n)" space="O(m·n)" >}}
<p><b>Idea.</b> keep an untouched copy of the board; count neighbours there and write the next state into the board.</p>

<ol><li>old = board.</li><li>live = sum of the 3 × 3 block in old, minus the cell itself.</li><li>Apply the rules.</li></ol>

```swift
func gameOfLife(_ board: inout [[Int]]) {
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
}
```

<p class="dsa-note">Always correct; costs a second board.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two states in one Int" time="O(m·n)" space="O(1)" >}}
<p><b>Idea.</b> each cell only needs one bit, so keep the current state in bit 0 and write the next state into bit 1. Neighbours read <code>& 1</code>, which ignores bit 1. A final pass shifts right by one.</p>

<ol><li>Count live neighbours with <code>board[i][j] & 1</code>.</li><li>Next is alive → <code>board[r][c] |= 2</code>.</li><li>Afterwards <code>board[r][c] >>= 1</code> everywhere.</li></ol>

```swift
func gameOfLife(_ board: inout [[Int]]) {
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
}
```

<p class="dsa-note">Same idea as markers like −1 / 2 ("was live" / "was dead"), but with plain bit operations.</p><p class="dsa-why"><b>Infinite board:</b> keep a <code>Set</code> of live cells and count neighbours in a dictionary. <b>Swift note:</b> <code>&amp;</code> binds tighter than <code>==</code>, so <code>x &amp; 1 == 1</code> means <code>(x &amp; 1) == 1</code>.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example board · approach 2 (first pass, selected cells)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Cell</th><th>Now</th><th>Live nbrs (& 1)</th><th>Value after pass 1</th></tr></thead><tbody><tr><td>(0, 1)</td><td class=mono>1</td><td class=mono>1</td><td class=mono>1 (dies)</td></tr><tr><td>(1, 0)</td><td class=mono>0</td><td class=mono>3</td><td class=mono>2 (born)</td></tr><tr><td>(1, 2)</td><td class=mono>1</td><td class=mono>3</td><td class=mono>3 (lives)</td></tr><tr class="hit"><td>(2, 1)</td><td class=mono>1</td><td class=mono>3 · (1, 0) reads 2 & 1 = 0</td><td class=mono>3 (lives)</td></tr><tr><td>(3, 1)</td><td class=mono>0</td><td class=mono>3</td><td class=mono>2 (born)</td></tr><tr><td>Pass 2</td><td class=mono></td><td class=mono></td><td class=mono>>>= 1 → [[0,0,0],[1,0,1],[0,1,1],[0,1,0]] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Copy</td><td>O(m·n)</td><td>O(m·n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bit encoding</td><td>O(m·n)</td><td>O(1)</td><td>In-place answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Update all cells at once, in place" → keep the <b>old state in bit 0 and the new state in bit 1</b>, then shift.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × 1 · edges and corners (fewer neighbours) · all dead.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/matrix/set-matrix-zeroes/">#73 Set Matrix Zeroes</a> · <a href="/notes/dsa/matrix/candy-crush/">#723 Candy Crush</a> · #2061 Number of Spaces Cleaning Robot Cleaned</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Count neighbours with & 1; alive next → |= 2; finish with >>= 1. O(m·n), O(1).</p></div></div>
