---
{
 "title": "Squares of a Sorted Array",
 "lc": 977,
 "difficulty": "Easy",
 "tags": [
  "Opposite ends",
  "Fill from the back"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 4,
 "technique": "Largest square is at an end",
 "description": "Given a sorted array (with negatives), return the squares of its values, also sorted, in O(n).",
 "problem": [
  "Given a sorted array (with negatives), return the <b>squares</b> of its values, also sorted, in O(n).",
  "Like a seesaw: the heaviest squares sit at the two ends, so keep taking the heavier end and placing it at the back."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; −10⁴ ≤ nums[i] ≤ 10⁴; sorted non-decreasing."
 ],
 "example": "Input:  [-4, -1, 0, 3, 10]\nOutput: [0, 1, 9, 16, 100]\n\nInput:  [-7, -3, 2, 3, 11]\nOutput: [4, 9, 9, 49, 121]",
 "exampleNote": "Squaring flips the order of the negatives.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Valid Palindrome II",
  "url": "/notes/dsa/two-pointers/valid-palindrome-ii/"
 },
 "next": {
  "title": "Two Sum II - Input Array Is Sorted",
  "url": "/notes/dsa/two-pointers/two-sum-ii-input-array-is-sorted/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Square, then sort" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> square everything and sort the result.</p>

<ol><li><code>map { $0 * $0 }</code>.</li><li>Sort.</li></ol>

```swift
func sortedSquares(_ nums: [Int]) -> [Int] {
    nums.map { $0 * $0 }.sorted()
}
```

<p class="dsa-note">Ignores that the input is sorted.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Split at zero, merge outward" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> negatives squared are sorted in <b>reverse</b>, non-negatives in order. Start at the boundary and merge the two runs outward, smallest first.</p>

<ol><li>j = first index with nums[j] ≥ 0; i = j − 1.</li><li>Append the smaller square of nums[i], nums[j]; move that pointer outward.</li></ol>

```swift
func sortedSquares(_ nums: [Int]) -> [Int] {
    let n = nums.count
    var j = nums.firstIndex { $0 >= 0 } ?? n
    var i = j - 1
    var out: [Int] = []
    out.reserveCapacity(n)
    while i >= 0 || j < n {
        if j == n || (i >= 0 && -nums[i] < nums[j]) {
            out.append(nums[i] * nums[i]); i -= 1
        } else {
            out.append(nums[j] * nums[j]); j += 1
        }
    }
    return out
}
```

<p class="dsa-note">Needs to find the split point first.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two ends, fill from the back" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the largest square is always at one of the two ends. Compare |nums[l]| and |nums[r]|, write the bigger square at the back, and move that pointer inward.</p>

<ol><li>l = 0, r = n − 1, k from n − 1 down to 0.</li><li>Bigger absolute value → out[k]; move that end.</li></ol>

```swift
func sortedSquares(_ nums: [Int]) -> [Int] {
    var out = [Int](repeating: 0, count: nums.count)
    var l = 0, r = nums.count - 1
    for k in stride(from: nums.count - 1, through: 0, by: -1) {
        if abs(nums[l]) > abs(nums[r]) {
            out[k] = nums[l] * nums[l]; l += 1
        } else {
            out[k] = nums[r] * nums[r]; r -= 1
        }
    }
    return out
}
```

<p class="dsa-note">No split point; the same loop handles all-negative or all-positive input.</p><p class="dsa-why"><b>Why from the back?</b> The smallest square can be anywhere in the middle, but the largest is always at an end. Fill the position you can be sure about.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[-4, -1, 0, 3, 10]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>k</th><th>nums[l]</th><th>nums[r]</th><th>Written</th><th>out</th></tr></thead><tbody><tr><td>4</td><td class=mono>−4</td><td class=mono>10</td><td class=mono>100 (r)</td><td class=mono>[_, _, _, _, 100]</td></tr><tr><td>3</td><td class=mono>−4</td><td class=mono>3</td><td class=mono>16 (l)</td><td class=mono>[_, _, _, 16, 100]</td></tr><tr><td>2</td><td class=mono>−1</td><td class=mono>3</td><td class=mono>9 (r)</td><td class=mono>[_, _, 9, 16, 100]</td></tr><tr><td>1</td><td class=mono>−1</td><td class=mono>0</td><td class=mono>1 (l)</td><td class=mono>[_, 1, 9, 16, 100]</td></tr><tr class="hit"><td>0</td><td class=mono>0</td><td class=mono>0</td><td class=mono>0</td><td class=mono>[0, 1, 9, 16, 100] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each step fixes one position, largest first.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Square + sort</td><td>O(n log n)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Split + merge outward</td><td>O(n)</td><td>O(n)</td><td>Merge thinking</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two ends, from the back</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sorted input whose <b>extremes</b> map to the largest outputs → two pointers at the ends, fill the result from the back.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All negative · all non-negative · single element · duplicates like [−3, 3].</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/merge-sorted-array/">#88 Merge Sorted Array</a> · #360 Sort Transformed Array · <a href="/notes/dsa/binary-search/find-k-closest-elements/">#658 Find K Closest Elements</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>l = 0, r = n − 1; for k from the back: bigger |value| → out[k] = its square, move that end. O(n).</p></div></div>
