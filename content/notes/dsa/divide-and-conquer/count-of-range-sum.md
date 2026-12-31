---
{
 "title": "Count of Range Sum",
 "lc": 327,
 "difficulty": "Hard",
 "tags": [
  "Merge sort",
  "Prefix sum",
  "Two pointers"
 ],
 "chapter": "Divide and Conquer",
 "chapterNum": "16",
 "chapterSlug": "divide-and-conquer",
 "hue": "purple",
 "subtopic": "Divide and conquer problems",
 "weight": 6,
 "technique": "Count prefix pairs with pre[j] − pre[i] in range",
 "description": "Count the subarrays whose sum lies in [lower, upper].",
 "problem": [
  "Count the subarrays whose sum lies in [lower, upper].",
  "Subarray sum = pre[j] − pre[i] for i &lt; j. Sorting the prefix sums by merge sort lets you count, for each left prefix, the window of right prefixes that land in range."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; values within 32-bit range."
 ],
 "example": "[-2, 5, -1], [-2, 2] → 3\n[0], [0, 0]          → 1",
 "exampleNote": "Sums −2, −1 and 2 (the whole array) are in range.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Reverse Pairs",
  "url": "/notes/dsa/divide-and-conquer/reverse-pairs/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="All pairs of prefix sums" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> every pair i &lt; j of prefix sums is one subarray.</p>

<ol><li>pre[0] = 0, …</li><li>Count pre[j] − pre[i] in range.</li></ol>

```swift
func countRangeSum(_ nums: [Int], _ lower: Int,
                   _ upper: Int) -> Int {
    var pre = [0]
    for x in nums { pre.append(pre.last! + x) }
    var count = 0
    for i in pre.indices {
        for j in (i + 1)..<pre.count
        where (lower...upper).contains(pre[j] - pre[i]) {
            count += 1
        }
    }
    return count
}
```

<p class="dsa-note">5 · 10⁹ pairs at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Merge sort on prefix sums" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> with both halves sorted, for each i in the left half the valid j in the right half form a window [a, b): a is the first with pre[a] − pre[i] ≥ lower, b the first with &gt; upper. Both only move forward as pre[i] grows.</p>

<ol><li>Recurse on halves of pre.</li><li>For each i: advance a and b; count += b − a.</li><li>Merge.</li></ol>

```swift
func countRangeSum(_ nums: [Int], _ lower: Int,
                   _ upper: Int) -> Int {
    var pre = [0]
    for x in nums { pre.append(pre.last! + x) }
    var tmp = pre
    func sortCount(_ lo: Int, _ hi: Int) -> Int {  // pre[lo..<hi]
        guard hi - lo > 1 else { return 0 }
        let mid = (lo + hi) / 2
        var count = sortCount(lo, mid) + sortCount(mid, hi)
        var a = mid, b = mid  // window of valid j
        for i in lo..<mid {
            while a < hi && pre[a] - pre[i] < lower { a += 1 }
            while b < hi && pre[b] - pre[i] <= upper { b += 1 }
            count += b - a
        }
        var p = lo, q = mid, k = lo  // merge
        while p < mid || q < hi {
            if q == hi || (p < mid && pre[p] <= pre[q]) {
                tmp[k] = pre[p]; p += 1
            } else {
                tmp[k] = pre[q]; q += 1
            }
            k += 1
        }
        for t in lo..<hi { pre[t] = tmp[t] }
        return count
    }
    return sortCount(0, pre.count)
}
```

<p class="dsa-note">Same skeleton as Reverse Pairs, with a two-sided window.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[−2, 5, −1]</code>, [−2, 2]: pre = <code>[0, −2, 3, 2]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Halves (sorted)</th><th>Pairs in range</th><th>count</th></tr></thead><tbody><tr><td>[0] | [−2]</td><td>−2 − 0 = −2 ✓</td><td>1</td></tr><tr><td>[3] | [2]</td><td>2 − 3 = −1 ✓</td><td>2</td></tr><tr class="hit"><td>[−2, 0] | [2, 3]</td><td>from −2: none; from 0: 2 ✓</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All prefix pairs</td><td>O(n²)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Merge sort window</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count subarrays with sum in a range → <b>prefix sums</b> + merge sort with a <b>two-pointer window</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>lower == upper · negatives · large sums (64-bit).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/reverse-pairs/">#493 Reverse Pairs</a> · <a href="/notes/dsa/prefix-sum/subarray-sum-equals-k/">#560 Subarray Sum Equals K</a> · <a href="/notes/dsa/advanced-data-structures/count-of-smaller-numbers-after-self/">#315 Count of Smaller Numbers After Self</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>pre sums; in each merge, for each left i count right j with pre[j] − pre[i] ∈ [lower, upper] via two pointers.</p></div></div>
