---
{
 "title": "Longest Arithmetic Subsequence",
 "lc": 1027,
 "difficulty": "Medium",
 "tags": [
  "DP over (index, difference)"
 ],
 "chapter": "Longest Increasing Subsequence",
 "chapterNum": "29",
 "chapterSlug": "longest-increasing-subsequence",
 "hue": "coral",
 "subtopic": "",
 "weight": 5,
 "technique": "dp[i][d] = longest arithmetic run ending at i with step d",
 "description": "Return the length of the longest arithmetic subsequence of nums (a subsequence whose consecutive differences are all equal).",
 "problem": [
  "Return the length of the longest arithmetic subsequence of nums (a subsequence whose consecutive differences are all equal).",
  "Any two elements j &lt; i start a run with difference d = nums[i] − nums[j]. A run ending at j with the same d extends by one. So store, for every index, the best length for each difference."
 ],
 "constraints": [
  "2 ≤ n ≤ 1000; 0 ≤ nums[i] ≤ 500."
 ],
 "example": "[3, 6, 9, 12] → 4\n[9, 4, 7, 2, 10] → 3\n[20, 1, 15, 3, 10, 5, 8] → 4",
 "exampleNote": "Second: 4, 7, 10. Third: 20, 15, 10, 5.",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(n · 1001)"
 },
 "prev": {
  "title": "Maximum Length of Pair Chain",
  "url": "/notes/dsa/longest-increasing-subsequence/maximum-length-of-pair-chain/"
 },
 "next": {
  "title": "Russian Doll Envelopes",
  "url": "/notes/dsa/longest-increasing-subsequence/russian-doll-envelopes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Fix the first two, extend greedily" time="O(n³)" space="O(1)" >}}
<p><b>Idea.</b> the first two elements fix the difference. Then scan forward and take every element equal to last + d; taking the earliest match is never worse.</p>

<ol><li>For each pair (i, j): d = nums[j] − nums[i].</li><li>Walk k &gt; j, extend when nums[k] − last == d.</li><li>Track the best count.</li></ol>

```swift
func longestArithSeqLength(_ nums: [Int]) -> Int {
    let n = nums.count
    var best = 2
    for i in 0..<n {
        for j in i + 1..<n {
            let d = nums[j] - nums[i]
            var last = nums[j], count = 2
            for k in j + 1..<n where nums[k] - last == d {
                count += 1
                last = nums[k]
            }
            best = max(best, count)
        }
    }
    return best
}
```

<p class="dsa-note">10⁹ steps at n = 1000: too slow, but obviously correct.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="dp[index][difference]" time="O(n²)" space="O(n · 1001)" >}}
<p><b>Idea.</b> differences lie in −500 … 500, so shift by 500 and use an array. dp[i][d] = max(dp[j][d], 1) + 1: either extend a run ending at j or start a new pair.</p>

<ol><li>For i, for j &lt; i: d = nums[i] − nums[j] + 500.</li><li>dp[i][d] = max(dp[j][d], 1) + 1.</li><li>Track the maximum.</li></ol>

```swift
func longestArithSeqLength(_ nums: [Int]) -> Int {
    let n = nums.count
    let row = [Int](repeating: 0, count: 1001)
    var dp = [[Int]](repeating: row, count: n), best = 2
    for i in 0..<n {
        for j in 0..<i {
            let d = nums[i] - nums[j] + 500  // shift to 0...1000
            dp[i][d] = max(dp[j][d], 1) + 1  // extend or start
            best = max(best, dp[i][d])
        }
    }
    return best
}
```

<p class="dsa-note">A dictionary per index works too when values are unbounded.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[3, 6, 9, 12] · approach 2 (d unshifted)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Pairs (j → i)</th><th>Best for d = 3</th></tr></thead><tbody><tr><td>1 (6)</td><td>3 → 6: d 3</td><td>2</td></tr><tr><td>2 (9)</td><td>3 → 9: d 6 = 2 · 6 → 9: d 3</td><td>3</td></tr><tr class="hit"><td>3 (12)</td><td>… 9 → 12: d 3</td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Greedy extension</td><td>O(n³)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>dp[i][d]</td><td>O(n²)</td><td>O(n · range)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest subsequence with a <b>fixed step</b> → state = (end index, difference).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 2 → 2 · all equal (d = 0) → n · negative differences (shift).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1218 Longest Arithmetic Subsequence of Given Difference · #446 Arithmetic Slices II · #873 Length of Longest Fibonacci Subsequence</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[i][d] = max(dp[j][d], 1) + 1 over j &lt; i.</p></div></div>
