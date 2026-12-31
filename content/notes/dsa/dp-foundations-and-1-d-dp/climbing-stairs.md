---
{
 "title": "Climbing Stairs",
 "lc": 70,
 "difficulty": "Easy",
 "tags": [
  "1-D DP",
  "Counting"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "Linear recurrences",
 "weight": 2,
 "technique": "Ways to reach i = ways to i − 1 + ways to i − 2",
 "description": "You climb 1 or 2 steps at a time. Return how many distinct ways there are to reach the top of an n-step staircase.",
 "problem": [
  "You climb 1 or 2 steps at a time. Return how many distinct ways there are to reach the top of an n-step staircase.",
  "Every way to reach step i ends with a 1-step from i − 1 or a 2-step from i − 2, and those two groups don't overlap. So ways(i) = ways(i − 1) + ways(i − 2): Fibonacci shifted by one."
 ],
 "constraints": [
  "1 ≤ n ≤ 45."
 ],
 "example": "n = 2 → 2\nn = 3 → 3\nn = 5 → 8",
 "exampleNote": "n = 3: 1+1+1, 1+2, 2+1.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Fibonacci Number",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/fibonacci-number/"
 },
 "next": {
  "title": "Min Cost Climbing Stairs",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/min-cost-climbing-stairs/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Plain recursion" time="O(2ⁿ)" space="O(n) stack" >}}
<p><b>Idea.</b> split on the last step taken.</p>

<ol><li>n ≤ 2 → n.</li><li>Else ways(n − 1) + ways(n − 2).</li></ol>

```swift
func climbStairs(_ n: Int) -> Int {
    n <= 2 ? n : climbStairs(n - 1) + climbStairs(n - 2)
}
```

<p class="dsa-note">Times out around n = 40.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Table of ways" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> dp[i] = number of ways to stand on step i; dp[0] = dp[1] = 1.</p>

<ol><li>dp[0] = dp[1] = 1.</li><li>dp[i] = dp[i − 1] + dp[i − 2].</li><li>Return dp[n].</li></ol>

```swift
func climbStairs(_ n: Int) -> Int {
    var dp = [Int](repeating: 1, count: n + 1)  // dp[0] = dp[1] = 1
    for i in stride(from: 2, through: n, by: 1) {
        dp[i] = dp[i - 1] + dp[i - 2]
    }
    return dp[n]
}
```

<p class="dsa-note">Bottom-up order guarantees both inputs are ready.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two variables" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> only the previous two counts are needed.</p>

<ol><li>a = ways(0), b = ways(1) = 1.</li><li>n − 1 times: (a, b) = (b, a + b).</li></ol>

```swift
func climbStairs(_ n: Int) -> Int {
    var a = 1, b = 1  // ways to reach i − 2, i − 1
    for _ in 1..<n { (a, b) = (b, a + b) }
    return b
}
```

<p class="dsa-note">Same loop as Fibonacci.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 5 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>dp[i − 2]</th><th>dp[i − 1]</th><th>dp[i]</th></tr></thead><tbody><tr><td>2</td><td>1</td><td>1</td><td>2</td></tr><tr><td>3</td><td>1</td><td>2</td><td>3</td></tr><tr><td>4</td><td>2</td><td>3</td><td>5</td></tr><tr class="hit"><td>5</td><td>3</td><td>5</td><td>8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(2ⁿ)</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(n)</td><td>O(n)</td><td>Easy to extend</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two variables</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Number of ways" built from a few <b>smaller step sizes</b> → sum the ways of the earlier states.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 1 · n = 2 → 2 · step sizes other than 1 and 2.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/fibonacci-number/">#509 Fibonacci Number</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/min-cost-climbing-stairs/">#746 Min Cost Climbing Stairs</a> · #1137 N-th Tribonacci Number</p></div><div class="tk hue-green"><span class="num">In one line</span><p>ways(i) = ways(i − 1) + ways(i − 2); two variables.</p></div></div>
