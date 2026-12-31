---
{
 "title": "Rotate Image",
 "lc": 48,
 "difficulty": "Medium",
 "tags": [
  "Matrix",
  "In place",
  "Transpose + reverse"
 ],
 "chapter": "Matrix",
 "chapterNum": "11",
 "chapterSlug": "matrix",
 "hue": "teal",
 "subtopic": "Matrix transformation",
 "weight": 5,
 "technique": "Transpose, then reverse each row",
 "description": "Rotate an n × n matrix 90° clockwise, in place: no second matrix.",
 "problem": [
  "Rotate an <code>n × n</code> matrix 90° clockwise, <b>in place</b>: no second matrix.",
  "The cell at (r, c) moves to (c, n − 1 − r). That move is a flip over the diagonal (transpose) followed by a left-right mirror."
 ],
 "constraints": [
  "1 ≤ n ≤ 20; −1000 ≤ matrix[i][j] ≤ 1000.",
  "The signature is <code>inout</code>; allocating another n × n matrix is not allowed."
 ],
 "example": "[[1, 2, 3],\n [4, 5, 6],\n [7, 8, 9]]\n→ [[7, 4, 1],\n   [8, 5, 2],\n   [9, 6, 3]]",
 "exampleNote": "The first column, read bottom-up (7 4 1), becomes the first row.",
 "approachCount": 3,
 "best": {
  "time": "O(n²)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Transpose Matrix",
  "url": "/notes/dsa/matrix/transpose-matrix/"
 },
 "next": {
  "title": "Set Matrix Zeroes",
  "url": "/notes/dsa/matrix/set-matrix-zeroes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Rotate into a copy" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> write each value to its rotated spot in a second grid, then copy it back.</p>

<ol><li>out[c][n − 1 − r] = matrix[r][c].</li><li>matrix = out.</li></ol>

```swift
func rotate(_ matrix: inout [[Int]]) {
    let n = matrix.count
    var out = matrix
    for r in 0..<n {
        for c in 0..<n { out[c][n - 1 - r] = matrix[r][c] }
    }
    matrix = out
}
```

<p class="dsa-note">Breaks the in-place rule, but the index formula is worth knowing.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Transpose, then reverse each row" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> transposing sends (r, c) to (c, r); mirroring each row then sends (c, r) to (c, n − 1 − r), which is exactly the 90° clockwise move.</p>

<ol><li>Swap (i, j) with (j, i) for every j &gt; i.</li><li>Reverse every row.</li></ol>

```swift
func rotate(_ matrix: inout [[Int]]) {
    let n = matrix.count
    for i in 0..<n {
        for j in (i + 1)..<n {  // upper triangle only
            (matrix[i][j], matrix[j][i]) =
                (matrix[j][i], matrix[i][j])
        }
    }
    for i in 0..<n { matrix[i].reverse() }
}
```

<p class="dsa-note">Two simple passes that are easy to explain. For counter-clockwise, reverse each column instead (or reverse the rows first, then transpose).</p><p class="dsa-why"><b>Swift note:</b> <code>swap(&amp;matrix[i][j], &amp;matrix[j][i])</code> is an exclusivity error, because it takes two inout accesses to the same array. Tuple assignment reads both values first, so it's allowed.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Four-way cycle, layer by layer" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> each cell belongs to a cycle of four (top → right → bottom → left). Save the top one, then shift the other three along. Do this for every cell in the top edge of each layer.</p>

<ol><li>Layers 0…n/2 − 1; first = layer, last = n − 1 − layer.</li><li>For i in first..&lt;last, off = i − first.</li><li>left → top, bottom → left, right → bottom, saved top → right.</li></ol>

```swift
func rotate(_ matrix: inout [[Int]]) {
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
}
```

<p class="dsa-note">Each cell is moved exactly once (no double pass), but the indices take care.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">3 × 3, values 1…9 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Grid</th></tr></thead><tbody><tr><td>Start</td><td class=mono>[1 2 3] [4 5 6] [7 8 9]</td></tr><tr><td>Swap (0,1)↔(1,0), (0,2)↔(2,0), (1,2)↔(2,1)</td><td class=mono>[1 4 7] [2 5 8] [3 6 9]</td></tr><tr class="hit"><td>Reverse each row</td><td class=mono>[7 4 1] [8 5 2] [9 6 3] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Only the three pairs above the diagonal are swapped; the diagonal stays put.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Copy</td><td>O(n²)</td><td>O(n²)</td><td>Not in place</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Transpose + reverse</td><td>O(n²)</td><td>O(1)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Four-way cycle</td><td>O(n²)</td><td>O(1)</td><td>One move per cell</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rotate a square grid in place → <b>transpose + reverse rows</b> (clockwise) or <b>reverse rows + transpose</b> (counter-clockwise).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · n = 2 · odd n (centre fixed) · rotating 180° = reverse rows and each row.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/matrix/transpose-matrix/">#867 Transpose Matrix</a> · #1886 Determine Whether Matrix Can Be Obtained by Rotation · <a href="/notes/dsa/arrays-and-strings-basics/rotate-array/">#189 Rotate Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Swap (i, j) with (j, i) for j &gt; i, then reverse each row. O(n²), O(1).</p></div></div>
