---
{
 "title": "Best Time to Buy and Sell Stock",
 "lc": 121,
 "difficulty": "Easy",
 "tags": [
  "Min so far",
  "One pass"
 ],
 "chapter": "Kadane's Algorithm",
 "chapterNum": "07",
 "chapterSlug": "kadanes-algorithm",
 "hue": "teal",
 "subtopic": "Classic kadane",
 "weight": 1,
 "technique": "Running minimum",
 "description": "prices[i] is the price on day i. Make exactly one trade: buy on one day and sell on a later day. Return the biggest profit, or 0 if every trade loses money",
 "problem": [
  "<code>prices[i]</code> is the price on day i. Make <b>exactly one trade</b>: buy on one day and sell on a <b>later</b> day. Return the biggest profit, or <b>0</b> if every trade loses money.",
  "Looking back at a price chart: what was the biggest climb from a low point to a later high point?"
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ prices[i] ≤ 10⁴.",
  "You must buy before you sell."
 ],
 "example": "Input:  prices = [7, 1, 5, 3, 6, 4]\nOutput: 5\n\nInput:  prices = [7, 6, 4, 3, 1]\nOutput: 0",
 "exampleNote": "Buy at 1 (day 1), sell at 6 (day 4). Selling at 7 isn't allowed: day 0 comes before the buy.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Maximum Subarray",
  "url": "/notes/dsa/kadanes-algorithm/maximum-subarray/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every buy/sell pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each buy day i, check every later sell day j and keep the best difference.</p>

<ol><li>Outer loop: buy day i.</li><li>Inner loop: sell day j &gt; i.</li><li><code>best = max(best, prices[j] - prices[i])</code>.</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    var best = 0
    for i in 0..<prices.count {
        for j in (i + 1)..<prices.count {
            best = max(best, prices[j] - prices[i])
        }
    }
    return best
}
```

<p class="dsa-note">10⁵ days → about 5 × 10⁹ pairs: time limit exceeded.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix-minimum array" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> if you sell on day i, the best buy is the cheapest price on or before day i. Precompute it for every day, then check each sell day once.</p>

<ol><li><code>minLeft[i] = min(minLeft[i - 1], prices[i])</code>.</li><li><code>best = max(prices[i] - minLeft[i])</code>.</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    var minLeft = prices  // cheapest price up to day i
    for i in 1..<prices.count {
        minLeft[i] = min(minLeft[i - 1], prices[i])
    }
    var best = 0
    for i in prices.indices {
        best = max(best, prices[i] - minLeft[i])
    }
    return best
}
```

<p class="dsa-note">Two passes and an extra array.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Track the cheapest price so far" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the prefix-minimum array is only ever read at the current day, so one variable is enough. Update the cheapest buy, then ask "what if I sold today?"</p>

<ol><li><code>minPrice = min(minPrice, p)</code>.</li><li><code>best = max(best, p - minPrice)</code>.</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    var minPrice = Int.max, best = 0
    for p in prices {
        minPrice = min(minPrice, p)     // best day to have bought
        best = max(best, p - minPrice)  // sell today?
    }
    return best
}
```

<p class="dsa-note">Updating the minimum first means a same-day buy and sell gives 0, never a negative.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">prices = <code>[7, 1, 5, 3, 6, 4]</code></p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>day</th><th>p</th><th>minPrice</th><th>p − minPrice</th><th>best</th></tr></thead><tbody><tr><td>0</td><td>7</td><td>7</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td></tr><tr><td>2</td><td>5</td><td>1</td><td>4</td><td>4</td></tr><tr><td>3</td><td>3</td><td>1</td><td>2</td><td>4</td></tr><tr class="hit"><td>4</td><td>6</td><td>1</td><td>5</td><td>5</td></tr><tr><td>5</td><td>4</td><td>1</td><td>3</td><td>5 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The best trade is found on day 4; day 5 can't beat it.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix-min array</td><td>O(n)</td><td>O(n)</td><td>Explains the idea step by step</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Running minimum</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Best pair with i &lt; j" → for each j, keep the <b>best value seen before j</b> in one variable.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One day → 0 · prices only fall → 0 · lowest price on the last day → it can't be used as a buy.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock-ii/">#122 Stock II (unlimited trades)</a> · <a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-iii/">#123 Stock III</a> · <a href="/notes/dsa/kadanes-algorithm/maximum-subarray/">#53 Maximum Subarray (Kadane, same running idea)</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>minPrice = min(minPrice, p); best = max(best, p − minPrice). One pass, O(1). Update the minimum before computing the profit.</p></div></div>
