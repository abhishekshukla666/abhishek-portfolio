---
{
 "title": "Kth Largest Element in an Array",
 "lc": 215,
 "difficulty": "Medium",
 "tags": [
  "Quickselect",
  "Counting"
 ],
 "chapter": "Divide and Conquer",
 "chapterNum": "16",
 "chapterSlug": "divide-and-conquer",
 "hue": "purple",
 "subtopic": "Merge sort and quick sort",
 "weight": 3,
 "technique": "Partition, then keep only the side holding k",
 "description": "Return the k-th largest element (in sorted order, duplicates counted). Can you do better than sorting?",
 "problem": [
  "Return the k-th largest element (in sorted order, duplicates counted). Can you do better than sorting?",
  "Quickselect is quick sort that recurses into one side only: after partitioning, the target index lies in exactly one part."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵; −10⁴ ≤ values ≤ 10⁴."
 ],
 "example": "[3,2,1,5,6,4], k = 2        → 5\n[3,2,3,1,2,4,5,5,6], k = 4  → 4",
 "exampleNote": "The 4th largest of the second is 4 (6, 5, 5, 4).",
 "approachCount": 3,
 "best": {
  "time": "O(n) expected",
  "space": "O(n) copy"
 },
 "prev": {
  "title": "Sort List",
  "url": "/notes/dsa/divide-and-conquer/sort-list/"
 },
 "next": {
  "title": "Longest Nice Substring",
  "url": "/notes/dsa/divide-and-conquer/longest-nice-substring/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort descending" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sort and index.</p>

<ol><li>nums.sorted(by: &gt;)[k − 1].</li></ol>

```swift
func findKthLargest(_ nums: [Int], _ k: Int) -> Int {
    nums.sorted(by: >)[k - 1]
}
```

<p class="dsa-note">Sorts everything to find one element.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Counting over the value range" time="O(n + range)" space="O(range)" >}}
<p><b>Idea.</b> values lie in a small range (2 · 10⁴ + 1), so count them and walk down from the largest.</p>

<ol><li>count[x − lo] += 1.</li><li>From hi down: remaining −= count; ≤ 0 → answer.</li></ol>

```swift
func findKthLargest(_ nums: [Int], _ k: Int) -> Int {
    let lo = nums.min()!, hi = nums.max()!
    var count = [Int](repeating: 0, count: hi - lo + 1)
    for x in nums { count[x - lo] += 1 }
    var remaining = k
    for v in stride(from: hi, through: lo, by: -1) {
        remaining -= count[v - lo]
        if remaining <= 0 { return v }
    }
    return lo
}
```

<p class="dsa-note">Linear, but only because the range is small.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Quickselect with a 3-way partition" time="O(n) expected" space="O(n) copy" >}}
<p><b>Idea.</b> the answer sits at index n − k of the sorted array. Partition around a random pivot into &lt; | == | &gt;; if the target index is inside ==, done; otherwise continue in the side that contains it.</p>

<ol><li>target = n − k.</li><li>3-way partition [lo, hi] around a random pivot.</li><li>target &lt; lt → hi = lt − 1; target &gt; gt → lo = gt + 1; else return pivot.</li></ol>

```swift
func findKthLargest(_ nums: [Int], _ k: Int) -> Int {
    var a = nums, lo = 0, hi = nums.count - 1
    let target = nums.count - k  // index when sorted ascending
    while true {
        let pivot = a[Int.random(in: lo...hi)]
        var lt = lo, i = lo, gt = hi
        while i <= gt {
            if a[i] < pivot { a.swapAt(lt, i); lt += 1; i += 1 }
            else if a[i] > pivot { a.swapAt(i, gt); gt -= 1 }
            else { i += 1 }
        }
        if target < lt { hi = lt - 1 }
        else if target > gt { lo = gt + 1 }
        else { return pivot }  // inside the == block
    }
}
```

<p class="dsa-note">Each step discards a part on average, so n + n/2 + n/4 + … = O(n).</p><p class="dsa-why"><b>Heap alternative:</b> a min-heap of size k gives O(n log k). Swift's standard library has no heap, so you'd write one (or use swift-collections' <code>Heap</code>).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,2,1,5,6,4]</code>, k = 2 (target index 4) · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Range</th><th>Pivot</th><th>After partition</th><th>Next</th></tr></thead><tbody><tr><td>0…5</td><td class=mono>3</td><td class=mono>2 1 | 3 | 6 5 4 (lt = 2, gt = 2)</td><td class=mono>4 &gt; 2 → lo = 3</td></tr><tr class="hit"><td>3…5</td><td class=mono>5</td><td class=mono>… 4 | 5 | 6 (lt = gt = 4)</td><td class=mono>target 4 inside → 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort</td><td>O(n log n)</td><td>O(n)</td><td>Simplest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Counting</td><td>O(n + range)</td><td>O(range)</td><td>Small value range</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Quickselect</td><td>O(n) expected</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>k-th smallest / largest without full sorting → <b>quickselect</b> (or counting when values are bounded).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 (max) · k = n (min) · all equal · duplicates around k.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a> · <a href="/notes/dsa/heaps-and-priority-queues/top-k-frequent-elements/">#347 Top K Frequent Elements</a> · <a href="/notes/dsa/heaps-and-priority-queues/k-closest-points-to-origin/">#973 K Closest Points to Origin</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>target = n − k; 3-way partition; go left if target &lt; lt, right if &gt; gt, else pivot.</p></div></div>
