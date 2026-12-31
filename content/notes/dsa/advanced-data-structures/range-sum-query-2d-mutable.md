---
{
 "title": "Range Sum Query 2D - Mutable",
 "lc": 308,
 "difficulty": "Medium",
 "tags": [
  "2-D Fenwick tree",
  "Prefix sums"
 ],
 "chapter": "Advanced Data Structures",
 "chapterNum": "33",
 "chapterSlug": "advanced-data-structures",
 "hue": "blue",
 "subtopic": "Fenwick and segment trees",
 "weight": 2,
 "technique": "A Fenwick tree of Fenwick trees",
 "description": "Support update(row, col, val) and sumRegion(row1, col1, row2, col2) on a matrix.",
 "problem": [
  "Support <code>update(row, col, val)</code> and <code>sumRegion(row1, col1, row2, col2)</code> on a matrix.",
  "A 2-D Fenwick tree nests the 1-D walk: the outer loop walks rows by lowest bit, the inner loop walks columns. A rectangle sum then comes from four prefix sums by inclusion–exclusion."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 200; at most 5000 calls; −1000 ≤ values ≤ 1000."
 ],
 "example": "matrix = [[3,0,1,4,2], [5,6,3,2,1], [1,2,0,1,5], [4,1,0,1,7], [1,0,3,0,5]]\nsumRegion(2, 1, 4, 3) → 8\nupdate(3, 2, 2)\nsumRegion(2, 1, 4, 3) → 10",
 "exampleNote": "The region is rows 2–4, columns 1–3.",
 "approachCount": 2,
 "best": {
  "time": "O(log m · log n) both",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Range Sum Query - Mutable",
  "url": "/notes/dsa/advanced-data-structures/range-sum-query-mutable/"
 },
 "next": {
  "title": "Count of Smaller Numbers After Self",
  "url": "/notes/dsa/advanced-data-structures/count-of-smaller-numbers-after-self/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Prefix sums per row" time="update O(n), query O(m)" space="O(m · n)" >}}
<p><b>Idea.</b> each row keeps its own prefix sums. An update fixes one row's prefixes; a query adds one difference per row.</p>

<ol><li>pre[r][c + 1] = sum of row r up to c.</li><li>update: add the change to pre[row][col + 1…].</li><li>query: Σ over rows of pre[r][c2 + 1] − pre[r][c1].</li></ol>

```swift
class NumMatrix {
    private var a: [[Int]]
    private var pre: [[Int]]        // pre[r][c + 1] = row r up to c

    init(_ matrix: [[Int]]) {
        a = matrix
        pre = matrix.map { row in
            row.reduce(into: [0]) { $0.append($0.last! + $1) }
        }
    }

    func update(_ row: Int, _ col: Int, _ val: Int) {
        let d = val - a[row][col]
        a[row][col] = val
        for c in (col + 1)..<pre[row].count { pre[row][c] += d }
    }

    func sumRegion(_ r1: Int, _ c1: Int, _ r2: Int, _ c2: Int) -> Int {
        (r1...r2).reduce(0) { $0 + pre[$1][c2 + 1] - pre[$1][c1] }
    }
}
```

<p class="dsa-note">200 steps per call: perfectly fine at these limits.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="2-D Fenwick tree" time="O(log m · log n) both" space="O(m · n)" >}}
<p><b>Idea.</b> tree[i][j] covers a block of rows ending at i and columns ending at j. Update and prefix both run the 1-D walk twice, nested.</p>

<ol><li>update: d = val − old; for i up the rows, for j up the columns: tree[i][j] += d.</li><li>prefix(r, c) = sum of [0, r) × [0, c).</li><li>region = P(r2 + 1, c2 + 1) − P(r1, c2 + 1) − P(r2 + 1, c1) + P(r1, c1).</li></ol>

```swift
class NumMatrix {
    private var tree: [[Int]], a: [[Int]]
    private let m: Int, n: Int

    init(_ matrix: [[Int]]) {
        m = matrix.count; n = matrix[0].count
        a = [[Int]](repeating: [Int](repeating: 0, count: n), count: m)
        tree = [[Int]](repeating: [Int](repeating: 0, count: n + 1),
                       count: m + 1)
        for r in 0..<m {
            for c in 0..<n { update(r, c, matrix[r][c]) }
        }
    }

    func update(_ row: Int, _ col: Int, _ val: Int) {
        let d = val - a[row][col]
        a[row][col] = val
        var i = row + 1
        while i <= m {
            var j = col + 1
            while j <= n { tree[i][j] += d; j += j & -j }
            i += i & -i
        }
    }

    private func prefix(_ row: Int, _ col: Int) -> Int {
        var s = 0, i = row              // [0, row) x [0, col)
        while i > 0 {
            var j = col
            while j > 0 { s += tree[i][j]; j -= j & -j }
            i -= i & -i
        }
        return s
    }

    func sumRegion(_ r1: Int, _ c1: Int, _ r2: Int, _ c2: Int) -> Int {
        prefix(r2 + 1, c2 + 1) - prefix(r1, c2 + 1)
            - prefix(r2 + 1, c1) + prefix(r1, c1)
    }
}
```

<p class="dsa-note">Scales to large grids with many updates.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">sumRegion(2, 1, 4, 3) on the example · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>Columns 1–3</th><th>Sum</th></tr></thead><tbody><tr><td>2</td><td>2 + 0 + 1</td><td>3</td></tr><tr><td>3</td><td>1 + 0 + 1</td><td>2</td></tr><tr><td>4</td><td>0 + 3 + 0</td><td>3</td></tr><tr class="hit"><td>total</td><td>—</td><td>8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Row prefix sums</td><td>O(n) / O(m)</td><td>O(m·n)</td><td>Small grids</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>2-D Fenwick</td><td>O(log m·log n)</td><td>O(m·n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rectangle sums on a grid <b>with updates</b> → 2-D Fenwick tree and four-prefix inclusion–exclusion.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single cell region · update to the same value · build by calling update for each cell.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/range-sum-query-2d-immutable/">#304 Range Sum Query 2D - Immutable</a> · <a href="/notes/dsa/advanced-data-structures/range-sum-query-mutable/">#307 Range Sum Query - Mutable</a> · <a href="/notes/dsa/prefix-sum/increment-submatrices-by-one/">#2536 Increment Submatrices by One</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Nested lowbit walks; region = P(r2+1, c2+1) − P(r1, c2+1) − P(r2+1, c1) + P(r1, c1).</p></div></div>
