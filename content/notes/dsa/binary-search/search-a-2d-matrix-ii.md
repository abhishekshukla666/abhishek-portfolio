---
{
 "title": "Search a 2D Matrix II",
 "lc": 240,
 "difficulty": "Medium",
 "tags": [
  "Staircase search",
  "Sorted rows and columns"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search on matrix",
 "weight": 19,
 "technique": "Start top-right, drop a row or column",
 "description": "Rows are sorted left to right and columns top to bottom, but rows don't continue from each other. Is target present?",
 "problem": [
  "Rows are sorted left to right and columns top to bottom, but rows don't continue from each other. Is <code>target</code> present?",
  "Stand at the top-right corner: everything to the left is smaller, everything below is bigger. Each comparison rules out a whole row or a whole column."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 300."
 ],
 "example": "[[1,  4,  7, 11, 15],\n [2,  5,  8, 12, 19],\n [3,  6,  9, 16, 22],\n [10, 13, 14, 17, 24],\n [18, 21, 23, 26, 30]]\ntarget = 5 → true, 20 → false",
 "exampleNote": "Not one sorted list: 11 is in row 0, but 10 is in row 3.",
 "approachCount": 3,
 "best": {
  "time": "O(m + n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Search a 2D Matrix",
  "url": "/notes/dsa/binary-search/search-a-2d-matrix/"
 },
 "next": {
  "title": "Random Pick with Weight",
  "url": "/notes/dsa/binary-search/random-pick-with-weight/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan every cell" time="O(m · n)" space="O(1)" >}}
<p><b>Idea.</b> check each cell.</p>

<ol><li>contains on each row.</li></ol>

```swift
func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    matrix.contains { $0.contains(target) }
}
```

<p class="dsa-note">Ignores all ordering.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Binary search every row" time="O(m log n)" space="O(1)" >}}
<p><b>Idea.</b> each row is sorted, so binary search each one.</p>

<ol><li>For each row: standard binary search.</li></ol>

```swift
func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    for row in matrix {
        var lo = 0, hi = row.count - 1
        while lo <= hi {
            let mid = lo + (hi - lo) / 2
            if row[mid] == target { return true }
            if row[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
        }
    }
    return false
}
```

<p class="dsa-note">Uses only the row order.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Staircase from the top-right" time="O(m + n)" space="O(1)" >}}
<p><b>Idea.</b> at (r, c), a value bigger than target means column c is too big from here down, so move left. Smaller means row r is too small from here left, so move down.</p>

<ol><li>Start at (0, n − 1).</li><li>Equal → true; bigger → c −= 1; smaller → r += 1.</li><li>Leaving the grid → false.</li></ol>

```swift
func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    var r = 0, c = matrix[0].count - 1
    while r < matrix.count && c >= 0 {
        let v = matrix[r][c]
        if v == target { return true }
        if v > target { c -= 1 }  // column c is too big below
        else { r += 1 }           // row r is too small to the left
    }
    return false
}
```

<p class="dsa-note">At most m + n steps.</p><p class="dsa-why"><b>Why not start top-left?</b> There, both moves (right and down) increase the value, so a comparison doesn't tell you which way to go. Top-right (or bottom-left) gives one move that grows and one that shrinks.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example, target = 5 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>(r, c)</th><th>Value</th><th>Action</th></tr></thead><tbody><tr><td>(0, 4)</td><td class=mono>15</td><td class=mono>&gt; 5 → left</td></tr><tr><td>(0, 3)</td><td class=mono>11</td><td class=mono>left</td></tr><tr><td>(0, 2)</td><td class=mono>7</td><td class=mono>left</td></tr><tr><td>(0, 1)</td><td class=mono>4</td><td class=mono>&lt; 5 → down</td></tr><tr class="hit"><td>(1, 1)</td><td class=mono>5</td><td class=mono>found ✓</td></tr></tbody></table></div>

<p class="dsa-note">Five steps on a 5 × 5 grid.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan</td><td>O(m · n)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Search each row</td><td>O(m log n)</td><td>O(1)</td><td>Wide matrices</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Staircase</td><td>O(m + n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rows <b>and</b> columns sorted, not row-continuous → staircase from the top-right corner.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × 1 · target in a corner · target absent.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/search-a-2d-matrix/">#74 Search a 2D Matrix</a> · <a href="/notes/dsa/heaps-and-priority-queues/kth-smallest-element-in-a-sorted-matrix/">#378 Kth Smallest Element in a Sorted Matrix</a> · #1351 Count Negative Numbers in a Sorted Matrix</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Start (0, n − 1): equal → true; bigger → left; smaller → down. O(m + n).</p></div></div>
