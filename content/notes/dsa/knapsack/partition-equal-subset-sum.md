---
{
 "title": "Partition Equal Subset Sum",
 "lc": 416,
 "difficulty": "Medium",
 "tags": [
  "0/1 knapsack",
  "Subset sum"
 ],
 "chapter": "Knapsack",
 "chapterNum": "27",
 "chapterSlug": "knapsack",
 "hue": "coral",
 "subtopic": "0/1 knapsack",
 "weight": 1,
 "technique": "Can some subset reach total / 2?",
 "description": "Return true if nums can be split into two subsets with equal sums.",
 "problem": [
  "Return true if nums can be split into two subsets with equal sums.",
  "Two equal halves means each half is total / 2. So the question is just: can some subset of nums sum to total / 2? That's subset sum, the simplest 0/1 knapsack: each number is used at most once, and dp[j] records whether sum j is reachable."
 ],
 "constraints": [
  "1 ≤ n ≤ 200; 1 ≤ nums[i] ≤ 100."
 ],
 "example": "[1, 5, 11, 5] → true\n[1, 2, 3, 5] → false",
 "exampleNote": "First: {1, 5, 5} and {11}.",
 "approachCount": 3,
 "best": {
  "time": "O(n · target)",
  "space": "O(target)"
 },
 "prev": null,
 "next": {
  "title": "Target Sum",
  "url": "/notes/dsa/knapsack/target-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised take or skip" time="O(n · target)" space="O(n · target)" >}}
<p><b>Idea.</b> f(i, t) = can items i… make exactly t? Either take nums[i] (t shrinks) or skip it.</p>

<ol><li>Odd total → false.</li><li>f(i, 0) = true; out of items or t &lt; 0 → false.</li><li>Memoise on (i, t).</li></ol>

```swift
func canPartition(_ nums: [Int]) -> Bool {
    let total = nums.reduce(0, +)
    if total % 2 == 1 { return false }
    var memo: [Int: Bool] = [:]
    func f(_ i: Int, _ t: Int) -> Bool {  // items i…, need t
        if t == 0 { return true }
        if i == nums.count || t < 0 { return false }
        let key = i * 20_001 + t
        if let v = memo[key] { return v }
        let v = f(i + 1, t - nums[i]) || f(i + 1, t)
        memo[key] = v
        return v
    }
    return f(0, total / 2)
}
```

<p class="dsa-note">The key i · (t + 1) + t packs both into one Int.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="2-D table: items × sums" time="O(n · target)" space="O(n · target)" >}}
<p><b>Idea.</b> dp[i][j] = can the first i items make sum j? Row i copies row i − 1 (skip) and ORs in dp[i − 1][j − x] (take).</p>

<ol><li>dp[0][0] = true.</li><li>dp[i][j] = dp[i − 1][j] || dp[i − 1][j − x].</li><li>Return dp[n][target].</li></ol>

```swift
func canPartition(_ nums: [Int]) -> Bool {
    let total = nums.reduce(0, +)
    if total % 2 == 1 { return false }
    let t = total / 2, n = nums.count
    let row = [Bool](repeating: false, count: t + 1)
    var dp = [[Bool]](repeating: row, count: n + 1)
    dp[0][0] = true
    for i in 1...n {
        let x = nums[i - 1]
        for j in 0...t {
            dp[i][j] = dp[i - 1][j] || (j >= x && dp[i - 1][j - x])
        }
    }
    return dp[n][t]
}
```

<p class="dsa-note">The classic picture of 0/1 knapsack.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="1-D array, sums backwards" time="O(n · target)" space="O(target)" >}}
<p><b>Idea.</b> keep one row. Walking j from high to low means dp[j − x] still holds the previous row's value, so each number is used once.</p>

<ol><li>dp[0] = true.</li><li>For each x: for j from target down to x, dp[j] = dp[j] || dp[j − x].</li><li>Return dp[target].</li></ol>

```swift
func canPartition(_ nums: [Int]) -> Bool {
    let total = nums.reduce(0, +)
    if total % 2 == 1 { return false }
    let t = total / 2
    var dp = [Bool](repeating: false, count: t + 1)
    dp[0] = true  // the empty subset
    for x in nums where x <= t {
        for j in stride(from: t, through: x, by: -1) where dp[j - x] {
            dp[j] = true  // backwards: x used once
        }
    }
    return dp[t]
}
```

<p class="dsa-note">Backwards = 0/1 (each item once). Forwards would be unbounded.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 5, 11, 5], target 11 · approach 3 (reachable sums)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Reachable sums after x</th></tr></thead><tbody><tr><td>start</td><td>0</td></tr><tr><td>1</td><td>0 1</td></tr><tr><td>5</td><td>0 1 5 6</td></tr><tr class="hit"><td>11</td><td>0 1 5 6 11 ✓</td></tr><tr><td>5</td><td>0 1 5 6 10 11</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(n·t)</td><td>O(n·t)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>2-D table</td><td>O(n·t)</td><td>O(n·t)</td><td>Easy to trace</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>1-D backwards</td><td>O(n·t)</td><td>O(t)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Split into two equal parts / reach an exact sum using <b>each item once</b> → boolean 0/1 knapsack, iterate sums backwards.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Odd total → false · one element → false · an element bigger than half → false.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/target-sum/">#494 Target Sum</a> · <a href="/notes/dsa/knapsack/last-stone-weight-ii/">#1049 Last Stone Weight II</a> · <a href="/notes/dsa/advanced-dp/partition-to-k-equal-sum-subsets/">#698 Partition to K Equal Sum Subsets</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>target = total / 2; dp[0] = true; for x, j from t down to x: dp[j] |= dp[j − x].</p></div></div>
