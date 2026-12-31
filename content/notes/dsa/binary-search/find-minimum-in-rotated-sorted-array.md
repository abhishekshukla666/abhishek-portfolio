---
{
 "title": "Find Minimum in Rotated Sorted Array",
 "lc": 153,
 "difficulty": "Medium",
 "tags": [
  "Rotated array",
  "Compare with hi"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Modified binary search",
 "weight": 10,
 "technique": "nums[mid] > nums[hi] → min is right",
 "description": "A sorted array of distinct values was rotated 1…n times. Return its minimum in O(log n).",
 "problem": [
  "A sorted array of distinct values was rotated 1…n times. Return its minimum in O(log n).",
  "Like finding where a downhill step hides in an otherwise rising staircase: compare the middle step with the last one to see which side the drop is on."
 ],
 "constraints": [
  "1 ≤ n ≤ 5000; distinct values."
 ],
 "example": "[3, 4, 5, 1, 2]       → 1\n[4, 5, 6, 7, 0, 1, 2] → 0\n[11, 13, 15, 17]      → 11",
 "exampleNote": "Rotating n times leaves the array unrotated.",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Search in Rotated Sorted Array II",
  "url": "/notes/dsa/binary-search/search-in-rotated-sorted-array-ii/"
 },
 "next": {
  "title": "Find Peak Element",
  "url": "/notes/dsa/binary-search/find-peak-element/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Linear scan" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> nums.min().</p>

<ol><li>Scan for the smallest.</li></ol>

```swift
func findMin(_ nums: [Int]) -> Int {
    nums.min()!
}
```

<p class="dsa-note">Linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Compare with the first element" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> if the array isn't rotated, nums[0] is the minimum. Otherwise, elements ≥ nums[0] belong to the left run; find the first element smaller than nums[0].</p>

<ol><li>nums[0] ≤ nums[last] → return nums[0].</li><li>First index with nums[i] &lt; nums[0].</li></ol>

```swift
func findMin(_ nums: [Int]) -> Int {
    if nums[0] <= nums[nums.count - 1] { return nums[0] }
    var lo = 0, hi = nums.count - 1
    while lo < hi {  // first index with nums[i] < nums[0]
        let mid = lo + (hi - lo) / 2
        if nums[mid] >= nums[0] { lo = mid + 1 } else { hi = mid }
    }
    return nums[lo]
}
```

<p class="dsa-note">Needs the unrotated special case.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Compare with nums[hi]" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> if nums[mid] &gt; nums[hi], the drop (and the minimum) is to the right of mid. Otherwise mid…hi is sorted, so the minimum is at mid or to its left.</p>

<ol><li>lo &lt; hi loop.</li><li>nums[mid] &gt; nums[hi] → lo = mid + 1.</li><li>Else hi = mid. Return nums[lo].</li></ol>

```swift
func findMin(_ nums: [Int]) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] > nums[hi] {
            lo = mid + 1  // the drop is right of mid
        } else {
            hi = mid      // mid...hi sorted: min is at mid or left
        }
    }
    return nums[lo]
}
```

<p class="dsa-note">No special case for an unrotated array.</p><p class="dsa-why"><b>Why nums[hi], not nums[lo]?</b> nums[mid] &gt; nums[lo] is true both when the left side is sorted and when there's no rotation at all, so it can't tell you where the minimum is. nums[hi] always can.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[3, 4, 5, 1, 2]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>nums[mid] vs nums[hi]</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>4</td><td>2</td><td>5 &gt; 2</td><td>lo = 3</td></tr><tr><td>3</td><td>4</td><td>3</td><td>1 ≤ 2</td><td>hi = 3</td></tr><tr class="hit"><td>3</td><td>3</td><td>—</td><td>—</td><td>→ 1 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Two comparisons.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Linear</td><td>O(n)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Compare with first</td><td>O(log n)</td><td>O(1)</td><td>Needs a special case</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Compare with hi</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Minimum (or rotation point) of a rotated sorted array → compare <b>nums[mid] with nums[hi]</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Not rotated · one element · two elements · minimum at the last index.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#154 Find Minimum in Rotated Sorted Array II · <a href="/notes/dsa/binary-search/search-in-rotated-sorted-array/">#33 Search in Rotated Sorted Array</a> · <a href="/notes/dsa/binary-search/find-peak-element/">#162 Find Peak Element</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo < hi: nums[mid] > nums[hi] ? lo = mid + 1 : hi = mid. Return nums[lo].</p></div></div>
