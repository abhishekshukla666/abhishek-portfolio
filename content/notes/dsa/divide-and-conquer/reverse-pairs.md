---
{
 "title": "Reverse Pairs",
 "lc": 493,
 "difficulty": "Hard",
 "tags": [
  "Merge sort",
  "Counting",
  "Two pointers"
 ],
 "chapter": "Divide and Conquer",
 "chapterNum": "16",
 "chapterSlug": "divide-and-conquer",
 "hue": "purple",
 "subtopic": "Divide and conquer problems",
 "weight": 5,
 "technique": "Count across halves before merging",
 "description": "Count pairs i  2 · nums[j].",
 "problem": [
  "Count pairs i &lt; j with nums[i] &gt; 2 · nums[j].",
  "Merge sort makes both halves sorted before the merge. Then, for each left element, the right elements it beats form a prefix of the right half, and that prefix only grows as you move right through the left half."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 · 10⁴; values within 32-bit range.",
  "2 · nums[j] needs 64 bits (Swift's Int is fine)."
 ],
 "example": "[1, 3, 2, 3, 1]    → 2\n[2, 4, 3, 5, 1]    → 3",
 "exampleNote": "First: (3, 1) at indices 1, 4 and 3, 4.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Longest Nice Substring",
  "url": "/notes/dsa/divide-and-conquer/longest-nice-substring/"
 },
 "next": {
  "title": "Count of Range Sum",
  "url": "/notes/dsa/divide-and-conquer/count-of-range-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> test every i &lt; j.</p>

<ol><li>count += nums[i] &gt; 2 · nums[j].</li></ol>

```swift
func reversePairs(_ nums: [Int]) -> Int {
    var count = 0
    for i in nums.indices {
        for j in (i + 1)..<nums.count where nums[i] > 2 * nums[j] {
            count += 1
        }
    }
    return count
}
```

<p class="dsa-note">1.25 · 10⁹ pairs at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Merge sort, counting across the halves" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> count inside each half recursively. Across halves (both sorted): for each i in the left half, advance j while a[i] &gt; 2 · a[j]; j − mid pairs. Then merge as usual.</p>

<ol><li>count = left + right.</li><li>j pointer over the right half, never moving back.</li><li>Merge into tmp.</li></ol>

```swift
func reversePairs(_ nums: [Int]) -> Int {
    var a = nums, tmp = nums
    func sortCount(_ lo: Int, _ hi: Int) -> Int {  // a[lo..<hi]
        guard hi - lo > 1 else { return 0 }
        let mid = (lo + hi) / 2
        var count = sortCount(lo, mid) + sortCount(mid, hi)
        var j = mid
        for i in lo..<mid {  // both halves are sorted now
            while j < hi && a[i] > 2 * a[j] { j += 1 }
            count += j - mid
        }
        var i = lo, k = lo; j = mid  // merge a[lo..<mid], a[mid..<hi]
        while i < mid || j < hi {
            if j == hi || (i < mid && a[i] <= a[j]) {
                tmp[k] = a[i]; i += 1
            } else {
                tmp[k] = a[j]; j += 1
            }
            k += 1
        }
        for t in lo..<hi { a[t] = tmp[t] }
        return count
    }
    return sortCount(0, a.count)
}
```

<p class="dsa-note">Counting and merging are separate loops: the counting condition isn't the merge order.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1, 3, 2, 3, 1]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Halves (sorted)</th><th>Cross pairs</th><th>Running count</th></tr></thead><tbody><tr><td>[1] | [3]</td><td>0</td><td>0</td></tr><tr><td>[2] | [3, 1] → [1, 3]</td><td>2 &gt; 2? no</td><td>0</td></tr><tr><td>[1, 3] | [1, 2, 3]</td><td>3 &gt; 2·1 → 1</td><td>1</td></tr><tr class="hit"><td>Inside [3, 1]</td><td>3 &gt; 2·1 → 1</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Merge sort count</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count pairs i &lt; j with a condition comparing a[i] and a[j] → <b>merge sort</b>, count across halves while both are sorted.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Negatives (2 · a[j] flips sense) · large values · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-data-structures/count-of-smaller-numbers-after-self/">#315 Count of Smaller Numbers After Self</a> · <a href="/notes/dsa/divide-and-conquer/count-of-range-sum/">#327 Count of Range Sum</a> · <a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sortCount(left) + sortCount(right) + Σ (j − mid) with j advancing while a[i] &gt; 2a[j]; then merge.</p></div></div>
