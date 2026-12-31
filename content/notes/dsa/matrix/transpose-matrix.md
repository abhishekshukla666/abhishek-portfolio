---
{
 "title": "Transpose Matrix",
 "lc": 867,
 "difficulty": "Easy",
 "tags": [
  "Matrix",
  "Index swap"
 ],
 "chapter": "Matrix",
 "chapterNum": "11",
 "chapterSlug": "matrix",
 "hue": "teal",
 "subtopic": "Matrix transformation",
 "weight": 4,
 "technique": "out[c][r] = matrix[r][c]",
 "description": "Return the transpose of an m × n matrix: rows become columns, so the result is n × m.",
 "problem": [
  "Return the transpose of an <code>m × n</code> matrix: rows become columns, so the result is <code>n × m</code>.",
  "Flip the grid over its main diagonal (top-left to bottom-right): the cell at (r, c) moves to (c, r)."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 1000; m · n ≤ 10⁵.",
  "Not necessarily square, so a new matrix is needed."
 ],
 "example": "[[1, 2, 3],\n [4, 5, 6]]\n→ [[1, 4],\n   [2, 5],\n   [3, 6]]",
 "exampleNote": "A 2 × 3 input gives a 3 × 2 output.",
 "approachCount": 2,
 "best": {
  "time": "O(m·n)",
  "space": "O(m·n) output"
 },
 "prev": {
  "title": "Diagonal Traverse",
  "url": "/notes/dsa/matrix/diagonal-traverse/"
 },
 "next": {
  "title": "Rotate Image",
  "url": "/notes/dsa/matrix/rotate-image/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Allocate n × m and copy each cell" time="O(m·n)" space="O(m·n) output" >}}
<p><b>Idea.</b> build an n × m grid of zeros and write each value to its flipped position.</p>

<ol><li>out = n rows of m zeros.</li><li>out[c][r] = matrix[r][c].</li></ol>

```swift
func transpose(_ matrix: [[Int]]) -> [[Int]] {
    let m = matrix.count, n = matrix[0].count
    var out = Array(repeating: Array(repeating: 0, count: m),
                    count: n)
    for r in 0..<m {
        for c in 0..<n { out[c][r] = matrix[r][c] }
    }
    return out
}
```

<p class="dsa-note">Every cell is visited once; the output is the only extra memory.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Column c becomes row c" time="O(m·n)" space="O(m·n) output" >}}
<p><b>Idea.</b> row c of the answer is column c of the input, read top to bottom, which is one map per column.</p>

<ol><li>For each column index c, map every row to row[c].</li></ol>

```swift
func transpose(_ matrix: [[Int]]) -> [[Int]] {
    matrix[0].indices.map { c in matrix.map { $0[c] } }
}
```

<p class="dsa-note">Same cost, one expression, and no zero-filled grid first.</p><p class="dsa-why"><b>Square follow-up:</b> transpose in place by swapping (i, j) with (j, i) for j &gt; i only; swapping the whole grid would undo itself. This is step one of Rotate Image.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[[1, 2, 3], [4, 5, 6]]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>c</th><th>Column c, top to bottom</th><th>Becomes</th></tr></thead><tbody><tr><td>0</td><td>1, 4</td><td>row 0 = [1, 4]</td></tr><tr><td>1</td><td>2, 5</td><td>row 1 = [2, 5]</td></tr><tr class="hit"><td>2</td><td>3, 6</td><td>row 2 = [3, 6] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Result is 3 × 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Copy each cell</td><td>O(m·n)</td><td>O(m·n)</td><td>Explicit indices</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Map columns</td><td>O(m·n)</td><td>O(m·n)</td><td>Idiomatic Swift</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Rows become columns" → <b>out[c][r] = in[r][c]</b>; in place only when square, swapping j &gt; i.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × n → n × 1 · square · 1 × 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/matrix/rotate-image/">#48 Rotate Image</a> · #566 Reshape the Matrix · #1886 Determine Whether Matrix Can Be Obtained by Rotation</p></div><div class="tk hue-green"><span class="num">In one line</span><p>out[c][r] = matrix[r][c], or matrix[0].indices.map { c in matrix.map { $0[c] } }. O(m·n).</p></div></div>
