---
{
 "title": "Greatest Sum Divisible by Three",
 "lc": 1262,
 "difficulty": "Medium",
 "tags": [
  "DP on remainders",
  "Greedy"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "More 1-D DP",
 "weight": 9,
 "technique": "Track the best sum for each remainder 0, 1, 2",
 "description": "Return the maximum possible sum of a subset of nums that is divisible by 3.",
 "problem": [
  "Return the maximum possible sum of a subset of nums that is divisible by 3.",
  "Only the remainder mod 3 matters for divisibility. Keep the best sum achievable with remainder 0, 1 and 2; each number either joins a sum (shifting its remainder) or not. Alternatively, take everything and remove the smallest amount that fixes the remainder."
 ],
 "constraints": [
  "1 ≤ n ≤ 4 · 10⁴; 1 ≤ nums[i] ≤ 10⁴."
 ],
 "example": "[3, 6, 5, 1, 8] → 18\n[4] → 0\n[1, 2, 3, 4, 4] → 12",
 "exampleNote": "First: total 23 has remainder 2; drop the 5.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Integer Break",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/integer-break/"
 },
 "next": {
  "title": "Frog Jump",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/frog-jump/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every subset" time="O(2ⁿ)" space="O(n) stack" >}}
<p><b>Idea.</b> include or exclude each number; keep the best total divisible by 3.</p>

<ol><li>go(i, sum): at the end, check sum % 3.</li><li>Branch: with and without nums[i].</li></ol>

```swift
func maxSumDivThree(_ nums: [Int]) -> Int {
    var best = 0
    func go(_ i: Int, _ sum: Int) {
        if i == nums.count {
            if sum % 3 == 0 { best = max(best, sum) }
            return
        }
        go(i + 1, sum + nums[i]); go(i + 1, sum)
    }
    go(0, 0)
    return best
}
```

<p class="dsa-note">Only for checking small cases.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="DP over the three remainders" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> dp[r] = best sum so far with remainder r (Int.min if impossible). Adding x moves each state r to (r + x) % 3.</p>

<ol><li>dp = [0, −∞, −∞].</li><li>next = dp; next[(r + x) % 3] = max(…, dp[r] + x).</li><li>Return dp[0].</li></ol>

```swift
func maxSumDivThree(_ nums: [Int]) -> Int {
    var dp = [0, Int.min, Int.min]  // best sum per remainder
    for x in nums {
        var next = dp
        for r in 0..<3 where dp[r] != .min {
            next[(r + x) % 3] = max(next[(r + x) % 3], dp[r] + x)
        }
        dp = next
    }
    return dp[0]
}
```

<p class="dsa-note">Copying dp first stops x from being used twice.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Take all, remove the cheapest fix" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> remainder 1 is fixed by removing one number ≡ 1 or two numbers ≡ 2 (and vice versa for remainder 2). Remove the cheaper option.</p>

<ol><li>total % 3 == 0 → total.</li><li>Remainder 1: min(smallest ≡1, two smallest ≡2).</li><li>Remainder 2: min(smallest ≡2, two smallest ≡1).</li></ol>

```swift
func maxSumDivThree(_ nums: [Int]) -> Int {
    let total = nums.reduce(0, +)
    if total % 3 == 0 { return total }
    let one = nums.filter { $0 % 3 == 1 }.sorted()
    let two = nums.filter { $0 % 3 == 2 }.sorted()
    let (single, pair) = total % 3 == 1 ? (one, two) : (two, one)
    var drop = Int.max  // smallest amount to remove
    if single.count >= 1 { drop = single[0] }
    if pair.count >= 2 { drop = min(drop, pair[0] + pair[1]) }
    return drop == .max ? 0 : total - drop
}
```

<p class="dsa-note">Tracking the two smallest of each class would make it O(n).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[3, 6, 5, 1, 8] · approach 2 (−∞ shown as ·)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>dp[0]</th><th>dp[1]</th><th>dp[2]</th></tr></thead><tbody><tr><td>start</td><td>0</td><td>·</td><td>·</td></tr><tr><td>3, 6</td><td>9</td><td>·</td><td>·</td></tr><tr><td>5</td><td>9</td><td>·</td><td>14</td></tr><tr><td>1</td><td>15</td><td>10</td><td>14</td></tr><tr class="hit"><td>8</td><td>18</td><td>22</td><td>23 → 18 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All subsets</td><td>O(2ⁿ)</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Remainder DP</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Remove cheapest</td><td>O(n log n)</td><td>O(n)</td><td>Greedy view</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Best subset sum with a <b>modulo</b> condition → DP with one state per remainder.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No valid subset → 0 · all multiples of 3 · one number.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/partition-equal-subset-sum/">#416 Partition Equal Subset Sum</a> · <a href="/notes/dsa/prefix-sum/subarray-sums-divisible-by-k/">#974 Subarray Sums Divisible by K</a> · #1590 Make Sum Divisible by P</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[3]; next[(r + x) % 3] = max(…, dp[r] + x); answer dp[0].</p></div></div>
