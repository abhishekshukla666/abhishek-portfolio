---
{
 "title": "Missing Ranges",
 "lc": 163,
 "difficulty": "Easy",
 "tags": [
  "Gaps",
  "Sentinels"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Traversal and counting",
 "weight": 6,
 "technique": "Gaps with sentinels",
 "description": "nums is sorted, unique and inside [lower, upper]. Return the smallest sorted list of ranges [a, b] that covers every number in [lower, upper] missing from ",
 "problem": [
  "<code>nums</code> is sorted, unique and inside <code>[lower, upper]</code>. Return the smallest sorted list of ranges <code>[a, b]</code> that covers every number in <code>[lower, upper]</code> missing from <code>nums</code>.",
  "Like listing the empty seats in a row: walk past the occupied seats and write down each block of empty ones between them."
 ],
 "constraints": [
  "−10⁹ ≤ lower ≤ upper ≤ 10⁹; 0 ≤ n ≤ 100.",
  "LeetCode Premium. Older versions returned strings like \"4->49\"."
 ],
 "example": "Input:  nums = [0, 1, 3, 50, 75], lower = 0, upper = 99\nOutput: [[2,2], [4,49], [51,74], [76,99]]\n\nInput:  nums = [-1], lower = -1, upper = -1\nOutput: []",
 "exampleNote": "Each gap between neighbours (and at the two ends) becomes one range.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Third Maximum Number",
  "url": "/notes/dsa/arrays-and-strings-basics/third-maximum-number/"
 },
 "next": {
  "title": "Count Binary Substrings",
  "url": "/notes/dsa/arrays-and-strings-basics/count-binary-substrings/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Walk every value" time="O(upper − lower)" space="O(n)" >}}
<p><b>Idea.</b> check every number from lower to upper against a Set, opening and closing ranges as you go.</p>

<ol><li>Not present and no open range → open one.</li><li>Present and a range is open → close it.</li></ol>

```swift
func findMissingRanges(
    _ nums: [Int], _ lower: Int, _ upper: Int
) -> [[Int]] {
    let present = Set(nums)
    var ranges: [[Int]] = []
    var start: Int?
    for v in lower...upper {
        if present.contains(v) {
            if let s = start { ranges.append([s, v - 1]) }
            start = nil
        } else if start == nil {
            start = v
        }
    }
    if let s = start { ranges.append([s, upper]) }
    return ranges
}
```

<p class="dsa-note">The range can hold 2 × 10⁹ numbers: far too slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Three cases: before, between, after" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> only the gaps matter: before the first value, between each pair of neighbours, and after the last value.</p>

<ol><li>Empty nums → <code>[[lower, upper]]</code>.</li><li>Gap of more than 1 between neighbours → one range.</li><li>Check both ends separately.</li></ol>

```swift
func findMissingRanges(
    _ nums: [Int], _ lower: Int, _ upper: Int
) -> [[Int]] {
    guard let first = nums.first, let last = nums.last else {
        return [[lower, upper]]
    }
    var ranges: [[Int]] = []
    if first > lower { ranges.append([lower, first - 1]) }
    for i in 1..<nums.count where nums[i] - nums[i - 1] > 1 {
        ranges.append([nums[i - 1] + 1, nums[i] - 1])
    }
    if last < upper { ranges.append([last + 1, upper]) }
    return ranges
}
```

<p class="dsa-note">Correct, but three places to get an off-by-one wrong.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One loop with sentinels" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> pretend there is a value <code>lower − 1</code> before the array and <code>upper + 1</code> after it. Then every gap, including the ends, is a gap between neighbours.</p>

<ol><li><code>prev = lower - 1</code>.</li><li>For each x, then <code>upper + 1</code>: <code>x - prev &gt; 1</code> → add <code>[prev + 1, x - 1]</code>.</li><li><code>prev = x</code>.</li></ol>

```swift
func findMissingRanges(
    _ nums: [Int], _ lower: Int, _ upper: Int
) -> [[Int]] {
    var ranges: [[Int]] = []
    var prev = lower - 1  // sentinel before the range
    for i in 0...nums.count {
        let x = i < nums.count ? nums[i] : upper + 1  // after
        if x - prev > 1 { ranges.append([prev + 1, x - 1]) }
        prev = x
    }
    return ranges
}
```

<p class="dsa-note">One rule handles all three cases.</p><p class="dsa-why"><b>Why is <code>upper + 1</code> safe?</b> Swift's Int is 64-bit, and upper ≤ 10⁹. In a language with 32-bit ints, <code>upper + 1</code> could overflow at 2³¹ − 1, which is a classic follow-up.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[0, 1, 3, 50, 75]</code>, lower = 0, upper = 99 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>prev</th><th>x − prev</th><th>Range added</th></tr></thead><tbody><tr><td>0</td><td>−1</td><td>1</td><td>—</td></tr><tr><td>1</td><td>0</td><td>1</td><td>—</td></tr><tr><td>3</td><td>1</td><td>2</td><td>[2, 2]</td></tr><tr><td>50</td><td>3</td><td>47</td><td>[4, 49]</td></tr><tr><td>75</td><td>50</td><td>25</td><td>[51, 74]</td></tr><tr class="hit"><td>100 (sentinel)</td><td>75</td><td>25</td><td>[76, 99] ✓</td></tr></tbody></table></div>

<p class="dsa-note">The sentinel 100 = upper + 1 produces the last range with no special case.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Walk every value</td><td>O(upper − lower)</td><td>O(n)</td><td>Never: range can be 2 × 10⁹</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Three cases</td><td>O(n)</td><td>O(1)</td><td>Explicit and fine</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sentinels</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Gaps around a sorted list with <b>boundaries</b> → add <b>sentinels</b> so the ends behave like the middle.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty nums → [[lower, upper]] · nums covers everything → [] · lower == upper · a gap of exactly one number ([2, 2]).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/summary-ranges/">#228 Summary Ranges</a> · <a href="/notes/dsa/intervals/insert-interval/">#57 Insert Interval</a> · #352 Data Stream as Disjoint Intervals</p></div><div class="tk hue-green"><span class="num">In one line</span><p>prev = lower − 1; for each x then upper + 1: if x − prev > 1, add [prev + 1, x − 1]; prev = x. O(n), O(1).</p></div></div>
