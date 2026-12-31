---
{
 "title": "Spiral Matrix II",
 "lc": 59,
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
 "weight": 2,
 "technique": "Same walk, write instead of read",
 "description": "Given n, build an n × n matrix filled with 1…n² in spiral order.",
 "problem": [
  "Given n, build an <code>n × n</code> matrix filled with 1…n² in spiral order.",
  "Spiral Matrix in reverse: instead of reading cells along the spiral, write a counter into them."
 ],
 "constraints": [
  "1 ≤ n ≤ 20."
 ],
 "example": "n = 3\n→ [[1, 2, 3],\n   [8, 9, 4],\n   [7, 6, 5]]\n\nn = 1 → [[1]]",
 "exampleNote": "The counter runs 1…n² while the walk circles inward.",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Spiral Matrix",
  "url": "/notes/dsa/matrix/spiral-matrix/"
 },
 "next": {
  "title": "Diagonal Traverse",
  "url": "/notes/dsa/matrix/diagonal-traverse/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Direction + the grid as its own visited mark" time="O(n²)" space="O(1) extra" >}}
<p><b>Idea.</b> an empty cell holds 0, so the grid itself shows where you've been. Walk; turn right when the next cell is outside or already filled.</p>

<ol><li>Write k into (r, c).</li><li>Look ahead; outside or non-zero → turn right.</li><li>Step.</li></ol>

```swift
func generateMatrix(_ n: Int) -> [[Int]] {
    var m = Array(repeating: Array(repeating: 0, count: n),
                  count: n)
    let dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    var r = 0, c = 0, d = 0
    for k in 1...(n * n) {
        m[r][c] = k
        let nr = r + dirs[d].0, nc = c + dirs[d].1
        let ok = (0..<n).contains(nr) && (0..<n).contains(nc)
        if !ok || m[nr][nc] != 0 {
            d = (d + 1) % 4  // blocked: turn right
        }
        r += dirs[d].0; c += dirs[d].1
    }
    return m
}
```

<p class="dsa-note">No separate visited array: the output doubles as one.</p><p class="dsa-why"><b>Swift note:</b> <code>Array(repeating: Array(repeating: 0, count: n), count: n)</code> gives n independent rows, because arrays are values. (Python's <code>[[0] * n] * n</code> famously aliases one row.)</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Four shrinking boundaries" time="O(n²)" space="O(1) extra" >}}
<p><b>Idea.</b> the Spiral Matrix boundary walk, writing k += 1 into each cell instead of reading it.</p>

<ol><li>Top row, right column, bottom row, left column.</li><li>Shrink the side just walked.</li><li>Break when two boundaries cross.</li></ol>

```swift
func generateMatrix(_ n: Int) -> [[Int]] {
    var m = Array(repeating: Array(repeating: 0, count: n),
                  count: n)
    var top = 0, bottom = n - 1, left = 0, right = n - 1
    var k = 1
    while true {
        for c in left...right { m[top][c] = k; k += 1 }
        top += 1
        if top > bottom { break }
        for r in top...bottom { m[r][right] = k; k += 1 }
        right -= 1
        if left > right { break }
        for c in (left...right).reversed() {
            m[bottom][c] = k; k += 1
        }
        bottom -= 1
        if top > bottom { break }
        for r in (top...bottom).reversed() {
            m[r][left] = k; k += 1
        }
        left += 1
        if left > right { break }
    }
    return m
}
```

<p class="dsa-note">No look-ahead and no zero check, just four loops per layer.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Side</th><th>Cells</th><th>Written</th><th>Bounds after</th></tr></thead><tbody><tr><td>Top</td><td class=mono>row 0, c 0…2</td><td class=mono>1 2 3</td><td class=mono>top = 1</td></tr><tr><td>Right</td><td class=mono>col 2, r 1…2</td><td class=mono>4 5</td><td class=mono>right = 1</td></tr><tr><td>Bottom</td><td class=mono>row 2, c 1…0</td><td class=mono>6 7</td><td class=mono>bottom = 1</td></tr><tr><td>Left</td><td class=mono>col 0, r 1…1</td><td class=mono>8</td><td class=mono>left = 1</td></tr><tr class="hit"><td>Top</td><td class=mono>row 1, c 1…1</td><td class=mono>9</td><td class=mono>top = 2 &gt; bottom → stop ✓</td></tr></tbody></table></div>

<p class="dsa-note">The centre cell is the last top-row walk of length 1.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Direction + grid</td><td>O(n²)</td><td>O(1) extra</td><td>Reuses the output</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Boundaries</td><td>O(n²)</td><td>O(1) extra</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Fill 1…n² in spiral order" → the <b>same boundary walk</b>, writing a counter.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · even n (no single centre cell) · odd n (centre filled last).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/matrix/spiral-matrix/">#54 Spiral Matrix</a> · #885 Spiral Matrix III · #2326 Spiral Matrix IV</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Boundary walk with k += 1 into each cell; break when bounds cross. O(n²).</p></div></div>
