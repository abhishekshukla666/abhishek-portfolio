---
{
 "title": "Minimum Cost For Tickets",
 "lc": 983,
 "difficulty": "Medium",
 "tags": [
  "1-D DP",
  "Unbounded choices"
 ],
 "chapter": "Knapsack",
 "chapterNum": "27",
 "chapterSlug": "knapsack",
 "hue": "coral",
 "subtopic": "Unbounded knapsack",
 "weight": 9,
 "technique": "On each travel day, the pass covering it was bought 1, 7 or 30 days back",
 "description": "You travel on the given days of a year. Passes cost costs[0] (1 day), costs[1] (7 days) and costs[2] (30 days), and can be bought any number of times. Retu",
 "problem": [
  "You travel on the given days of a year. Passes cost costs[0] (1 day), costs[1] (7 days) and costs[2] (30 days), and can be bought any number of times. Return the minimum total cost to cover every travel day.",
  "Look at the last travel day d. Some pass covers it: a 1-day pass (cost + best up to d − 1), a 7-day pass (cost + best up to d − 7) or a 30-day pass. Non-travel days cost nothing extra. Like Coin Change, the three passes are reusable \"coins\"."
 ],
 "constraints": [
  "1 ≤ days.length ≤ 365; 1 ≤ days[i] ≤ 365, strictly increasing; costs.length = 3; costs[i] ≤ 1000."
 ],
 "example": "days [1, 4, 6, 7, 8, 20]\ncosts [2, 7, 15] → 11\ndays [1…10, 30, 31]\ncosts [2, 7, 15] → 17",
 "exampleNote": "First: 1-day on day 1, 7-day for 4–10, 1-day on day 20.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Perfect Squares",
  "url": "/notes/dsa/knapsack/perfect-squares/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memo on the next uncovered travel day" time="O(n · 30)" space="O(n)" >}}
<p><b>Idea.</b> f(i) = cheapest way to cover days[i…]. Buy a pass on days[i]; skip past every day it covers.</p>

<ol><li>f(n) = 0.</li><li>For each pass: j = first day not covered; c + f(j).</li><li>Take the minimum.</li></ol>

```swift
func mincostTickets(_ days: [Int], _ costs: [Int]) -> Int {
    var memo = [Int](repeating: -1, count: days.count + 1)
    func f(_ i: Int) -> Int {  // cover days[i...]
        if i == days.count { return 0 }
        if memo[i] >= 0 { return memo[i] }
        var best = Int.max
        for (len, c) in zip([1, 7, 30], costs) {
            var j = i
            while j < days.count && days[j] < days[i] + len { j += 1 }
            best = min(best, c + f(j))
        }
        memo[i] = best
        return best
    }
    return f(0)
}
```

<p class="dsa-note">The skip loop runs at most 30 steps per pass.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Table over calendar days" time="O(last day)" space="O(last day)" >}}
<p><b>Idea.</b> dp[d] = cheapest cover of all travel days ≤ d. Non-travel day: dp[d] = dp[d − 1]. Travel day: min of the three passes ending today.</p>

<ol><li>dp[0] = 0.</li><li>Travel day d: min(dp[d − 1] + c₀, dp[d − 7] + c₁, dp[d − 30] + c₂), clamping indices at 0.</li><li>Return dp[last].</li></ol>

```swift
func mincostTickets(_ days: [Int], _ costs: [Int]) -> Int {
    let travel = Set(days), last = days.last!
    var dp = [Int](repeating: 0, count: last + 1)
    for d in 1...last {
        guard travel.contains(d) else { dp[d] = dp[d - 1]; continue }
        dp[d] = min(dp[d - 1] + costs[0],
                    dp[max(0, d - 7)] + costs[1],
                    dp[max(0, d - 30)] + costs[2])
    }
    return dp[last]
}
```

<p class="dsa-note">At most 366 cells.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Travel days only, two pointers" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> dp[i + 1] = cheapest for the first i + 1 travel days. Pointers j7 and j30 mark the first travel day still inside a 7- or 30-day pass ending at days[i]; they only move forward.</p>

<ol><li>Advance j7 while days[j7] ≤ days[i] − 7 (same for j30).</li><li>dp[i + 1] = min(dp[i] + c₀, dp[j7] + c₁, dp[j30] + c₂).</li></ol>

```swift
func mincostTickets(_ days: [Int], _ costs: [Int]) -> Int {
    let n = days.count
    var dp = [Int](repeating: 0, count: n + 1), j7 = 0, j30 = 0
    for i in 0..<n {
        while days[j7] <= days[i] - 7 { j7 += 1 }
        while days[j30] <= days[i] - 30 { j30 += 1 }
        dp[i + 1] = min(dp[i] + costs[0],
                        dp[j7] + costs[1], dp[j30] + costs[2])
    }
    return dp[n]
}
```

<p class="dsa-note">Independent of the calendar length.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">days [1, 4, 6, 7, 8, 20], costs [2, 7, 15] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i (day)</th><th>1-day</th><th>7-day</th><th>30-day</th><th>dp[i + 1]</th></tr></thead><tbody><tr><td>0 (1)</td><td>0 + 2</td><td>0 + 7</td><td>0 + 15</td><td>2</td></tr><tr><td>1 (4)</td><td>4</td><td>7</td><td>15</td><td>4</td></tr><tr><td>2 (6)</td><td>6</td><td>7</td><td>15</td><td>6</td></tr><tr><td>3 (7)</td><td>8</td><td>7</td><td>15</td><td>7</td></tr><tr><td>4 (8)</td><td>9</td><td>2 + 7 = 9</td><td>15</td><td>9</td></tr><tr class="hit"><td>5 (20)</td><td>11</td><td>9 + 7 = 16</td><td>15</td><td>11 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(30n)</td><td>O(n)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Calendar table</td><td>O(365)</td><td>O(365)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Cover events with <b>reusable passes of fixed lengths</b> → dp over time, looking back each pass length.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One day → min cost · a 7-day pass cheaper than a 1-day · days far apart.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/coin-change/">#322 Coin Change</a> · #2944 Minimum Number of Coins for Fruits · #1235 Maximum Profit in Job Scheduling</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[d] = min(dp[d − 1] + c₀, dp[d − 7] + c₁, dp[d − 30] + c₂); non-travel copies.</p></div></div>
