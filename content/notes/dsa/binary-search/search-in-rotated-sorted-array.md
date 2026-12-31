---
{
 "title": "Search in Rotated Sorted Array",
 "lc": 33,
 "difficulty": "Medium",
 "tags": [
  "Rotated array",
  "One sorted half"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Modified binary search",
 "weight": 8,
 "technique": "Pick the sorted half, test the range",
 "description": "A sorted array of distinct values was rotated at an unknown pivot (e.g. [0,1,2,4,5,6,7] → [4,5,6,7,0,1,2]). Find target's index in O(log n), or −1.",
 "problem": [
  "A sorted array of distinct values was rotated at an unknown pivot (e.g. [0,1,2,4,5,6,7] → [4,5,6,7,0,1,2]). Find <code>target</code>'s index in O(log n), or −1.",
  "Like a clock face read from a random hour: split it anywhere, and one side is always in order. Check whether the target fits that ordered side."
 ],
 "constraints": [
  "1 ≤ n ≤ 5000; distinct values."
 ],
 "example": "[4, 5, 6, 7, 0, 1, 2], 0 → 4\n[4, 5, 6, 7, 0, 1, 2], 3 → -1\n[1], 0 → -1",
 "exampleNote": "At least one of [lo, mid] and [mid, hi] is always sorted.",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find First and Last Position of Element in Sorted Array",
  "url": "/notes/dsa/binary-search/find-first-and-last-position-of-element-in-sorted-array/"
 },
 "next": {
  "title": "Search in Rotated Sorted Array II",
  "url": "/notes/dsa/binary-search/search-in-rotated-sorted-array-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Linear scan" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> look at every element.</p>

<ol><li>firstIndex(of:).</li></ol>

```swift
func search(_ nums: [Int], _ target: Int) -> Int {
    nums.firstIndex(of: target) ?? -1
}
```

<p class="dsa-note">Ignores the structure.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Find the rotation point, then search one side" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> binary search for the minimum's index p (the rotation point). [p…n − 1] and [0…p − 1] are both sorted; search the one whose range contains target.</p>

<ol><li>p = index of the minimum (compare with nums[hi]).</li><li>target in nums[p]…nums[n − 1] → search there; else 0…p − 1.</li><li>Plain binary search.</li></ol>

```swift
func search(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo < hi {  // index of the minimum
        let mid = lo + (hi - lo) / 2
        if nums[mid] > nums[hi] { lo = mid + 1 } else { hi = mid }
    }
    let p = lo, last = nums.count - 1
    (lo, hi) = (nums[p] <= target && target <= nums[last])
        ? (p, last) : (0, p - 1)
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        if nums[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    return -1
}
```

<p class="dsa-note">Two clean searches.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One pass: decide which half is sorted" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> at each mid, the half that's in order can be range-checked. If target lies in it, go there; otherwise go to the other half.</p>

<ol><li>nums[lo] ≤ nums[mid] → left half sorted: target in [nums[lo], nums[mid]) → hi = mid − 1, else lo = mid + 1.</li><li>Otherwise right half sorted: target in (nums[mid], nums[hi]] → lo = mid + 1, else hi = mid − 1.</li></ol>

```swift
func search(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        if nums[lo] <= nums[mid] {  // left half is sorted
            if nums[lo] <= target && target < nums[mid] {
                hi = mid - 1
            } else {
                lo = mid + 1
            }
        } else {  // right half is sorted
            if nums[mid] < target && target <= nums[hi] {
                lo = mid + 1
            } else {
                hi = mid - 1
            }
        }
    }
    return -1
}
```

<p class="dsa-note">The standard answer.</p><p class="dsa-why"><b>Why ≤ in nums[lo] ≤ nums[mid]?</b> When lo == mid (two elements left), the left "half" is just one element, which is sorted. Using &lt; would wrongly treat it as the rotated side.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[4, 5, 6, 7, 0, 1, 2]</code>, target = 0 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>Sorted half</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>6</td><td>3 (7)</td><td>left [4…7]</td><td>0 not in it → lo = 4</td></tr><tr><td>4</td><td>6</td><td>5 (1)</td><td>left [0…1]</td><td>0 in [0, 1) → hi = 4</td></tr><tr class="hit"><td>4</td><td>4</td><td>4 (0)</td><td>—</td><td>found → 4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each step range-checks only the sorted half.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Linear</td><td>O(n)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Rotation point + search</td><td>O(log n)</td><td>O(1)</td><td>Two simple steps</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sorted-half check</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Rotated</b> sorted array → one half around mid is always sorted; range-check that half.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No rotation · rotation by 1 · two elements · target at the rotation point.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/search-in-rotated-sorted-array-ii/">#81 Search in Rotated Sorted Array II</a> · <a href="/notes/dsa/binary-search/find-minimum-in-rotated-sorted-array/">#153 Find Minimum in Rotated Sorted Array</a> · #154 Find Minimum II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>If nums[lo] ≤ nums[mid]: left sorted, check target in [lo, mid); else right sorted, check (mid, hi].</p></div></div>
