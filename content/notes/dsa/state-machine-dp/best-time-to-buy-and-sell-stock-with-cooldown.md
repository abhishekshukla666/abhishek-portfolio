---
{
 "title": "Best Time to Buy and Sell Stock with Cooldown",
 "lc": 309,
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
 "weight": 1,
 "technique": "Three states: holding, just sold, resting",
 "description": "Trade as many times as you like, holding at most one share. After selling you must wait one day before buying again. Return the maximum profit.",
 "problem": [
  "Trade as many times as you like, holding at most one share. After selling you must wait one day before buying again. Return the maximum profit.",
  "Each day you are in one of three states: <b>holding</b> a share, <b>just sold</b> (so tomorrow is a cooldown), or <b>resting</b> without a share and free to buy. Each state's best profit today depends only on yesterday's three values."
 ],
 "constraints": [
  "1 ≤ n ≤ 5000; 0 ≤ prices[i] ≤ 1000."
 ],
 "example": "[1, 2, 3, 0, 2] → 3\n[1] → 0",
 "exampleNote": "buy, sell, cooldown, buy, sell: (2 − 1) + (2 − 0).",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Best Time to Buy and Sell Stock with Transaction Fee",
  "url": "/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-with-transaction-fee/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised choice per day" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> f(i, holding) = best profit from day i on. Holding: keep, or sell and skip a day. Not holding: wait, or buy.</p>

<ol><li>f(i ≥ n) = 0.</li><li>Holding: max(f(i + 1, 1), price + f(i + 2, 0)).</li><li>Free: max(f(i + 1, 0), −price + f(i + 1, 1)).</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    let n = prices.count
    var memo = [[Int?]](repeating: [nil, nil], count: n)
    func f(_ i: Int, _ holding: Int) -> Int {
        if i >= n { return 0 }
        if let v = memo[i][holding] { return v }
        let v = holding == 1
            ? max(f(i + 1, 1), prices[i] + f(i + 2, 0))  // sell, rest
            : max(f(i + 1, 0), -prices[i] + f(i + 1, 1)) // buy
        memo[i][holding] = v
        return v
    }
    return f(0, 0)
}
```

<p class="dsa-note">The jump to i + 2 is the cooldown.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Three rolling states" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> hold, sold and rest are the best profits ending today in each state. Selling moves hold → sold; sold becomes rest the next day; buying needs rest.</p>

<ol><li>sold = hold + p.</li><li>hold = max(hold, rest − p).</li><li>rest = max(rest, previous sold).</li><li>Answer: max(sold, rest).</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    var hold = Int.min / 2, sold = 0, rest = 0
    for p in prices {
        let prevSold = sold
        sold = hold + p                 // sell today
        hold = max(hold, rest - p)      // keep, or buy from rest
        rest = max(rest, prevSold)      // cooldown ends
    }
    return max(sold, rest)
}
```

<p class="dsa-note">Every new value uses yesterday's values, so keep the old sold before overwriting it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 2, 3, 0, 2] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>p</th><th>hold</th><th>sold</th><th>rest</th></tr></thead><tbody><tr><td>1</td><td>−1</td><td>−∞</td><td>0</td></tr><tr><td>2</td><td>−1</td><td>1</td><td>0</td></tr><tr><td>3</td><td>−1</td><td>2</td><td>1</td></tr><tr><td>0</td><td>1</td><td>−1</td><td>2</td></tr><tr><td>2</td><td>1</td><td>3</td><td>2</td></tr><tr class="hit"><td>answer</td><td>—</td><td>max(3, 2)</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo per day</td><td>O(n)</td><td>O(n)</td><td>From the choices</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Rolling states</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Buy/sell with a <b>rule after selling</b> (cooldown) → add a state for it; each state draws on yesterday's states.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One day → 0 · falling prices → 0 · Int.min / 2 avoids overflow when adding a price.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock-ii/">#122 Best Time to Buy and Sell Stock II</a> · <a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-with-transaction-fee/">#714 Best Time to Buy and Sell Stock with Transaction Fee</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/house-robber/">#198 House Robber</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sold = hold + p; hold = max(hold, rest − p); rest = max(rest, old sold); answer max(sold, rest).</p></div></div>
