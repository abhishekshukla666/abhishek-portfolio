---
{
 "title": "Zigzag Conversion",
 "lc": 6,
 "difficulty": "Medium",
 "tags": [
  "Simulation",
  "Index math"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Simulation and string building",
 "weight": 17,
 "technique": "Cycle of 2·rows − 2",
 "description": "Write s in a zigzag over numRows rows (down, then diagonally up, repeat), then read the rows left to right.",
 "problem": [
  "Write <code>s</code> in a zigzag over <code>numRows</code> rows (down, then diagonally up, repeat), then read the rows left to right.",
  "Like writing on a staircase that goes down and back up: each step lands on the next row, and at the top or bottom you turn around."
 ],
 "constraints": [
  "1 ≤ |s| ≤ 1000; 1 ≤ numRows ≤ 1000.",
  "numRows = 1, or numRows ≥ |s| → the string is unchanged."
 ],
 "example": "Input:  s = \"PAYPALISHIRING\", numRows = 3\n\nP   A   H   N\nA P L S I I G\nY   I   R\n\nOutput: \"PAHNAPLSIIGYIR\"",
 "exampleNote": "Row 0, then row 1, then row 2.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n) output only"
 },
 "prev": {
  "title": "Reverse Words in a String",
  "url": "/notes/dsa/arrays-and-strings-basics/reverse-words-in-a-string/"
 },
 "next": {
  "title": "Count and Say",
  "url": "/notes/dsa/arrays-and-strings-basics/count-and-say/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Fill a 2D grid" time="O(rows·n)" space="O(rows·n)" >}}
<p><b>Idea.</b> simulate the drawing on a grid: go down a full column, then up diagonally one column at a time. Read the grid row by row, skipping empty cells.</p>

<ol><li>Down while in a full column.</li><li>At the bottom: up one row, right one column.</li><li>Read rows, skipping blanks.</li></ol>

```swift
func convert(_ s: String, _ numRows: Int) -> String {
    guard numRows > 1 else { return s }
    let a = Array(s)
    let row = [Character?](repeating: nil, count: a.count)
    var grid = Array(repeating: row, count: numRows)
    var r = 0, c = 0
    for ch in a {
        grid[r][c] = ch
        if c % (numRows - 1) == 0 && r < numRows - 1 {
            r += 1          // going down
        } else {
            r -= 1; c += 1  // going up-right
        }
    }
    return String(grid.flatMap { $0.compactMap { $0 } })
}
```

<p class="dsa-note">Mostly empty cells.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="One bucket per row" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> columns don't matter, only which row each character lands on. Append to row buckets, flipping direction at the top and bottom.</p>

<ol><li>Append ch to <code>rows[r]</code>.</li><li>r == 0 → step = +1; last row → step = −1.</li><li>Join the rows.</li></ol>

```swift
func convert(_ s: String, _ numRows: Int) -> String {
    guard numRows > 1 else { return s }
    var rows = Array(repeating: "", count: numRows)
    var r = 0, step = 1
    for ch in s {
        rows[r].append(ch)
        if r == 0 { step = 1 } else if r == numRows - 1 { step = -1 }
        r += step
    }
    return rows.joined()
}
```

<p class="dsa-note">The cleanest simulation.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Jump straight to each index" time="O(n)" space="O(n) output only" >}}
<p><b>Idea.</b> the pattern repeats every <code>cycle = 2·numRows − 2</code> characters. Row r takes index <code>start + r</code> from each cycle, and middle rows also take <code>start + cycle − r</code>.</p>

<ol><li><code>cycle = 2 * numRows - 2</code>.</li><li>For each row, each cycle start: take <code>start + r</code>.</li><li>Middle rows: also <code>start + cycle - r</code>.</li></ol>

```swift
func convert(_ s: String, _ numRows: Int) -> String {
    let a = Array(s), n = a.count
    guard numRows > 1 && numRows < n else { return s }
    let cycle = 2 * numRows - 2
    var out: [Character] = []
    out.reserveCapacity(n)
    for r in 0..<numRows {
        for start in stride(from: 0, to: n, by: cycle) {
            if start + r < n { out.append(a[start + r]) }
            let diag = start + cycle - r  // middle rows only
            if r > 0 && r < numRows - 1 && diag < n {
                out.append(a[diag])
            }
        }
    }
    return String(out)
}
```

<p class="dsa-note">Writes the output directly; no row buffers.</p><p class="dsa-why"><b>Why 2·numRows − 2?</b> Going down visits numRows rows; coming back up visits numRows − 2 more (the top and bottom aren't repeated). Then the pattern starts again.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"PAYPALISHIRING"</code>, numRows = 3 → cycle = 4 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>Indices taken</th><th>Characters</th></tr></thead><tbody><tr><td>0</td><td>0, 4, 8, 12</td><td>P A H N</td></tr><tr><td>1</td><td>1, 3 · 5, 7 · 9, 11 · 13</td><td>A P L S I I G</td></tr><tr><td>2</td><td>2, 6, 10</td><td>Y I R</td></tr><tr class="hit"><td>Result</td><td>—</td><td>PAHNAPLSIIGYIR ✓</td></tr></tbody></table></div>

<p class="dsa-note">Row 1 takes two characters per cycle: start + 1 and start + 3.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>2D grid</td><td>O(rows·n)</td><td>O(rows·n)</td><td>Shows the picture</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Row buckets</td><td>O(n)</td><td>O(n)</td><td>Clean, easy to explain</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Index math</td><td>O(n)</td><td>O(n) output</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Characters laid out in a <b>repeating geometric pattern</b> → find the <b>cycle length</b> and compute indices instead of simulating.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>numRows = 1 → unchanged (cycle would be 0) · numRows ≥ |s| → unchanged · numRows = 2 has no middle rows.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/matrix/spiral-matrix/">#54 Spiral Matrix</a> · <a href="/notes/dsa/matrix/diagonal-traverse/">#498 Diagonal Traverse</a> · #2075 Decode the Slanted Ciphertext</p></div><div class="tk hue-green"><span class="num">In one line</span><p>cycle = 2·rows − 2. Row r takes start + r from each cycle; middle rows also take start + cycle − r. Guard rows = 1. O(n).</p></div></div>
