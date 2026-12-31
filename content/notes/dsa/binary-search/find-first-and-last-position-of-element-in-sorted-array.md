---
{
 "title": "Find First and Last Position of Element in Sorted Array",
 "lc": 34,
 "difficulty": "Medium",
 "tags": [
  "Lower bound",
  "Two searches"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Standard binary search",
 "weight": 7,
 "technique": "lowerBound(t), lowerBound(t + 1) − 1",
 "description": "nums is sorted (with duplicates). Return [first, last] index of target, or [−1, −1], in O(log n).",
 "problem": [
  "<code>nums</code> is sorted (with duplicates). Return [first, last] index of <code>target</code>, or [−1, −1], in O(log n).",
  "Like finding where a surname's pages start and end in a phone book: one search for the first page with that name, another for the first page after it."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁵; values in ±10⁹."
 ],
 "example": "[5, 7, 7, 8, 8, 10], 8 → [3, 4]\n[5, 7, 7, 8, 8, 10], 6 → [-1, -1]\n[], 0 → [-1, -1]",
 "exampleNote": "Must stay O(log n) even when every element equals target.",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find Smallest Letter Greater Than Target",
  "url": "/notes/dsa/binary-search/find-smallest-letter-greater-than-target/"
 },
 "next": {
  "title": "Search in Rotated Sorted Array",
  "url": "/notes/dsa/binary-search/search-in-rotated-sorted-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Linear scan" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> first and last index of target.</p>

<ol><li>firstIndex and lastIndex.</li></ol>

```swift
func searchRange(_ nums: [Int], _ target: Int) -> [Int] {
    guard let first = nums.firstIndex(of: target) else {
        return [-1, -1]
    }
    return [first, nums.lastIndex(of: target)!]
}
```

<p class="dsa-note">Linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Find any copy, then expand" time="O(log n + k)" space="O(1)" >}}
<p><b>Idea.</b> binary search finds some copy; walk left and right while the neighbours match.</p>

<ol><li>Binary search for target.</li><li>Expand both ways.</li></ol>

```swift
func searchRange(_ nums: [Int], _ target: Int) -> [Int] {
    var lo = 0, hi = nums.count - 1, hit = -1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { hit = mid; break }
        if nums[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    guard hit != -1 else { return [-1, -1] }
    var l = hit, r = hit
    while l > 0 && nums[l - 1] == target { l -= 1 }
    while r < nums.count - 1 && nums[r + 1] == target { r += 1 }
    return [l, r]
}
```

<p class="dsa-note">Degrades to O(n) when target fills the array.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two lower bounds" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> first = first index ≥ target. The last copy sits just before the first index ≥ target + 1.</p>

<ol><li>first = lowerBound(target); not equal → [−1, −1].</li><li>last = lowerBound(target + 1) − 1.</li></ol>

```swift
func searchRange(_ nums: [Int], _ target: Int) -> [Int] {
    func lowerBound(_ x: Int) -> Int {  // first i: nums[i] >= x
        var lo = 0, hi = nums.count
        while lo < hi {
            let mid = lo + (hi - lo) / 2
            if nums[mid] < x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
    let first = lowerBound(target)
    guard first < nums.count && nums[first] == target else {
        return [-1, -1]
    }
    return [first, lowerBound(target + 1) - 1]
}
```

<p class="dsa-note">One helper, two calls; integers make target + 1 the next value.</p><p class="dsa-why"><b>Count of a value</b> in a sorted array = lowerBound(x + 1) − lowerBound(x), or upperBound − lowerBound for non-integer keys.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[5, 7, 7, 8, 8, 10]</code>, target = 8 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Probes (mid → value)</th><th>Result</th></tr></thead><tbody><tr><td>lowerBound(8)</td><td class=mono>3 → 8, 1 → 7, 2 → 7</td><td class=mono>3</td></tr><tr class="hit"><td>lowerBound(9)</td><td class=mono>3 → 8, 5 → 10, 4 → 8</td><td class=mono>5 → last = 4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Six probes in total, no matter how many 8s there are.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Linear</td><td>O(n)</td><td>O(1)</td><td>Tiny input</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Find + expand</td><td>O(log n + k)</td><td>O(1)</td><td>Few duplicates</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two lower bounds</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Range of equal values</b> in a sorted array → lower bound of x and of x + 1 (or upper bound).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty array · target absent · whole array equal to target · target at the ends.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/search-insert-position/">#35 Search Insert Position</a> · <a href="/notes/dsa/binary-search/find-smallest-letter-greater-than-target/">#744 Find Smallest Letter Greater Than Target</a> · #2089 Find Target Indices After Sorting Array</p></div><div class="tk hue-green"><span class="num">In one line</span><p>first = lowerBound(t); if missing → [−1, −1]; last = lowerBound(t + 1) − 1. O(log n).</p></div></div>
