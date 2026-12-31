---
{
 "title": "Split Array Largest Sum",
 "lc": 410,
 "difficulty": "Hard",
 "tags": [
  "Search the answer",
  "DP"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search on answer",
 "weight": 17,
 "technique": "Smallest cap that needs ≤ k parts",
 "description": "Split nums into k non-empty contiguous parts so the largest part sum is as small as possible. Return that sum.",
 "problem": [
  "Split <code>nums</code> into <b>k</b> non-empty contiguous parts so the <b>largest part sum</b> is as small as possible. Return that sum.",
  "Ship-within-days in disguise: k days, and each part is a day's load. Search the cap and count how many parts the greedy split needs."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; 0 ≤ nums[i] ≤ 10⁶; 1 ≤ k ≤ min(50, n)."
 ],
 "example": "[7, 2, 5, 10, 8], k = 2 → 18\n  ([7, 2, 5] | [10, 8])\n[1, 2, 3, 4, 5], k = 2 → 9",
 "exampleNote": "Parts must be contiguous and keep their order.",
 "approachCount": 3,
 "best": {
  "time": "O(n log sum)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Magnetic Force Between Two Balls",
  "url": "/notes/dsa/binary-search/magnetic-force-between-two-balls/"
 },
 "next": {
  "title": "Search a 2D Matrix",
  "url": "/notes/dsa/binary-search/search-a-2d-matrix/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every cut (recursion)" time="O(nᵏ)" space="O(k)" >}}
<p><b>Idea.</b> choose where the first part ends, then solve the rest with k − 1 parts; take the best worst-part.</p>

<ol><li>k == 1 → the sum of the rest.</li><li>For each end leaving room for k − 1 parts: max(this part, best(rest)).</li><li>Minimise.</li></ol>

```swift
func splitArray(_ nums: [Int], _ k: Int) -> Int {
    func best(_ start: Int, _ parts: Int) -> Int {
        if parts == 1 { return nums[start...].reduce(0, +) }
        var result = Int.max, sum = 0
        for end in start...(nums.count - parts) {
            sum += nums[end]
            result = min(result, max(sum, best(end + 1, parts - 1)))
        }
        return result
    }
    return best(0, k)
}
```

<p class="dsa-note">Exponential without memoisation.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="DP over prefixes" time="O(k · n²)" space="O(k · n)" >}}
<p><b>Idea.</b> dp[p][i] = best largest sum when the first i numbers form p parts. The last part is j…i − 1 for some j.</p>

<ol><li>dp[0][0] = 0.</li><li>dp[p][i] = min over j of max(dp[p − 1][j], sum(j..&lt;i)).</li><li>Answer dp[k][n].</li></ol>

```swift
func splitArray(_ nums: [Int], _ k: Int) -> Int {
    let n = nums.count
    var prefix = [0]
    for x in nums { prefix.append(prefix.last! + x) }
    let row = [Int](repeating: Int.max, count: n + 1)
    var dp = [[Int]](repeating: row, count: k + 1)
    dp[0][0] = 0
    for p in 1...k {
        for i in 1...n {
            for j in (p - 1)..<i where dp[p - 1][j] != Int.max {
                let last = prefix[i] - prefix[j]
                dp[p][i] = min(dp[p][i], max(dp[p - 1][j], last))
            }
        }
    }
    return dp[k][n]
}
```

<p class="dsa-note">2.5 × 10⁷ steps at the limits: fine, but slower.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Binary search the cap, greedy count" time="O(n log sum)" space="O(1)" >}}
<p><b>Idea.</b> a cap is feasible if the greedy split needs at most k parts. Larger caps need fewer parts, so search caps in [max, sum].</p>

<ol><li>lo = max(nums), hi = sum(nums).</li><li>parts(mid) ≤ k → hi = mid; else lo = mid + 1.</li></ol>

```swift
func splitArray(_ nums: [Int], _ k: Int) -> Int {
    var lo = nums.max()!, hi = nums.reduce(0, +)
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if parts(nums, mid) <= k { hi = mid } else { lo = mid + 1 }
    }
    return lo
}

private func parts(_ nums: [Int], _ cap: Int) -> Int {
    var count = 1, sum = 0
    for x in nums {
        if sum + x > cap { count += 1; sum = 0 }
        sum += x
    }
    return count
}
```

<p class="dsa-note">Exactly Capacity To Ship Packages.</p><p class="dsa-why"><b>≤ k, not == k:</b> if the greedy uses fewer parts, any part can be split further without raising the maximum (values are ≥ 0), so exactly k parts is still possible.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[7, 2, 5, 10, 8]</code>, k = 2 · approach 3 (lo = 10, hi = 32)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>Parts needed</th><th>Action</th></tr></thead><tbody><tr><td>10</td><td>32</td><td>21</td><td>2</td><td>hi = 21</td></tr><tr><td>10</td><td>21</td><td>15</td><td>3</td><td>lo = 16</td></tr><tr><td>16</td><td>21</td><td>18</td><td>2</td><td>hi = 18</td></tr><tr class="hit"><td>16</td><td>18</td><td>17</td><td>3</td><td>lo = 18 → 18 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Cap 17 forces [7, 2, 5] [10] [8].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(nᵏ)</td><td>O(k)</td><td>Tiny input</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix DP</td><td>O(k · n²)</td><td>O(k · n)</td><td>Exact DP</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Search the cap</td><td>O(n log sum)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Minimise the largest</b> part of an ordered split into k parts → binary search the cap.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 → total · k = n → max element · zeros in the array.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/capacity-to-ship-packages-within-d-days/">#1011 Capacity To Ship Packages Within D Days</a> · <a href="/notes/dsa/binary-search/koko-eating-bananas/">#875 Koko Eating Bananas</a> · #1231 Divide Chocolate</p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = max, hi = sum; parts(mid) ≤ k ? hi = mid : lo = mid + 1. Greedy parts count.</p></div></div>
