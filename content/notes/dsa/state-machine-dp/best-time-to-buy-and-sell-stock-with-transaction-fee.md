---
{
 "title": "Best Time to Buy and Sell Stock with Transaction Fee",
 "lc": 714,
 "difficulty": "Medium",
 "tags": [
  "State machine DP",
  "Stocks"
 ],
 "chapter": "State Machine DP",
 "chapterNum": "28",
 "chapterSlug": "state-machine-dp",
 "hue": "coral",
 "subtopic": "Buy and sell with states",
 "weight": 2,
 "technique": "Two states, pay the fee on selling",
 "description": "Trade as often as you like with at most one share held; every completed transaction costs fee. Return the maximum profit.",
 "problem": [
  "Trade as often as you like with at most one share held; every completed transaction costs <code>fee</code>. Return the maximum profit.",
  "Two states per day: <b>cash</b> (no share) and <b>hold</b> (one share). Selling moves hold to cash and pays the fee; buying moves cash to hold. Small price wiggles are no longer worth trading because of the fee."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 · 10⁴; 1 ≤ prices[i] &lt; 5 · 10⁴; 0 ≤ fee &lt; 5 · 10⁴."
 ],
 "example": "prices = [1, 3, 2, 8, 4, 9], fee = 2 → 8\nprices = [1, 3, 7, 5, 10, 3], fee = 3 → 6",
 "exampleNote": "First: buy 1 sell 8, buy 4 sell 9: (7 − 2) + (5 − 2).",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Best Time to Buy and Sell Stock with Cooldown",
  "url": "/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-with-cooldown/"
 },
 "next": {
  "title": "Best Time to Buy and Sell Stock III",
  "url": "/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-iii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised choice per day" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> f(i, holding): holding can keep or sell (minus the fee); free can wait or buy.</p>

<ol><li>f(n) = 0.</li><li>Holding: max(f(i + 1, 1), price − fee + f(i + 1, 0)).</li><li>Free: max(f(i + 1, 0), −price + f(i + 1, 1)).</li></ol>

```swift
func maxProfit(_ prices: [Int], _ fee: Int) -> Int {
    let n = prices.count
    var memo = [[Int?]](repeating: [nil, nil], count: n)
    func f(_ i: Int, _ holding: Int) -> Int {
        if i == n { return 0 }
        if let v = memo[i][holding] { return v }
        let v = holding == 1
            ? max(f(i + 1, 1), prices[i] - fee + f(i + 1, 0))
            : max(f(i + 1, 0), -prices[i] + f(i + 1, 1))
        memo[i][holding] = v
        return v
    }
    return f(0, 0)
}
```

<p class="dsa-note">5 · 10⁴ levels of recursion; the loop version avoids that.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two rolling states" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> cash = best with no share, hold = best with one. Each day: sell into cash, buy into hold.</p>

<ol><li>cash = 0, hold = −prices[0].</li><li>cash = max(cash, hold + p − fee).</li><li>hold = max(hold, cash − p).</li></ol>

```swift
func maxProfit(_ prices: [Int], _ fee: Int) -> Int {
    var cash = 0, hold = -prices[0]
    for p in prices.dropFirst() {
        cash = max(cash, hold + p - fee)    // sell
        hold = max(hold, cash - p)          // buy
    }
    return cash
}
```

<p class="dsa-note">Using today's cash for hold is safe: selling and rebuying the same day only loses the fee.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 3, 2, 8, 4, 9], fee 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>p</th><th>cash</th><th>hold</th></tr></thead><tbody><tr><td>1</td><td>0</td><td>−1</td></tr><tr><td>3</td><td>0</td><td>−1</td></tr><tr><td>2</td><td>0</td><td>−1</td></tr><tr><td>8</td><td>5</td><td>−1</td></tr><tr><td>4</td><td>5</td><td>1</td></tr><tr><td>9</td><td>8</td><td>1</td></tr><tr class="hit"><td>answer</td><td>8 ✓</td><td>—</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo per day</td><td>O(n)</td><td>O(n)</td><td>From the choices</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two states</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Unlimited trades with a <b>cost per trade</b> → two states, subtract the cost on one transition.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>fee larger than every rise → 0 · one day → 0 · charge the fee once per buy-sell pair.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock-ii/">#122 Best Time to Buy and Sell Stock II</a> · <a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-with-cooldown/">#309 Best Time to Buy and Sell Stock with Cooldown</a> · <a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-iii/">#123 Best Time to Buy and Sell Stock III</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>cash = max(cash, hold + p − fee); hold = max(hold, cash − p).</p></div></div>
