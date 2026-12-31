---
{
 "title": "Kth Smallest Element in a Sorted Matrix",
 "lc": 378,
 "difficulty": "Medium",
 "tags": [
  "K-way merge",
  "Binary search on value"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "K-Way merge",
 "weight": 9,
 "technique": "Merge rows with a heap, or count values ≤ mid",
 "description": "Every row and every column of an n × n matrix is sorted ascending. Return the k-th smallest element (counting duplicates). Use less than O(n²) memory.",
 "problem": [
  "Every row and every column of an n × n matrix is sorted ascending. Return the k-th smallest element (counting duplicates). Use less than O(n²) memory.",
  "Each row is a sorted list, so merging rows with a heap finds the k-th value. Or guess a value and count how many entries are ≤ it with a staircase walk, then binary-search the guess."
 ],
 "constraints": [
  "1 ≤ n ≤ 300; 1 ≤ k ≤ n²; −10⁹ ≤ values ≤ 10⁹."
 ],
 "example": "[[1,  5,  9],\n [10, 11, 13],\n [12, 13, 15]], k = 8 → 13\n[[-5]], k = 1 → -5",
 "exampleNote": "Sorted: 1 5 9 10 11 12 13 13 15.",
 "approachCount": 3,
 "best": {
  "time": "O(n log(max − min))",
  "space": "O(1)"
 },
 "prev": {
  "title": "IPO",
  "url": "/notes/dsa/heaps-and-priority-queues/ipo/"
 },
 "next": {
  "title": "Find K Pairs with Smallest Sums",
  "url": "/notes/dsa/heaps-and-priority-queues/find-k-pairs-with-smallest-sums/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Flatten and sort" time="O(n² log n)" space="O(n²)" >}}
<p><b>Idea.</b> put every value in one array, sort, index k − 1.</p>

<ol><li>flatMap the rows.</li><li>Sort; return [k − 1].</li></ol>

```swift
func kthSmallest(_ matrix: [[Int]], _ k: Int) -> Int {
    matrix.flatMap { $0 }.sorted()[k - 1]
}
```

<p class="dsa-note">Breaks the memory requirement.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Min-heap merge of the rows" time="O(n + k log n)" space="O(n)" >}}
<p><b>Idea.</b> start with the first element of each row. Pop the smallest k − 1 times, pushing the next element of the popped row. The top is then the k-th.</p>

<ol><li>Push (matrix[r][0], r, 0) for r &lt; min(n, k).</li><li>k − 1 times: pop; push the next in that row.</li><li>Return the top's value.</li></ol>

```swift
func kthSmallest(_ matrix: [[Int]], _ k: Int) -> Int {
    let n = matrix.count
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (val, r, c)
    for r in 0..<min(n, k) { h.push((matrix[r][0], r, 0)) }
    for _ in 1..<k {
        let (_, r, c) = h.pop()!
        if c + 1 < n { h.push((matrix[r][c + 1], r, c + 1)) }
    }
    return h.top!.0
}
```

<p class="dsa-note">Rows beyond the k-th can't hold the answer, hence min(n, k).</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Binary search on the value" time="O(n log(max − min))" space="O(1)" >}}
<p><b>Idea.</b> count(mid) = entries ≤ mid, found by walking from the bottom-left corner: right when ≤ mid (a whole column part counts), up otherwise. The answer is the smallest mid with count ≥ k.</p>

<ol><li>lo = top-left, hi = bottom-right.</li><li>count from (n − 1, 0): ≤ mid → count += r + 1, c += 1; else r −= 1.</li><li>count &lt; k → lo = mid + 1; else hi = mid.</li></ol>

```swift
func kthSmallest(_ matrix: [[Int]], _ k: Int) -> Int {
    let n = matrix.count
    var lo = matrix[0][0], hi = matrix[n - 1][n - 1]
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        var count = 0, r = n - 1, c = 0  // staircase walk
        while r >= 0 && c < n {
            if matrix[r][c] <= mid { count += r + 1; c += 1 }
            else { r -= 1 }
        }
        if count < k { lo = mid + 1 } else { hi = mid }
    }
    return lo
}
```

<p class="dsa-note">The result is always a matrix value: the smallest one with count ≥ k.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example, k = 8 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>count ≤ mid</th><th>Move</th></tr></thead><tbody><tr><td>1</td><td>15</td><td>8</td><td>2</td><td>lo = 9</td></tr><tr><td>9</td><td>15</td><td>12</td><td>6</td><td>lo = 13</td></tr><tr><td>13</td><td>15</td><td>14</td><td>8</td><td>hi = 14</td></tr><tr><td>13</td><td>14</td><td>13</td><td>8</td><td>hi = 13</td></tr><tr class="hit"><td>13</td><td>13</td><td></td><td></td><td>answer 13 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Flatten + sort</td><td>O(n² log n)</td><td>O(n²)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Heap merge</td><td>O(n + k log n)</td><td>O(n)</td><td>Small k</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Value binary search</td><td>O(n log range)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>k-th smallest across several sorted lists → <b>heap merge</b>; sorted in both directions → <b>binary search on value + staircase count</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 or n² · duplicates · negative values (mid = lo + (hi − lo) / 2).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/find-k-pairs-with-smallest-sums/">#373 Find K Pairs with Smallest Sums</a> · <a href="/notes/dsa/binary-search/search-a-2d-matrix-ii/">#240 Search a 2D Matrix II</a> · #668 Kth Smallest Number in Multiplication Table</p></div><div class="tk hue-green"><span class="num">In one line</span><p>binary-search value; count ≤ mid from bottom-left (≤ → += r + 1, right; else up); count &lt; k → lo = mid + 1.</p></div></div>
