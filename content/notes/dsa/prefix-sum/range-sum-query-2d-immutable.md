---
{
 "title": "Range Sum Query 2D - Immutable",
 "lc": 304,
 "difficulty": "Medium",
 "tags": [
  "2D prefix sum",
  "Inclusion–exclusion"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "2D prefix sum",
 "weight": 13,
 "technique": "Four lookups per rectangle",
 "description": "Build NumMatrix(matrix) answering many sumRegion(r1, c1, r2, c2) queries: the sum of the rectangle with those corners (inclusive), each in O(1).",
 "problem": [
  "Build <code>NumMatrix(matrix)</code> answering many <code>sumRegion(r1, c1, r2, c2)</code> queries: the sum of the rectangle with those corners (inclusive), each in O(1).",
  "Like the 1D odometer trick in two directions: precompute the total of every top-left rectangle, then combine four of them."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 200; up to 10⁴ queries.",
  "The matrix never changes."
 ],
 "example": "sumRegion(2, 1, 4, 3) → 8\nsumRegion(1, 1, 2, 2) → 11\nsumRegion(1, 2, 2, 4) → 12",
 "exampleNote": "On LeetCode's 5 × 5 example matrix.",
 "approachCount": 3,
 "best": {
  "time": "O(1) per query",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Increment Submatrices by One",
  "url": "/notes/dsa/prefix-sum/increment-submatrices-by-one/"
 },
 "next": {
  "title": "Matrix Block Sum",
  "url": "/notes/dsa/prefix-sum/matrix-block-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Loop over the rectangle" time="O(m · n) per query" space="O(1)" >}}
<p><b>Idea.</b> add up every cell in the rectangle each time.</p>

<ol><li>Two loops over rows and columns.</li></ol>

```swift
class NumMatrix {
    private let m: [[Int]]
    init(_ matrix: [[Int]]) { m = matrix }

    func sumRegion(_ r1: Int, _ c1: Int,
                   _ r2: Int, _ c2: Int) -> Int {
        (r1...r2).reduce(0) { $0 + m[$1][c1...c2].reduce(0, +) }
    }
}
```

<p class="dsa-note">4 × 10⁸ steps at the limits.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix sums per row" time="O(m) per query" space="O(m · n)" >}}
<p><b>Idea.</b> give each row its own prefix sums; a rectangle is one subtraction per row.</p>

<ol><li>rows[r][c + 1] = rows[r][c] + matrix[r][c].</li><li>Sum rows[r][c2 + 1] − rows[r][c1] over r1…r2.</li></ol>

```swift
class NumMatrix {
    private var rows: [[Int]] = []
    init(_ matrix: [[Int]]) {
        for row in matrix {
            var p = [0]
            for x in row { p.append(p.last! + x) }
            rows.append(p)
        }
    }

    func sumRegion(_ r1: Int, _ c1: Int,
                   _ r2: Int, _ c2: Int) -> Int {
        (r1...r2).reduce(0) { $0 + rows[$1][c2 + 1] - rows[$1][c1] }
    }
}
```

<p class="dsa-note">1D prefix sums, one dimension at a time.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="2D prefix sums" time="O(1) per query" space="O(m · n)" >}}
<p><b>Idea.</b> P[r][c] = sum of the top-left r × c block. Build it with up + left − diagonal; a rectangle is the big block minus the strip above, minus the strip to the left, plus the corner subtracted twice.</p>

<ol><li>P[r + 1][c + 1] = cell + P[r][c + 1] + P[r + 1][c] − P[r][c].</li><li>Answer = P[r2+1][c2+1] − P[r1][c2+1] − P[r2+1][c1] + P[r1][c1].</li></ol>

```swift
class NumMatrix {
    private var p: [[Int]]
    init(_ matrix: [[Int]]) {
        let m = matrix.count, n = matrix[0].count
        p = Array(repeating: [Int](repeating: 0, count: n + 1),
                  count: m + 1)
        for r in 0..<m {
            for c in 0..<n {
                p[r + 1][c + 1] = matrix[r][c] + p[r][c + 1]
                                + p[r + 1][c] - p[r][c]
            }
        }
    }

    func sumRegion(_ r1: Int, _ c1: Int,
                   _ r2: Int, _ c2: Int) -> Int {
        p[r2 + 1][c2 + 1] - p[r1][c2 + 1]
            - p[r2 + 1][c1] + p[r1][c1]
    }
}
```

<p class="dsa-note">The extra row and column of zeros remove all edge cases.</p><p class="dsa-why"><b>Draw it once:</b> the four terms are the whole top-left block, the part above the rectangle, the part to its left, and their overlap (removed twice, so added back).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">sumRegion(2, 1, 4, 3) on the example · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Term</th><th>Block</th><th>Value</th></tr></thead><tbody><tr><td>P[5][4]</td><td>rows 0–4, cols 0–3</td><td>38</td></tr><tr><td>− P[2][4]</td><td>rows 0–1, cols 0–3</td><td>24</td></tr><tr><td>− P[5][1]</td><td>rows 0–4, col 0</td><td>14</td></tr><tr><td>+ P[2][1]</td><td>rows 0–1, col 0</td><td>8</td></tr><tr class="hit"><td>Result</td><td></td><td>38 − 24 − 14 + 8 = 8 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Matrix rows: [3,0,1,4,2] [5,6,3,2,1] [1,2,0,1,5] [4,1,0,1,7] [1,0,3,0,5].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Loop per query</td><td>O(m · n)</td><td>O(1)</td><td>Few queries</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Row prefix sums</td><td>O(m)</td><td>O(m · n)</td><td>Halfway</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>2D prefix sums</td><td>O(1)</td><td>O(m · n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Many <b>rectangle-sum queries</b> → 2D prefix sums with a zero border; four lookups per query.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single cell · full matrix · first row / column (the zero border handles them) · negatives.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/range-sum-query-immutable/">#303 Range Sum Query - Immutable</a> · <a href="/notes/dsa/prefix-sum/matrix-block-sum/">#1314 Matrix Block Sum</a> · <a href="/notes/dsa/advanced-data-structures/range-sum-query-2d-mutable/">#308 Range Sum Query 2D - Mutable</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>P[r+1][c+1] = cell + up + left − diagonal; query = P[r2+1][c2+1] − P[r1][c2+1] − P[r2+1][c1] + P[r1][c1].</p></div></div>
