---
{
 "title": "House Robber",
 "lc": 198,
 "difficulty": "Medium",
 "tags": [
  "1-D DP",
  "Take or skip"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "Linear recurrences",
 "weight": 4,
 "technique": "Best up to i = max(skip i, take i + best up to i − 2)",
 "description": "nums[i] is the money in house i. You can't rob two adjacent houses. Return the most money you can rob.",
 "problem": [
  "nums[i] is the money in house i. You can't rob two adjacent houses. Return the most money you can rob.",
  "At each house there are two choices: skip it (keep the best so far) or rob it (its money plus the best up to two houses back). The answer only ever depends on the last two best values."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; 0 ≤ nums[i] ≤ 400."
 ],
 "example": "[1, 2, 3, 1] → 4\n[2, 7, 9, 3, 1] → 12",
 "exampleNote": "Second: houses 0, 2, 4 → 2 + 9 + 1.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Min Cost Climbing Stairs",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/min-cost-climbing-stairs/"
 },
 "next": {
  "title": "House Robber II",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/house-robber-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion: take or skip" time="O(2ⁿ)" space="O(n) stack" >}}
<p><b>Idea.</b> rob(i) = best from house i onward = max(rob(i + 1), nums[i] + rob(i + 2)).</p>

<ol><li>Past the end → 0.</li><li>max(skip, take).</li></ol>

```swift
func rob(_ nums: [Int]) -> Int {
    func best(_ i: Int) -> Int {  // best from house i onward
        i >= nums.count ? 0 : max(best(i + 1), nums[i] + best(i + 2))
    }
    return best(0)
}
```

<p class="dsa-note">The same suffixes are solved many times.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Table over prefixes" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> dp[i] = best using the first i houses. dp[i] = max(dp[i − 1], dp[i − 2] + nums[i − 1]).</p>

<ol><li>dp[0] = 0, dp[1] = nums[0].</li><li>Fill left to right.</li><li>Return dp[n].</li></ol>

```swift
func rob(_ nums: [Int]) -> Int {
    let n = nums.count
    var dp = [Int](repeating: 0, count: n + 1)  // first i houses
    dp[1] = nums[0]
    for i in stride(from: 2, through: n, by: 1) {
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i - 1])
    }
    return dp[n]
}
```

<p class="dsa-note">One extra cell at the front avoids index checks.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two variables" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> prev = best two houses back, cur = best up to the last house.</p>

<ol><li>prev = cur = 0.</li><li>For each x: (prev, cur) = (cur, max(cur, prev + x)).</li><li>Return cur.</li></ol>

```swift
func rob(_ nums: [Int]) -> Int {
    var prev = 0, cur = 0  // best up to i − 2, i − 1
    for x in nums { (prev, cur) = (cur, max(cur, prev + x)) }
    return cur
}
```

<p class="dsa-note">The building block for House Robber II and Delete and Earn.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[2, 7, 9, 3, 1] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>prev</th><th>cur</th></tr></thead><tbody><tr><td>2</td><td>0</td><td>2</td></tr><tr><td>7</td><td>2</td><td>7</td></tr><tr><td>9</td><td>7</td><td>11</td></tr><tr><td>3</td><td>11</td><td>11</td></tr><tr class="hit"><td>1</td><td>11</td><td>12 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(2ⁿ)</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(n)</td><td>O(n)</td><td>Reconstruct choices</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two variables</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pick items for max value with <b>no two adjacent</b> → take/skip DP over the last two states.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One house · all zeros · two large houses separated by one.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/house-robber-ii/">#213 House Robber II</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/delete-and-earn/">#740 Delete and Earn</a> · <a href="/notes/dsa/advanced-dp/house-robber-iii/">#337 House Robber III</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>(prev, cur) = (cur, max(cur, prev + x)).</p></div></div>
