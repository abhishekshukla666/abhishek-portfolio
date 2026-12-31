---
{
 "title": "Next Permutation",
 "lc": 31,
 "difficulty": "Medium",
 "tags": [
  "Pivot + reverse",
  "In place"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "In-place rearrangement",
 "weight": 12,
 "technique": "Pivot, swap, reverse suffix",
 "description": "Rearrange nums into the next larger permutation in dictionary order. If it's already the largest, wrap around to the smallest (sorted ascending). Do it in ",
 "problem": [
  "Rearrange <code>nums</code> into the <b>next larger</b> permutation in dictionary order. If it's already the largest, wrap around to the smallest (sorted ascending). Do it in place.",
  "Like a car's odometer: find the rightmost digit that can still go up, bump it to the next bigger digit on its right, and reset everything after it to the lowest order."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; 0 ≤ nums[i] ≤ 100.",
  "Duplicates allowed; O(1) extra space."
 ],
 "example": "Input:  [1, 2, 3]  → [1, 3, 2]\nInput:  [3, 2, 1]  → [1, 2, 3]\nInput:  [1, 3, 5, 4, 2] → [1, 4, 2, 3, 5]",
 "exampleNote": "[3, 2, 1] is the largest order, so it wraps around.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Rotate Array",
  "url": "/notes/dsa/arrays-and-strings-basics/rotate-array/"
 },
 "next": {
  "title": "Increasing Triplet Subsequence",
  "url": "/notes/dsa/arrays-and-strings-basics/increasing-triplet-subsequence/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="List every permutation" time="O(n!·n)" space="O(n!·n)" >}}
<p><b>Idea.</b> generate all distinct permutations, sort them, and take the one after the current.</p>

<ol><li>Generate permutations.</li><li>Deduplicate and sort.</li><li>Take the next one, wrapping around.</li></ol>

```swift
func nextPermutation(_ nums: inout [Int]) {
    var all = Set<[Int]>()
    func permute(_ cur: [Int], _ rest: [Int]) {
        if rest.isEmpty { all.insert(cur); return }
        for i in rest.indices {
            var r = rest
            let x = r.remove(at: i)
            permute(cur + [x], r)
        }
    }
    permute([], nums)
    let sorted = all.sorted { $0.lexicographicallyPrecedes($1) }
    let i = sorted.firstIndex(of: nums)!
    nums = sorted[(i + 1) % sorted.count]
}
```

<p class="dsa-note">10! is already 3.6 million arrays.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Pivot, swap, sort the suffix" time="O(n log n)" space="O(1)" >}}
<p><b>Idea.</b> find the rightmost <b>pivot</b> <code>nums[i] &lt; nums[i + 1]</code>. Swap it with the smallest larger value to its right, then make the suffix as small as possible by sorting it.</p>

<ol><li>Scan from the right for the pivot.</li><li>Swap with the rightmost value &gt; pivot.</li><li>Sort <code>nums[(i + 1)...]</code>.</li></ol>

```swift
func nextPermutation(_ nums: inout [Int]) {
    var i = nums.count - 2
    while i >= 0 && nums[i] >= nums[i + 1] { i -= 1 }
    if i >= 0 {
        var j = nums.count - 1
        while nums[j] <= nums[i] { j -= 1 }
        nums.swapAt(i, j)
    }
    nums[(i + 1)...].sort()
}
```

<p class="dsa-note">No pivot (i = −1) → the whole array is sorted.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Pivot, swap, reverse the suffix" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the suffix after the pivot is non-increasing, and stays so after the swap. Reversing it is the same as sorting it, in O(n).</p>

<ol><li>Pivot from the right.</li><li>Swap with the rightmost value &gt; pivot.</li><li>Reverse <code>nums[(i + 1)...]</code>.</li></ol>

```swift
func nextPermutation(_ nums: inout [Int]) {
    var i = nums.count - 2
    while i >= 0 && nums[i] >= nums[i + 1] { i -= 1 }
    if i >= 0 {
        var j = nums.count - 1
        while nums[j] <= nums[i] { j -= 1 }
        nums.swapAt(i, j)
    }
    nums[(i + 1)...].reverse()  // descending → ascending
}
```

<p class="dsa-note">Each step is one linear scan.</p><p class="dsa-why"><b>Why <code>&gt;=</code> and <code>&lt;=</code>?</b> They skip equal values, so duplicates work: [1, 1, 5] → [1, 5, 1]. Swapping with the <i>rightmost</i> larger value keeps the suffix non-increasing, which is what makes the reverse correct.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 3, 5, 4, 2]</code> · approach 3 · amber = pivot, blue = swap partner, green = suffix</p>

<p class="dsa-tbl dsa-legend"><span class="c piv">&nbsp;</span> Pivot <span class="c cur">&nbsp;</span> Swap partner <span class="c set">&nbsp;</span> Suffix</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Action</th><th>Array after</th></tr></thead><tbody><tr><td>1</td><td class=mono>from the right: 4 ≥ 2, 5 ≥ 4, then 3 &lt; 5 → pivot i = 1</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c piv">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">2</span><i class="r"></i></span></span></td></tr><tr><td>2</td><td class=mono>rightmost value &gt; 3 is 4 (j = 3) → swap</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c piv">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c cur">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">2</span><i class="r"></i></span></span></td></tr><tr class="hit"><td>3</td><td class=mono>reverse the suffix [5, 3, 2] → [2, 3, 5]</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">2</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span></span> ✓</td></tr></tbody></table></div>

<p class="dsa-note">Bumping 3 to 4 makes the number bigger; the smallest suffix after it gives the very next permutation.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All permutations</td><td>O(n!·n)</td><td>O(n!·n)</td><td>Never</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Pivot + sort suffix</td><td>O(n log n)</td><td>O(1)</td><td>If you forget the reverse trick</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Pivot + reverse suffix</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Next larger arrangement / number with the same digits" → <b>pivot from the right, swap with the next bigger, reverse the tail</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Largest permutation → wraps to sorted (pivot i = −1) · duplicates need ≥ and ≤ · n = 1 → unchanged.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/permutations/">#46 Permutations</a> · #556 Next Greater Element III · #60 Permutation Sequence · <a href="/notes/dsa/backtracking/permutations-ii/">#47 Permutations II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Pivot: rightmost i with nums[i] < nums[i + 1]. Swap with the rightmost larger value. Reverse everything after i. O(n), O(1).</p></div></div>
