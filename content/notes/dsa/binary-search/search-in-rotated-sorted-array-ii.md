---
{
 "title": "Search in Rotated Sorted Array II",
 "lc": 81,
 "difficulty": "Medium",
 "tags": [
  "Rotated array",
  "Duplicates"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Modified binary search",
 "weight": 9,
 "technique": "Shrink both ends on a tie",
 "description": "Same as Search in Rotated Sorted Array, but values may repeat. Return whether target exists.",
 "problem": [
  "Same as Search in Rotated Sorted Array, but values may <b>repeat</b>. Return whether target exists.",
  "With duplicates, nums[lo] == nums[mid] == nums[hi] gives no clue which side is sorted. Then the only safe move is to drop both ends and look again."
 ],
 "constraints": [
  "1 ≤ n ≤ 5000.",
  "Follow-up: how do duplicates affect the running time?"
 ],
 "example": "[2, 5, 6, 0, 0, 1, 2], 0 → true\n[2, 5, 6, 0, 0, 1, 2], 3 → false\n[1, 0, 1, 1, 1], 0 → true",
 "exampleNote": "In the last case, lo, mid and hi all hold 1.",
 "approachCount": 2,
 "best": {
  "time": "O(log n) avg, O(n) worst",
  "space": "O(1)"
 },
 "prev": {
  "title": "Search in Rotated Sorted Array",
  "url": "/notes/dsa/binary-search/search-in-rotated-sorted-array/"
 },
 "next": {
  "title": "Find Minimum in Rotated Sorted Array",
  "url": "/notes/dsa/binary-search/find-minimum-in-rotated-sorted-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Linear scan" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> contains(target).</p>

<ol><li>Scan.</li></ol>

```swift
func search(_ nums: [Int], _ target: Int) -> Bool {
    nums.contains(target)
}
```

<p class="dsa-note">Also the worst case of the optimal version.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sorted-half check, shrink on a three-way tie" time="O(log n) avg, O(n) worst" space="O(1)" >}}
<p><b>Idea.</b> the #33 logic works whenever nums[lo], nums[mid], nums[hi] aren't all equal. When they are, neither half can be proven sorted, but nums[lo] and nums[hi] aren't the target (mid already isn't), so drop both.</p>

<ol><li>nums[mid] == target → true.</li><li>nums[lo] == nums[mid] == nums[hi] → lo += 1, hi −= 1.</li><li>Else the #33 sorted-half check.</li></ol>

```swift
func search(_ nums: [Int], _ target: Int) -> Bool {
    var lo = 0, hi = nums.count - 1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return true }
        if nums[lo] == nums[mid] && nums[mid] == nums[hi] {
            lo += 1; hi -= 1  // can't tell: shrink both ends
        } else if nums[lo] <= nums[mid] {  // left sorted
            if nums[lo] <= target && target < nums[mid] {
                hi = mid - 1
            } else { lo = mid + 1 }
        } else {  // right sorted
            if nums[mid] < target && target <= nums[hi] {
                lo = mid + 1
            } else { hi = mid - 1 }
        }
    }
    return false
}
```

<p class="dsa-note">All-equal arrays like [1, 1, 1, …, 1] make it linear.</p><p class="dsa-why"><b>Follow-up answer:</b> duplicates break the guarantee that one comparison reveals the sorted half, so the worst case becomes O(n). No algorithm can avoid that: [1, 1, …, 0, …, 1] hides the 0 anywhere.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 0, 1, 1, 1]</code>, target = 0 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>lo / mid / hi values</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>4</td><td>2</td><td>1 / 1 / 1</td><td>tie → lo = 1, hi = 3</td></tr><tr><td>1</td><td>3</td><td>2</td><td>0 / 1 / 1</td><td>left sorted; 0 in [0, 1) → hi = 1</td></tr><tr class="hit"><td>1</td><td>1</td><td>1</td><td>0</td><td>found ✓</td></tr></tbody></table></div>

<p class="dsa-note">Without the tie rule, step 1 would wrongly pick the left half as sorted.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Linear</td><td>O(n)</td><td>O(1)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Shrink on tie</td><td>O(log n) avg</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rotated array <b>with duplicates</b> → #33 plus "lo, mid, hi all equal → shrink both ends".</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal · target equals the repeated value · rotation splitting a run of duplicates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/search-in-rotated-sorted-array/">#33 Search in Rotated Sorted Array</a> · #154 Find Minimum in Rotated Sorted Array II · <a href="/notes/dsa/binary-search/find-minimum-in-rotated-sorted-array/">#153 Find Minimum in Rotated Sorted Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Equal → true; lo == mid == hi → shrink both; else the sorted-half check. Worst O(n).</p></div></div>
