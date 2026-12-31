---
{
 "title": "Min Cost Climbing Stairs",
 "lc": 746,
 "difficulty": "Easy",
 "tags": [
  "1-D DP",
  "Minimum cost"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "Linear recurrences",
 "weight": 3,
 "technique": "Cheapest way onto step i comes from i − 1 or i − 2",
 "description": "Paying cost[i] lets you climb 1 or 2 steps from step i. You may start on step 0 or 1. Return the minimum cost to reach the top (just past the last step).",
 "problem": [
  "Paying cost[i] lets you climb 1 or 2 steps from step i. You may start on step 0 or 1. Return the minimum cost to reach the top (just past the last step).",
  "To stand on step i you came from i − 1 (paying its cost) or i − 2 (paying its cost). Take the cheaper. Starting on 0 or 1 is free, so both start at 0."
 ],
 "constraints": [
  "2 ≤ cost.length ≤ 1000; 0 ≤ cost[i] ≤ 999."
 ],
 "example": "[10, 15, 20] → 15\n[1, 100, 1, 1, 1, 100, 1, 1, 100, 1]\n→ 6",
 "exampleNote": "First: start at 1, pay 15, jump two to the top.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Climbing Stairs",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/climbing-stairs/"
 },
 "next": {
  "title": "House Robber",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/house-robber/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion from each step" time="O(2ⁿ)" space="O(n) stack" >}}
<p><b>Idea.</b> f(i) = cost of leaving from step i = cost[i] + the cheaper of f(i + 1), f(i + 2); past the end costs 0.</p>

<ol><li>f(i ≥ n) = 0.</li><li>f(i) = cost[i] + min(f(i + 1), f(i + 2)).</li><li>Answer min(f(0), f(1)).</li></ol>

```swift
func minCostClimbingStairs(_ cost: [Int]) -> Int {
    func f(_ i: Int) -> Int {  // cheapest from step i to the top
        i >= cost.count ? 0 : cost[i] + min(f(i + 1), f(i + 2))
    }
    return min(f(0), f(1))
}
```

<p class="dsa-note">Recomputes suffixes exponentially often.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Table: cost to stand on step i" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> dp[i] = cheapest way to stand on step i. dp[0] = dp[1] = 0; the top is step n.</p>

<ol><li>dp[i] = min(dp[i − 1] + cost[i − 1], dp[i − 2] + cost[i − 2]).</li><li>Return dp[n].</li></ol>

```swift
func minCostClimbingStairs(_ cost: [Int]) -> Int {
    let n = cost.count
    var dp = [Int](repeating: 0, count: n + 1)  // free start on 0 or 1
    for i in 2...n {
        dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])
    }
    return dp[n]
}
```

<p class="dsa-note">Forward direction; the recursion went backwards.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two variables" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> only the costs to stand on the last two steps are needed.</p>

<ol><li>a = b = 0.</li><li>For i in 2…n: (a, b) = (b, min(b + cost[i − 1], a + cost[i − 2])).</li><li>Return b.</li></ol>

```swift
func minCostClimbingStairs(_ cost: [Int]) -> Int {
    var a = 0, b = 0  // cost to stand on i − 2, i − 1
    for i in 2...cost.count {
        (a, b) = (b, min(b + cost[i - 1], a + cost[i - 2]))
    }
    return b
}
```

<p class="dsa-note">Rolling the table down to two cells.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[10, 15, 20] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>From i − 1</th><th>From i − 2</th><th>dp[i]</th></tr></thead><tbody><tr><td>0, 1</td><td></td><td></td><td>0, 0</td></tr><tr><td>2</td><td>0 + 15</td><td>0 + 10</td><td>10</td></tr><tr class="hit"><td>3 (top)</td><td>10 + 20</td><td>0 + 15</td><td>15 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(2ⁿ)</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(n)</td><td>O(n)</td><td>Clear states</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two variables</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Cheapest way along a line with <b>small jumps</b> → dp[i] = min over the previous few states + their cost.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Two steps → min of the two · zero costs · the top is past the last index.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/climbing-stairs/">#70 Climbing Stairs</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/house-robber/">#198 House Robber</a> · #1137 N-th Tribonacci Number</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[i] = min(dp[i − 1] + cost[i − 1], dp[i − 2] + cost[i − 2]).</p></div></div>
