---
{
 "title": "Spiral Matrix",
 "lc": 54,
 "difficulty": "Medium",
 "tags": [
  "Matrix",
  "Simulation",
  "Boundaries"
 ],
 "chapter": "Matrix",
 "chapterNum": "11",
 "chapterSlug": "matrix",
 "hue": "teal",
 "subtopic": "Matrix traversal",
 "weight": 1,
 "technique": "Walk a side, shrink that side",
 "description": "Return all elements of an m × n matrix in spiral order: along the top row, down the right column, back along the bottom, up the left, then the same again o",
 "problem": [
  "Return all elements of an <code>m × n</code> matrix in spiral order: along the top row, down the right column, back along the bottom, up the left, then the same again one layer in.",
  "Like peeling an onion from the outside: finish the outer ring, then move one layer inward."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 10; −100 ≤ matrix[i][j] ≤ 100.",
  "The matrix need not be square."
 ],
 "example": "[[1, 2, 3],\n [4, 5, 6],\n [7, 8, 9]]\n→ [1, 2, 3, 6, 9, 8, 7, 4, 5]\n\n3 × 4: 1…12 row by row\n→ [1, 2, 3, 4, 8, 12, 11, 10,\n   9, 5, 6, 7]",
 "exampleNote": "Non-square grids are where most bugs show up: a single leftover row or column must not be read twice.",
 "approachCount": 3,
 "best": {
  "time": "O(m·n)",
  "space": "O(1) extra"
 },
 "prev": null,
 "next": {
  "title": "Spiral Matrix II",
  "url": "/notes/dsa/matrix/spiral-matrix-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Peel the top row, rotate the rest" time="O(m·n·min(m, n))" space="O(m·n)" >}}
<p><b>Idea.</b> the top row is always next in spiral order. Take it, then turn what's left 90° counter-clockwise so its next side becomes the new top row.</p>

<ol><li>Append and remove the first row.</li><li>Rotate the remainder counter-clockwise: the last column becomes the first row.</li><li>Repeat until empty.</li></ol>

```swift
func spiralOrder(_ matrix: [[Int]]) -> [Int] {
    var m = matrix, out: [Int] = []
    while !m.isEmpty {
        out += m.removeFirst()
        guard let cols = m.first?.count else { break }
        // counter-clockwise: last column becomes the top row
        m = (0..<cols).reversed().map { c in m.map { $0[c] } }
    }
    return out
}
```

<p class="dsa-note">Short to write, but every rotation copies the rest of the grid.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Direction + visited grid" time="O(m·n)" space="O(m·n)" >}}
<p><b>Idea.</b> walk like a robot: keep going in the current direction, and turn right whenever the next cell is outside the grid or already visited.</p>

<ol><li>Directions right, down, left, up.</li><li>Visit m·n cells; mark each one.</li><li>Blocked ahead → turn right (d = (d + 1) % 4).</li></ol>

```swift
func spiralOrder(_ matrix: [[Int]]) -> [Int] {
    let m = matrix.count, n = matrix[0].count
    let dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]  // R D L U
    let row = [Bool](repeating: false, count: n)
    var seen = [[Bool]](repeating: row, count: m)
    var r = 0, c = 0, d = 0, out: [Int] = []
    for _ in 0..<(m * n) {
        out.append(matrix[r][c])
        seen[r][c] = true
        var nr = r + dirs[d].0, nc = c + dirs[d].1
        if !(0..<m).contains(nr) || !(0..<n).contains(nc)
            || seen[nr][nc] {
            d = (d + 1) % 4  // blocked: turn right
            nr = r + dirs[d].0; nc = c + dirs[d].1
        }
        (r, c) = (nr, nc)
    }
    return out
}
```

<p class="dsa-note">Easy to get right; costs a Bool per cell.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Four shrinking boundaries" time="O(m·n)" space="O(1) extra" >}}
<p><b>Idea.</b> keep top, bottom, left and right. Walk one side, then move that boundary inward. Stop as soon as two boundaries cross.</p>

<ol><li>Top row left→right; top += 1.</li><li>Right column top→bottom; right −= 1.</li><li>Bottom row right→left; bottom −= 1.</li><li>Left column bottom→top; left += 1.</li><li>Check for a crossing after every side.</li></ol>

```swift
func spiralOrder(_ matrix: [[Int]]) -> [Int] {
    var top = 0, bottom = matrix.count - 1
    var left = 0, right = matrix[0].count - 1
    var out: [Int] = []
    while true {
        for c in left...right { out.append(matrix[top][c]) }
        top += 1
        if top > bottom { break }
        for r in top...bottom { out.append(matrix[r][right]) }
        right -= 1
        if left > right { break }
        for c in (left...right).reversed() {
            out.append(matrix[bottom][c])
        }
        bottom -= 1
        if top > bottom { break }
        for r in (top...bottom).reversed() {
            out.append(matrix[r][left])
        }
        left += 1
        if left > right { break }
    }
    return out
}
```

<p class="dsa-note">Checking after every side is what stops a single leftover row or column from being read twice.</p><p class="dsa-why"><b>Swift note:</b> <code>a...b</code> crashes when a &gt; b. The break after each side guarantees every closed range below it is valid.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">3 × 4 grid holding 1…12 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Side</th><th>Cells walked</th><th>Added</th><th>Bounds after</th></tr></thead><tbody><tr><td>Top</td><td class=mono>row 0, c 0…3</td><td class=mono>1 2 3 4</td><td class=mono>top = 1</td></tr><tr><td>Right</td><td class=mono>col 3, r 1…2</td><td class=mono>8 12</td><td class=mono>right = 2</td></tr><tr><td>Bottom</td><td class=mono>row 2, c 2…0</td><td class=mono>11 10 9</td><td class=mono>bottom = 1</td></tr><tr><td>Left</td><td class=mono>col 0, r 1…1</td><td class=mono>5</td><td class=mono>left = 1</td></tr><tr class="hit"><td>Top</td><td class=mono>row 1, c 1…2</td><td class=mono>6 7</td><td class=mono>top = 2 &gt; bottom → stop ✓</td></tr></tbody></table></div>

<p class="dsa-note">Result: 1 2 3 4 8 12 11 10 9 5 6 7.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Peel + rotate</td><td>O(m·n·min)</td><td>O(m·n)</td><td>Quick to write</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Direction + visited</td><td>O(m·n)</td><td>O(m·n)</td><td>Robot-style simulation</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Boundaries</td><td>O(m·n)</td><td>O(1) extra</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Spiral order" or "layer by layer" → <b>four boundaries</b>, check for a crossing after each side.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × n row · m × 1 column · 1 × 1 · m ≠ n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/matrix/spiral-matrix-ii/">#59 Spiral Matrix II</a> · #885 Spiral Matrix III · #2326 Spiral Matrix IV</p></div><div class="tk hue-green"><span class="num">In one line</span><p>top row, right col, bottom row, left col; shrink each side and break when bounds cross. O(m·n), O(1).</p></div></div>
