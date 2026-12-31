---
{
 "title": "Count Partitions With Max-Min Difference at Most K",
 "lc": 3578,
 "difficulty": "Medium",
 "tags": [
  "DP",
  "Monotonic deque",
  "Prefix sum"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Monotonic deque",
 "weight": 13,
 "technique": "dp[r + 1] = Σ dp[left…r]",
 "description": "Count the ways to cut nums into contiguous segments where every segment has max − min ≤ k, modulo 10⁹ + 7.",
 "problem": [
  "Count the ways to cut nums into contiguous segments where every segment has max − min ≤ k, modulo 10⁹ + 7.",
  "dp[i] = ways to cut the first i values. The last segment ends at r and can start anywhere from left(r) to r, where left(r) is the sliding-window boundary. So dp[r + 1] is a range sum of dp."
 ],
 "constraints": [
  "2 ≤ n ≤ 5 · 10⁴; 0 ≤ k ≤ 10⁹."
 ],
 "example": "[9, 4, 1, 3, 7], k = 4 → 6\n[3, 3, 4], k = 0       → 2",
 "exampleNote": "[3, 3, 4] splits as [3][3][4] or [3, 3][4].",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Find the Most Competitive Subsequence",
  "url": "/notes/dsa/queues/find-the-most-competitive-subsequence/"
 },
 "next": {
  "title": "Sliding Window Maximum",
  "url": "/notes/dsa/queues/sliding-window-maximum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="For each end, extend the last segment left" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> for each r, walk l leftwards keeping max and min; while valid, add dp[l].</p>

<ol><li>dp[0] = 1.</li><li>For r: l = r down to 0 while mx − mn ≤ k: dp[r + 1] += dp[l].</li></ol>

```swift
func countPartitions(_ nums: [Int], _ k: Int) -> Int {
    let mod = 1_000_000_007, n = nums.count
    var dp = [Int](repeating: 0, count: n + 1)
    dp[0] = 1  // empty prefix
    for r in 0..<n {
        var mx = nums[r], mn = nums[r]
        for l in stride(from: r, through: 0, by: -1) {
            mx = max(mx, nums[l]); mn = min(mn, nums[l])
            if mx - mn > k { break }
            dp[r + 1] = (dp[r + 1] + dp[l]) % mod
        }
    }
    return dp[n]
}
```

<p class="dsa-note">Quadratic for all-equal arrays.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sliding window + prefix sums of dp" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the valid starts for segment end r form one window [left, r], found with max / min deques. Their dp values are summed with a prefix array.</p>

<ol><li>Window as in #1438 gives left.</li><li>dp[r + 1] = pre[r + 1] − pre[left].</li><li>pre[r + 2] = pre[r + 1] + dp[r + 1].</li></ol>

```swift
func countPartitions(_ nums: [Int], _ k: Int) -> Int {
    let mod = 1_000_000_007, n = nums.count
    var dp = [Int](repeating: 0, count: n + 1)
    var pre = [Int](repeating: 0, count: n + 2)
    dp[0] = 1; pre[1] = 1  // pre[i] = dp[0] + … + dp[i − 1]
    var maxQ: [Int] = [], minQ: [Int] = []
    var mh = 0, nh = 0, left = 0
    for (r, x) in nums.enumerated() {
        while maxQ.count > mh && nums[maxQ.last!] <= x {
            maxQ.removeLast()
        }
        while minQ.count > nh && nums[minQ.last!] >= x {
            minQ.removeLast()
        }
        maxQ.append(r); minQ.append(r)
        while nums[maxQ[mh]] - nums[minQ[nh]] > k {
            left += 1
            if maxQ[mh] < left { mh += 1 }
            if minQ[nh] < left { nh += 1 }
        }
        dp[r + 1] = (pre[r + 1] - pre[left] + mod) % mod
        pre[r + 2] = (pre[r + 1] + dp[r + 1]) % mod
    }
    return dp[n]
}
```

<p class="dsa-note">pre[i] = dp[0] + … + dp[i − 1].</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3, 3, 4]</code>, k = 0 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r, x</th><th>left</th><th>dp[r + 1] = Σ dp[left…r]</th><th>pre</th></tr></thead><tbody><tr><td></td><td class=mono></td><td class=mono>dp[0] = 1</td><td class=mono>1</td></tr><tr><td>0, 3</td><td class=mono>0</td><td class=mono>dp[0] = 1</td><td class=mono>1 2</td></tr><tr><td>1, 3</td><td class=mono>0</td><td class=mono>dp[0] + dp[1] = 2</td><td class=mono>1 2 4</td></tr><tr class="hit"><td>2, 4</td><td class=mono>2</td><td class=mono>dp[2] = 2</td><td class=mono>→ 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Extend left</td><td>O(n²)</td><td>O(n)</td><td>Direct DP</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Window + prefix</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count partitions where each piece satisfies a window condition → <b>dp over prefixes</b> + <b>sliding window</b> + <b>prefix sums</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 · whole array valid (2ⁿ⁻¹ ways) · the modulo.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/longest-continuous-subarray-with-absolute-diff-limit/">#1438 Longest Continuous Subarray With Absolute Diff ≤ Limit</a> · <a href="/notes/dsa/queues/continuous-subarrays/">#2762 Continuous Subarrays</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/decode-ways/">#91 Decode Ways</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[0] = 1; window gives left; dp[r + 1] = pre[r + 1] − pre[left]; extend pre.</p></div></div>
