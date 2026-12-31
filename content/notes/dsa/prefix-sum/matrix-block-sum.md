---
{
 "title": "Matrix Block Sum",
 "lc": 1314,
 "difficulty": "Medium",
 "tags": [
  "2D prefix sum",
  "Clamped rectangles"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "2D prefix sum",
 "weight": 14,
 "technique": "Clamp the block, then four lookups",
 "description": "For every cell (i, j), return the sum of all cells within distance k in both directions: rows i − k…i + k and columns j − k…j + k, clipped to the matrix.",
 "problem": [
  "For every cell (i, j), return the sum of all cells within distance k in both directions: rows i − k…i + k and columns j − k…j + k, clipped to the matrix.",
  "Like blurring a photo with a k-wide box: each output pixel is the total of a square around it. 2D prefix sums make every square one O(1) lookup."
 ],
 "constraints": [
  "1 ≤ m, n, k ≤ 100."
 ],
 "example": "mat = [[1, 2, 3],\n       [4, 5, 6],\n       [7, 8, 9]], k = 1\n→ [[12, 21, 16],\n   [27, 45, 33],\n   [24, 39, 28]]",
 "exampleNote": "The centre sees the whole matrix: 45.",
 "approachCount": 3,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Range Sum Query 2D - Immutable",
  "url": "/notes/dsa/prefix-sum/range-sum-query-2d-immutable/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sum each block directly" time="O(m · n · k²)" space="O(1) extra" >}}
<p><b>Idea.</b> for every cell, loop over its clamped block.</p>

<ol><li>Clamp the rows and columns.</li><li>Two loops to sum.</li></ol>

```swift
func matrixBlockSum(_ mat: [[Int]], _ k: Int) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    var out = Array(repeating: [Int](repeating: 0, count: n),
                    count: m)
    for i in 0..<m {
        for j in 0..<n {
            for r in max(0, i - k)...min(m - 1, i + k) {
                for c in max(0, j - k)...min(n - 1, j + k) {
                    out[i][j] += mat[r][c]
                }
            }
        }
    }
    return out
}
```

<p class="dsa-note">10⁸ steps at the limits.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix sums per row" time="O(m · n · k)" space="O(m · n)" >}}
<p><b>Idea.</b> each row's part of the block is one subtraction from that row's prefix sums.</p>

<ol><li>Row prefix sums.</li><li>For each cell, add one row-difference per row of its block.</li></ol>

```swift
func matrixBlockSum(_ mat: [[Int]], _ k: Int) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    let rows = mat.map { row in
        row.reduce(into: [0]) { $0.append($0.last! + $1) }
    }
    var out = Array(repeating: [Int](repeating: 0, count: n),
                    count: m)
    for i in 0..<m {
        for j in 0..<n {
            let lo = max(0, j - k), hi = min(n, j + k + 1)
            for r in max(0, i - k)...min(m - 1, i + k) {
                out[i][j] += rows[r][hi] - rows[r][lo]
            }
        }
    }
    return out
}
```

<p class="dsa-note">Removes one dimension of looping.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="2D prefix sums" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> build P once, then each clamped block is the four-lookup formula from Range Sum Query 2D.</p>

<ol><li>Build P with a zero border.</li><li>Clamp r1, c1, r2, c2 to the matrix.</li><li>Four lookups per cell.</li></ol>

```swift
func matrixBlockSum(_ mat: [[Int]], _ k: Int) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    var p = Array(repeating: [Int](repeating: 0, count: n + 1),
                  count: m + 1)
    for r in 0..<m {
        for c in 0..<n {
            p[r + 1][c + 1] = mat[r][c] + p[r][c + 1]
                            + p[r + 1][c] - p[r][c]
        }
    }
    return (0..<m).map { i in
        (0..<n).map { j in
            let r1 = max(0, i - k), c1 = max(0, j - k)
            let r2 = min(m - 1, i + k), c2 = min(n - 1, j + k)
            return p[r2 + 1][c2 + 1] - p[r1][c2 + 1]
                 - p[r2 + 1][c1] + p[r1][c1]
        }
    }
}
```

<p class="dsa-note">Independent of k.</p><p class="dsa-why"><b>Clamping is the whole trick:</b> blocks near the edges are just smaller rectangles. Clamp the corners into the matrix and reuse the formula unchanged.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the 3 × 3 example, k = 1 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Cell</th><th>Clamped block</th><th>Lookup</th><th>Sum</th></tr></thead><tbody><tr><td>(0, 0)</td><td class=mono>rows 0–1, cols 0–1</td><td class=mono>P[2][2]</td><td class=mono>12</td></tr><tr><td>(1, 1)</td><td class=mono>rows 0–2, cols 0–2</td><td class=mono>P[3][3]</td><td class=mono>45</td></tr><tr class="hit"><td>(2, 2)</td><td class=mono>rows 1–2, cols 1–2</td><td class=mono>P[3][3] − P[1][3] − P[3][1] + P[1][1] = 45 − 6 − 12 + 1</td><td class=mono>28 ✓</td></tr></tbody></table></div>

<p class="dsa-note">P rows: [0,0,0,0] [0,1,3,6] [0,5,12,21] [0,12,27,45].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sum each block</td><td>O(m · n · k²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Row prefix sums</td><td>O(m · n · k)</td><td>O(m · n)</td><td>Halfway</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>2D prefix sums</td><td>O(m · n)</td><td>O(m · n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Box sums around every cell → 2D prefix sums with <b>clamped</b> corners.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k larger than the matrix (every block is the whole matrix) · 1 × n or m × 1 · corners.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/range-sum-query-2d-immutable/">#304 Range Sum Query 2D - Immutable</a> · #1292 Maximum Side Length of a Square with Sum ≤ Threshold · <a href="/notes/dsa/grid-dp/maximal-square/">#221 Maximal Square</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Build P; for each cell clamp r1, c1, r2, c2; answer = four-lookup formula. O(m · n).</p></div></div>
