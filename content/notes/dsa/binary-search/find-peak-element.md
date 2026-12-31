---
{
 "title": "Find Peak Element",
 "lc": 162,
 "difficulty": "Medium",
 "tags": [
  "Unsorted search",
  "Follow the slope"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Modified binary search",
 "weight": 11,
 "technique": "Walk uphill",
 "description": "Return the index of any peak: an element strictly greater than its neighbours (outside the array counts as −∞). Neighbours are never equal. Must be O(log n",
 "problem": [
  "Return the index of any <b>peak</b>: an element strictly greater than its neighbours (outside the array counts as −∞). Neighbours are never equal. Must be O(log n).",
  "Like hiking in fog: if the ground rises to your right, there must be a summit somewhere to the right, because the land eventually drops to −∞."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; nums[i] ≠ nums[i + 1]."
 ],
 "example": "[1, 2, 3, 1]          → 2\n[1, 2, 1, 3, 5, 6, 4] → 1 or 5",
 "exampleNote": "Any peak is accepted.",
 "approachCount": 2,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find Minimum in Rotated Sorted Array",
  "url": "/notes/dsa/binary-search/find-minimum-in-rotated-sorted-array/"
 },
 "next": {
  "title": "Find in Mountain Array",
  "url": "/notes/dsa/binary-search/find-in-mountain-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="First downhill step" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the first i with nums[i] &gt; nums[i + 1] is a peak (everything before it rises). No drop → the last index.</p>

<ol><li>Scan for the first drop.</li></ol>

```swift
func findPeakElement(_ nums: [Int]) -> Int {
    for i in 0..<(nums.count - 1) where nums[i] > nums[i + 1] {
        return i
    }
    return nums.count - 1
}
```

<p class="dsa-note">Simple, but linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search on the slope" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> compare mid with mid + 1. Rising → a peak exists to the right (lo = mid + 1). Falling → mid or something left of it is a peak (hi = mid).</p>

<ol><li>lo &lt; hi loop.</li><li>nums[mid] &lt; nums[mid + 1] → lo = mid + 1.</li><li>Else hi = mid. Return lo.</li></ol>

```swift
func findPeakElement(_ nums: [Int]) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] < nums[mid + 1] {
            lo = mid + 1  // uphill to the right
        } else {
            hi = mid      // downhill: a peak at mid or left
        }
    }
    return lo
}
```

<p class="dsa-note">Binary search without a sorted array: only a guarantee about one side.</p><p class="dsa-why"><b>Why is mid + 1 always valid?</b> With lo &lt; hi, mid &lt; hi ≤ n − 1. <b>The lesson:</b> binary search needs a rule that discards half safely, not a sorted array.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 1, 3, 5, 6, 4]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>nums[mid] vs nums[mid + 1]</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>6</td><td>3</td><td>3 &lt; 5</td><td>lo = 4</td></tr><tr><td>4</td><td>6</td><td>5</td><td>6 &gt; 4</td><td>hi = 5</td></tr><tr><td>4</td><td>5</td><td>4</td><td>5 &lt; 6</td><td>lo = 5</td></tr><tr class="hit"><td>5</td><td>5</td><td>—</td><td>—</td><td>→ 5 ✓</td></tr></tbody></table></div>

<p class="dsa-note">It finds the peak 6; the peak 2 at index 1 is just as valid.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>First drop</td><td>O(n)</td><td>O(1)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Slope search</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A local max / min in O(log n) without sorting → binary search on the <b>slope</b> (mid vs mid + 1).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 0 · strictly increasing → n − 1 · strictly decreasing → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#852 Peak Index in a Mountain Array · <a href="/notes/dsa/binary-search/find-in-mountain-array/">#1095 Find in Mountain Array</a> · #1901 Find a Peak Element II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo < hi: nums[mid] < nums[mid + 1] ? lo = mid + 1 : hi = mid. Return lo.</p></div></div>
