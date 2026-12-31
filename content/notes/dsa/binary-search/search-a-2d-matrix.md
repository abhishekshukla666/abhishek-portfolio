---
{
 "title": "Search a 2D Matrix",
 "lc": 74,
 "difficulty": "Medium",
 "tags": [
  "Matrix as array",
  "Index mapping"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search on matrix",
 "weight": 18,
 "technique": "Index k ↔ (k / n, k % n)",
 "description": "Each row is sorted, and each row's first value is greater than the previous row's last. Is target in the matrix? O(log(m · n)).",
 "problem": [
  "Each row is sorted, and each row's first value is greater than the previous row's last. Is <code>target</code> in the matrix? O(log(m · n)).",
  "Read row by row, the matrix is one long sorted list. Binary search that list, turning each index back into a row and column."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 100."
 ],
 "example": "[[1, 3, 5, 7],\n [10, 11, 16, 20],\n [23, 30, 34, 60]], target = 3\n→ true\ntarget = 13 → false",
 "exampleNote": "Index 5 in the flat list is row 5 / 4 = 1, column 5 % 4 = 1.",
 "approachCount": 3,
 "best": {
  "time": "O(log(m · n))",
  "space": "O(1)"
 },
 "prev": {
  "title": "Split Array Largest Sum",
  "url": "/notes/dsa/binary-search/split-array-largest-sum/"
 },
 "next": {
  "title": "Search a 2D Matrix II",
  "url": "/notes/dsa/binary-search/search-a-2d-matrix-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan every cell" time="O(m · n)" space="O(1)" >}}
<p><b>Idea.</b> check each row.</p>

<ol><li>contains(target) on each row.</li></ol>

```swift
func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    matrix.contains { $0.contains(target) }
}
```

<p class="dsa-note">Ignores the order.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Find the row, then search it" time="O(log m + log n)" space="O(1)" >}}
<p><b>Idea.</b> binary search the last row whose first value ≤ target, then binary search inside that row.</p>

<ol><li>Row search (last true, mid rounded up).</li><li>Column search in that row.</li></ol>

```swift
func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    var lo = 0, hi = matrix.count - 1
    while lo < hi {  // last row with first value <= target
        let mid = lo + (hi - lo + 1) / 2
        if matrix[mid][0] <= target { lo = mid } else { hi = mid - 1 }
    }
    let row = matrix[lo]
    var l = 0, r = row.count - 1
    while l <= r {
        let mid = l + (r - l) / 2
        if row[mid] == target { return true }
        if row[mid] < target { l = mid + 1 } else { r = mid - 1 }
    }
    return false
}
```

<p class="dsa-note">Two small searches.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One search over the flattened index" time="O(log(m · n))" space="O(1)" >}}
<p><b>Idea.</b> treat indices 0…m·n − 1 as one sorted array; cell k is matrix[k / n][k % n].</p>

<ol><li>lo = 0, hi = m · n − 1.</li><li>value = matrix[mid / n][mid % n].</li><li>Plain binary search.</li></ol>

```swift
func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    let m = matrix.count, n = matrix[0].count
    var lo = 0, hi = m * n - 1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        let value = matrix[mid / n][mid % n]  // row, column
        if value == target { return true }
        if value < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    return false
}
```

<p class="dsa-note">No copying; just index arithmetic.</p><p class="dsa-why"><b>Row-major order:</b> cell (r, c) is at flat index r · n + c, so index k maps back to (k / n, k % n). The same mapping turns any grid into a 1D array.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example, target = 3 · approach 3 (n = 4)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>(r, c)</th><th>Value</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>11</td><td>5</td><td>(1, 1)</td><td>11</td><td>hi = 4</td></tr><tr><td>0</td><td>4</td><td>2</td><td>(0, 2)</td><td>5</td><td>hi = 1</td></tr><tr><td>0</td><td>1</td><td>0</td><td>(0, 0)</td><td>1</td><td>lo = 1</td></tr><tr class="hit"><td>1</td><td>1</td><td>1</td><td>(0, 1)</td><td>3</td><td>found ✓</td></tr></tbody></table></div>

<p class="dsa-note">Four probes over 12 cells.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan</td><td>O(m · n)</td><td>O(1)</td><td>Unsorted grid</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Row, then column</td><td>O(log m + log n)</td><td>O(1)</td><td>Two searches</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Flattened index</td><td>O(log(m · n))</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A matrix that's <b>sorted end to end</b> (row by row) → one binary search with k ↔ (k / n, k % n).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single row or column · target smaller than everything · target bigger than everything.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/search-a-2d-matrix-ii/">#240 Search a 2D Matrix II</a> · <a href="/notes/dsa/binary-search/binary-search/">#704 Binary Search</a> · <a href="/notes/dsa/heaps-and-priority-queues/kth-smallest-element-in-a-sorted-matrix/">#378 Kth Smallest Element in a Sorted Matrix</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = 0, hi = m·n − 1; value = matrix[mid / n][mid % n]; standard binary search.</p></div></div>
