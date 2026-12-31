---
{
 "title": "Best Time to Buy and Sell Stock III",
 "lc": 123,
 "difficulty": "Hard",
 "tags": [
  "State machine DP",
  "Prefix / suffix"
 ],
 "chapter": "State Machine DP",
 "chapterNum": "28",
 "chapterSlug": "state-machine-dp",
 "hue": "coral",
 "subtopic": "Buy and sell with states",
 "weight": 3,
 "technique": "Four states: buy1, sell1, buy2, sell2",
 "description": "Make at most two transactions (buy then sell, not overlapping). Return the maximum profit.",
 "problem": [
  "Make at most two transactions (buy then sell, not overlapping). Return the maximum profit.",
  "Two transactions split the days into a left part and a right part, each with one transaction. Or, as a state machine: after the first buy, after the first sell, after the second buy, after the second sell. Each state's best value updates from the one before it."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ prices[i] ≤ 10⁵."
 ],
 "example": "[3, 3, 5, 0, 0, 3, 1, 4] → 6\n[1, 2, 3, 4, 5] → 4",
 "exampleNote": "First: buy 0 sell 3, buy 1 sell 4.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Best Time to Buy and Sell Stock with Transaction Fee",
  "url": "/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-with-transaction-fee/"
 },
 "next": {
  "title": "Best Time to Buy and Sell Stock IV",
  "url": "/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-iv/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every split point" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each split k, best single transaction in days [0, k) plus best in [k, n).</p>

<ol><li>once(a): track the lowest price, best = max(best, p − low).</li><li>best = max over k of once(left) + once(right).</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    func once(_ a: ArraySlice<Int>) -> Int {
        var low = Int.max, best = 0
        for p in a { low = min(low, p); best = max(best, p - low) }
        return best
    }
    var best = 0
    for k in 0...prices.count {
        best = max(best, once(prices[..<k]) + once(prices[k...]))
    }
    return best
}
```

<p class="dsa-note">Recomputes both halves for every split.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Best left and best right per day" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> left[i] = best transaction within days 0…i (sweep with the running minimum); right[i] = best within i…n − 1 (sweep back with the running maximum). Answer: max left[i] + right[i].</p>

<ol><li>Forward: low, left[i] = max(left[i − 1], p − low).</li><li>Backward: high, right[i] = max(right[i + 1], high − p).</li><li>max over i of left[i] + right[i].</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    let n = prices.count
    var left = [Int](repeating: 0, count: n), right = left
    var low = prices[0]
    for i in 1..<n {
        low = min(low, prices[i])
        left[i] = max(left[i - 1], prices[i] - low)
    }
    var high = prices[n - 1]
    for i in stride(from: n - 2, through: 0, by: -1) {
        high = max(high, prices[i])
        right[i] = max(right[i + 1], high - prices[i])
    }
    return (0..<n).map { left[$0] + right[$0] }.max()!
}
```

<p class="dsa-note">Sharing day i is fine: selling and buying on the same day equals one longer transaction.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Four rolling states" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> buy1 = best after the first buy, sell1 after the first sell, buy2 after the second buy, sell2 after the second sell. Each state can stay or move one step forward.</p>

<ol><li>buy1 = max(buy1, −p).</li><li>sell1 = max(sell1, buy1 + p).</li><li>buy2 = max(buy2, sell1 − p).</li><li>sell2 = max(sell2, buy2 + p).</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    var buy1 = Int.min / 2, sell1 = 0
    var buy2 = Int.min / 2, sell2 = 0
    for p in prices {
        buy1 = max(buy1, -p)
        sell1 = max(sell1, buy1 + p)
        buy2 = max(buy2, sell1 - p)     // second buy uses profit 1
        sell2 = max(sell2, buy2 + p)
    }
    return sell2
}
```

<p class="dsa-note">Updating in this order within a day is safe: same-day buy-then-sell adds 0.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[3, 3, 5, 0, 0, 3, 1, 4] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>p</th><th>buy1</th><th>sell1</th><th>buy2</th><th>sell2</th></tr></thead><tbody><tr><td>3</td><td>−3</td><td>0</td><td>−3</td><td>0</td></tr><tr><td>5</td><td>−3</td><td>2</td><td>−3</td><td>2</td></tr><tr><td>0</td><td>0</td><td>2</td><td>2</td><td>2</td></tr><tr><td>3</td><td>0</td><td>3</td><td>2</td><td>5</td></tr><tr><td>1</td><td>0</td><td>3</td><td>2</td><td>5</td></tr><tr class="hit"><td>4</td><td>0</td><td>4</td><td>2</td><td>6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every split</td><td>O(n²)</td><td>O(1)</td><td>Small input</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Left + right</td><td>O(n)</td><td>O(n)</td><td>Easy to explain</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Four states</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>At most two</b> transactions → four states in order, or best-left + best-right per split day.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Rising prices → one transaction is enough · falling → 0 · a single day → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-iv/">#188 Best Time to Buy and Sell Stock IV</a> · <a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock/">#121 Best Time to Buy and Sell Stock</a> · #689 Maximum Sum of 3 Non-Overlapping Subarrays</p></div><div class="tk hue-green"><span class="num">In one line</span><p>buy1 = max(buy1, −p); sell1 = max(sell1, buy1 + p); buy2 = max(buy2, sell1 − p); sell2 = max(sell2, buy2 + p).</p></div></div>
