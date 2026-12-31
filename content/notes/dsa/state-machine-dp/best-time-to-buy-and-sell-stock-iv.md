---
{
 "title": "Best Time to Buy and Sell Stock IV",
 "lc": 188,
 "difficulty": "Hard",
 "tags": [
  "State machine DP",
  "Stocks"
 ],
 "chapter": "State Machine DP",
 "chapterNum": "28",
 "chapterSlug": "state-machine-dp",
 "hue": "coral",
 "subtopic": "Buy and sell with states",
 "weight": 4,
 "technique": "buy[t] and sell[t] for t = 1…k",
 "description": "Make at most k transactions. Return the maximum profit.",
 "problem": [
  "Make at most k transactions. Return the maximum profit.",
  "Generalise the four states of the two-transaction version: <code>buy[t]</code> is the best after the t-th buy and <code>sell[t]</code> after the t-th sell. The t-th buy can only follow the (t − 1)-th sell."
 ],
 "constraints": [
  "1 ≤ k ≤ 100; 1 ≤ n ≤ 1000; 0 ≤ prices[i] ≤ 1000."
 ],
 "example": "k = 2, prices = [2, 4, 1] → 2\nk = 2, prices = [3, 2, 6, 5, 0, 3] → 7",
 "exampleNote": "Second: buy 2 sell 6, buy 0 sell 3.",
 "approachCount": 2,
 "best": {
  "time": "O(k · n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Best Time to Buy and Sell Stock III",
  "url": "/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-iii/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Table over transactions and days" time="O(k · n²)" space="O(k · n)" >}}
<p><b>Idea.</b> dp[t][i] = best profit with at most t transactions by day i. Either nothing is sold on day i, or the t-th sale is on day i after buying on some day j.</p>

<ol><li>dp[t][i] = dp[t][i − 1].</li><li>For j &lt; i: dp[t][i] = max(…, dp[t − 1][j] + prices[i] − prices[j]).</li><li>Return dp[k][n − 1].</li></ol>

```swift
func maxProfit(_ k: Int, _ prices: [Int]) -> Int {
    let n = prices.count
    if n < 2 { return 0 }
    let row = [Int](repeating: 0, count: n)
    var dp = [[Int]](repeating: row, count: k + 1)
    for t in stride(from: 1, through: k, by: 1) {
        for i in 1..<n {
            dp[t][i] = dp[t][i - 1]         // no sale today
            for j in 0..<i {                // buy on j, sell on i
                dp[t][i] = max(dp[t][i],
                               dp[t - 1][j] + prices[i] - prices[j])
            }
        }
    }
    return dp[k][n - 1]
}
```

<p class="dsa-note">The inner loop over j can be replaced by a running maximum of dp[t − 1][j] − prices[j].</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="buy[t] / sell[t] states" time="O(k · n)" space="O(k)" >}}
<p><b>Idea.</b> for each price, update every transaction level: buy[t] can come from sell[t − 1], sell[t] from buy[t].</p>

<ol><li>buy = −∞, sell = 0 for t = 0…k.</li><li>Per price, t = 1…k: buy[t] = max(buy[t], sell[t − 1] − p); sell[t] = max(sell[t], buy[t] + p).</li><li>Return sell[k].</li></ol>

```swift
func maxProfit(_ k: Int, _ prices: [Int]) -> Int {
    var buy = [Int](repeating: Int.min / 2, count: k + 1)
    var sell = [Int](repeating: 0, count: k + 1)
    for p in prices {
        for t in stride(from: 1, through: k, by: 1) {
            buy[t] = max(buy[t], sell[t - 1] - p)
            sell[t] = max(sell[t], buy[t] + p)
        }
    }
    return sell[k]
}
```

<p class="dsa-note">If k ≥ n / 2, the limit never binds; summing every rise gives the same answer faster.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">k = 2, [3, 2, 6, 5, 0, 3] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>p</th><th>buy1</th><th>sell1</th><th>buy2</th><th>sell2</th></tr></thead><tbody><tr><td>3</td><td>−3</td><td>0</td><td>−3</td><td>0</td></tr><tr><td>2</td><td>−2</td><td>0</td><td>−2</td><td>0</td></tr><tr><td>6</td><td>−2</td><td>4</td><td>−2</td><td>4</td></tr><tr><td>5</td><td>−2</td><td>4</td><td>−1</td><td>4</td></tr><tr><td>0</td><td>0</td><td>4</td><td>4</td><td>4</td></tr><tr class="hit"><td>3</td><td>0</td><td>4</td><td>4</td><td>7 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Table, inner j loop</td><td>O(k·n²)</td><td>O(k·n)</td><td>To derive the states</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>States per level</td><td>O(k·n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>At most k</b> transactions → states buy[t], sell[t]; the t-th buy comes from the (t − 1)-th sell.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k ≥ n / 2 → unlimited trades · n &lt; 2 → 0 · k = 1 is the classic single trade.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-iii/">#123 Best Time to Buy and Sell Stock III</a> · <a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock-ii/">#122 Best Time to Buy and Sell Stock II</a> · <a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-with-cooldown/">#309 Best Time to Buy and Sell Stock with Cooldown</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each p, t = 1…k: buy[t] = max(buy[t], sell[t − 1] − p); sell[t] = max(sell[t], buy[t] + p).</p></div></div>
