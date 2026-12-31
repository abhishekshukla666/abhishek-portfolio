---
{
 "title": "Target Sum",
 "lc": 494,
 "difficulty": "Medium",
 "tags": [
  "0/1 knapsack",
  "Counting"
 ],
 "chapter": "Knapsack",
 "chapterNum": "27",
 "chapterSlug": "knapsack",
 "hue": "coral",
 "subtopic": "0/1 knapsack",
 "weight": 2,
 "technique": "P − N = target and P + N = total → P = (total + target) / 2",
 "description": "Put + or − in front of every number in nums. Return how many sign choices make the expression equal target.",
 "problem": [
  "Put + or − in front of every number in nums. Return how many sign choices make the expression equal target.",
  "Call the plus-group P and the minus-group N. Then P − N = target and P + N = total, so P = (total + target) / 2. The problem becomes: how many subsets sum to that P? A counting 0/1 knapsack."
 ],
 "constraints": [
  "1 ≤ n ≤ 20; 0 ≤ nums[i] ≤ 1000; sum ≤ 1000; −1000 ≤ target ≤ 1000."
 ],
 "example": "[1, 1, 1, 1, 1], target 3 → 5\n[1], target 1 → 1",
 "exampleNote": "First: one of the five 1s gets the minus sign.",
 "approachCount": 3,
 "best": {
  "time": "O(n · P)",
  "space": "O(P)"
 },
 "prev": {
  "title": "Partition Equal Subset Sum",
  "url": "/notes/dsa/knapsack/partition-equal-subset-sum/"
 },
 "next": {
  "title": "Last Stone Weight II",
  "url": "/notes/dsa/knapsack/last-stone-weight-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every sign" time="O(2ⁿ)" space="O(n) stack" >}}
<p><b>Idea.</b> at each index add or subtract the number; count the paths ending at target.</p>

<ol><li>go(i, sum): at the end, 1 if sum == target.</li><li>Return go(i + 1, sum + x) + go(i + 1, sum − x).</li></ol>

```swift
func findTargetSumWays(_ nums: [Int], _ target: Int) -> Int {
    func go(_ i: Int, _ sum: Int) -> Int {
        if i == nums.count { return sum == target ? 1 : 0 }
        return go(i + 1, sum + nums[i]) + go(i + 1, sum - nums[i])
    }
    return go(0, 0)
}
```

<p class="dsa-note">n ≤ 20 makes this about a million calls.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Memo on (index, running sum)" time="O(n · total)" space="O(n · total)" >}}
<p><b>Idea.</b> the running sum ranges over −total … total, so (i, sum) states are few; cache them.</p>

<ol><li>Key = (i, sum) packed into one Int.</li><li>Same recursion, cached.</li></ol>

```swift
func findTargetSumWays(_ nums: [Int], _ target: Int) -> Int {
    var memo: [Int: Int] = [:]
    func go(_ i: Int, _ sum: Int) -> Int {
        if i == nums.count { return sum == target ? 1 : 0 }
        let key = i * 4001 + sum + 2000  // sum in -2000...2000
        if let v = memo[key] { return v }
        let v = go(i + 1, sum + nums[i]) + go(i + 1, sum - nums[i])
        memo[key] = v
        return v
    }
    return go(0, 0)
}
```

<p class="dsa-note">Handles zeros naturally (both signs count).</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Count subsets summing to P" time="O(n · P)" space="O(P)" >}}
<p><b>Idea.</b> P = (total + target) / 2 must be a whole number and |target| ≤ total. Then count subsets with sum P using a backwards 1-D table.</p>

<ol><li>Check |target| ≤ total and parity.</li><li>dp[0] = 1.</li><li>For x, j from P down to x: dp[j] += dp[j − x].</li></ol>

```swift
func findTargetSumWays(_ nums: [Int], _ target: Int) -> Int {
    let total = nums.reduce(0, +)
    if abs(target) > total || (total + target) % 2 != 0 {
        return 0
    }
    let p = (total + target) / 2  // sum of the + group
    var dp = [Int](repeating: 0, count: p + 1)
    dp[0] = 1
    for x in nums {
        for j in stride(from: p, through: x, by: -1) {
            dp[j] += dp[j - x]
        }
    }
    return dp[p]
}
```

<p class="dsa-note">A 0 doubles every count, matching its two signs.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 1, 1, 1, 1], target 3 → P = 4 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>After</th><th>dp[0]</th><th>dp[1]</th><th>dp[2]</th><th>dp[3]</th><th>dp[4]</th></tr></thead><tbody><tr><td>start</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td></tr><tr><td>1st 1</td><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td></tr><tr><td>2nd 1</td><td>1</td><td>2</td><td>1</td><td>0</td><td>0</td></tr><tr><td>3rd 1</td><td>1</td><td>3</td><td>3</td><td>1</td><td>0</td></tr><tr><td>4th 1</td><td>1</td><td>4</td><td>6</td><td>4</td><td>1</td></tr><tr class="hit"><td>5th 1</td><td>1</td><td>5</td><td>10</td><td>10</td><td>5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All signs</td><td>O(2ⁿ)</td><td>O(n)</td><td>n ≤ 20 only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Memo</td><td>O(n·total)</td><td>O(n·total)</td><td>Direct model</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Subset count</td><td>O(n·P)</td><td>O(P)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Assign <b>+ / −</b> to reach a target → turn it into "count subsets with sum (total + target) / 2".</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Parity mismatch → 0 · |target| &gt; total → 0 · zeros in nums double the count.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/partition-equal-subset-sum/">#416 Partition Equal Subset Sum</a> · <a href="/notes/dsa/knapsack/last-stone-weight-ii/">#1049 Last Stone Weight II</a> · #282 Expression Add Operators</p></div><div class="tk hue-green"><span class="num">In one line</span><p>P = (total + target) / 2; count subsets: dp[0] = 1, dp[j] += dp[j − x] backwards.</p></div></div>
