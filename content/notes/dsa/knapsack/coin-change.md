---
{
 "title": "Coin Change",
 "lc": 322,
 "difficulty": "Medium",
 "tags": [
  "Unbounded knapsack",
  "Minimum count",
  "BFS"
 ],
 "chapter": "Knapsack",
 "chapterNum": "27",
 "chapterSlug": "knapsack",
 "hue": "coral",
 "subtopic": "Unbounded knapsack",
 "weight": 6,
 "technique": "dp[a] = 1 + min over coins of dp[a − c]",
 "description": "Given coin values (unlimited supply) and an amount, return the fewest coins that make the amount, or −1 if impossible.",
 "problem": [
  "Given coin values (unlimited supply) and an amount, return the fewest coins that make the amount, or −1 if impossible.",
  "Each coin can be reused, so this is an unbounded knapsack. The best way to make a ends with some coin c, leaving a − c made as cheaply as possible: dp[a] = 1 + min(dp[a − c]). Equivalently, BFS from 0 where each step adds a coin; the first time you hit the amount is the fewest coins."
 ],
 "constraints": [
  "1 ≤ coins.length ≤ 12; 1 ≤ coins[i] ≤ 2³¹ − 1; 0 ≤ amount ≤ 10⁴."
 ],
 "example": "[1, 2, 5], amount 11 → 3\n[2], amount 3 → -1\n[1], amount 0 → 0",
 "exampleNote": "First: 5 + 5 + 1.",
 "approachCount": 3,
 "best": {
  "time": "O(amount · coins)",
  "space": "O(amount)"
 },
 "prev": {
  "title": "Profitable Schemes",
  "url": "/notes/dsa/knapsack/profitable-schemes/"
 },
 "next": {
  "title": "Coin Change II",
  "url": "/notes/dsa/knapsack/coin-change-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion on the amount" time="O(amount · coins)" space="O(amount)" >}}
<p><b>Idea.</b> f(a) = fewest coins for a = 1 + min f(a − c) over coins that fit.</p>

<ol><li>f(0) = 0.</li><li>Try each coin ≤ a.</li><li>Cache results; Int.max means impossible.</li></ol>

```swift
func coinChange(_ coins: [Int], _ amount: Int) -> Int {
    var memo = [Int: Int]()
    func f(_ a: Int) -> Int {  // Int.max = impossible
        if a == 0 { return 0 }
        if let v = memo[a] { return v }
        var best = Int.max
        for c in coins where c <= a {
            let r = f(a - c)
            if r != .max { best = min(best, r + 1) }
        }
        memo[a] = best
        return best
    }
    let r = f(amount)
    return r == .max ? -1 : r
}
```

<p class="dsa-note">Recursion depth can reach the amount.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="BFS over amounts" time="O(amount · coins)" space="O(amount)" >}}
<p><b>Idea.</b> amounts are nodes, adding a coin is an edge of cost 1. BFS levels are coin counts, so the first time amount appears is the answer.</p>

<ol><li>Queue starts at 0; mark seen.</li><li>Each level: add every coin to every amount in the level.</li><li>Hit amount → return the level.</li></ol>

```swift
func coinChange(_ coins: [Int], _ amount: Int) -> Int {
    if amount == 0 { return 0 }
    var seen = [Bool](repeating: false, count: amount + 1)
    var q = [0], head = 0, steps = 0
    seen[0] = true
    while head < q.count {
        steps += 1
        for _ in head..<q.count {
            let a = q[head]
            head += 1
            for c in coins where c <= amount - a {
                if a + c == amount { return steps }
                if !seen[a + c] { seen[a + c] = true; q.append(a + c) }
            }
        }
    }
    return -1
}
```

<p class="dsa-note">Stops early when the answer is small.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bottom-up table" time="O(amount · coins)" space="O(amount)" >}}
<p><b>Idea.</b> fill dp[1 … amount] in order; every dp[a − c] is ready before dp[a].</p>

<ol><li>dp[0] = 0, others amount + 1 (acts as infinity).</li><li>dp[a] = min(dp[a], dp[a − c] + 1).</li><li>dp[amount] &gt; amount → −1.</li></ol>

```swift
func coinChange(_ coins: [Int], _ amount: Int) -> Int {
    var dp = [Int](repeating: amount + 1, count: amount + 1)
    dp[0] = 0  // amount + 1 acts as infinity
    for a in stride(from: 1, through: amount, by: 1) {
        for c in coins where c <= a {
            dp[a] = min(dp[a], dp[a - c] + 1)
        }
    }
    return dp[amount] > amount ? -1 : dp[amount]
}
```

<p class="dsa-note">amount + 1 is a safe infinity: no answer uses more than amount coins.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 2, 5], amount 11 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>a</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th></tr></thead><tbody><tr class="hit"><td>dp</td><td class=mono>0</td><td class=mono>1</td><td class=mono>1</td><td class=mono>2</td><td class=mono>2</td><td class=mono>1</td><td class=mono>2</td><td class=mono>2</td><td class=mono>3</td><td class=mono>3</td><td class=mono>2</td><td class=mono>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">dp[11] = 1 + min(dp[10], dp[9], dp[6]) = 1 + 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(A·C)</td><td>O(A)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>BFS</td><td>O(A·C)</td><td>O(A)</td><td>Early stop</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Table</td><td>O(A·C)</td><td>O(A)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fewest items, <b>reuse allowed</b>, to reach an exact total → unbounded knapsack min, or BFS on totals.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>amount 0 → 0 · impossible → −1 · greedy fails ([1, 3, 4], 6 → 2, not 3).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/coin-change-ii/">#518 Coin Change II</a> · <a href="/notes/dsa/knapsack/perfect-squares/">#279 Perfect Squares</a> · <a href="/notes/dsa/knapsack/minimum-cost-for-tickets/">#983 Minimum Cost For Tickets</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[0] = 0, rest amount + 1; dp[a] = min(dp[a], dp[a − c] + 1).</p></div></div>
