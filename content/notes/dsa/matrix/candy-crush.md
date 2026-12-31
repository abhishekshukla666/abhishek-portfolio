---
{
 "title": "Candy Crush",
 "lc": 723,
 "difficulty": "Medium",
 "tags": [
  "Matrix",
  "Simulation",
  "Gravity"
 ],
 "chapter": "Matrix",
 "chapterNum": "11",
 "chapterSlug": "matrix",
 "hue": "teal",
 "subtopic": "Matrix transformation",
 "weight": 8,
 "technique": "Mark negative, then drop",
 "description": "A board of candies (positive ints; 0 = empty). Repeat until stable: crush every run of 3+ equal candies in a row or column (all at once), then let candies ",
 "problem": [
  "A board of candies (positive ints; 0 = empty). Repeat until stable: crush every run of 3+ equal candies in a row or column (all at once), then let candies fall down to fill the gaps. Return the stable board.",
  "Runs can cross (an L or T shape crushes all its cells). A drop can create new runs, hence the repetition."
 ],
 "constraints": [
  "3 ≤ m, n ≤ 50; 1 ≤ board[i][j] ≤ 2000.",
  "LeetCode Premium problem."
 ],
 "example": "[[1, 1, 1, 2],\n [3, 2, 2, 2],\n [3, 4, 5, 6]]\n→ [[0, 0, 0, 0],\n   [3, 0, 0, 2],\n   [3, 4, 5, 6]]",
 "exampleNote": "Row 0's three 1s and row 1's three 2s crush together; the 3 and the 2 above the gaps fall.",
 "approachCount": 2,
 "best": {
  "time": "O((m·n)²)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Game of Life",
  "url": "/notes/dsa/matrix/game-of-life/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Collect crush cells in a Set, rebuild columns" time="O((m·n)²)" space="O(m·n)" >}}
<p><b>Idea.</b> first find every cell to crush (into a Set, so crossing runs are fine), then zero them, then rebuild each column with its non-zero candies at the bottom.</p>

<ol><li>Scan rows and columns for 3 equal non-zero cells; insert r · n + c.</li><li>Empty Set → return.</li><li>Zero them; per column, pad zeros above the survivors.</li></ol>

```swift
func candyCrush(_ board: [[Int]]) -> [[Int]] {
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
}
```

<p class="dsa-note">Each round is O(m·n); there can be up to O(m·n) rounds. The Set and column copies cost memory.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Mark with a minus sign, drop with a write pointer" time="O((m·n)²)" space="O(1) extra" >}}
<p><b>Idea.</b> mark a crushed cell by making it negative: abs() still reveals its candy, so runs that cross are still found. Then drop each column with a write pointer from the bottom that keeps only positive values.</p>

<ol><li>Compare abs values; mark a run of 3 as −v.</li><li>Nothing marked → stable, return.</li><li>Each column: copy positives down from the bottom, fill the rest with 0.</li></ol>

```swift
func candyCrush(_ board: [[Int]]) -> [[Int]] {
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
}
```

<p class="dsa-note">Same rounds as before, but no Set and no column copies: everything happens in the board.</p><p class="dsa-why"><b>Why the minus sign works:</b> a cell can belong to a row run and a column run. Marking it 0 straight away would hide it from the second scan; −v keeps the candy readable through abs() until the drop.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example board · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Phase</th><th>Board</th></tr></thead><tbody><tr><td>Row scan</td><td>row 0: 1 1 1 → −1 −1 −1 · row 1: 2 2 2 (c 1…3) → −2 −2 −2</td></tr><tr><td>Column scan</td><td>no vertical run of 3</td></tr><tr><td>Drop col 0</td><td>3, 3 survive → [0, 3, 3]</td></tr><tr><td>Drop col 3</td><td>2, 6 survive → [0, 2, 6]</td></tr><tr class="hit"><td>Round 2</td><td>no runs → stable ✓</td></tr></tbody></table></div>

<p class="dsa-note">Result: [[0,0,0,0],[3,0,0,2],[3,4,5,6]].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set + rebuild</td><td>O((m·n)²)</td><td>O(m·n)</td><td>Easy to reason about</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Negative marks</td><td>O((m·n)²)</td><td>O(1) extra</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Simultaneous" removals that can overlap → <b>mark first (keep the value readable), then apply</b>; gravity → a <b>write pointer from the bottom</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No crush at all · L/T shapes · runs longer than 3 · chain reactions over many rounds.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/matrix/game-of-life/">#289 Game of Life</a> · <a href="/notes/dsa/two-pointers/move-zeroes/">#283 Move Zeroes</a> · #1958 Check if Move is Legal</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Mark runs as −v (compare abs), drop positives with a bottom write pointer, repeat until nothing is marked.</p></div></div>
