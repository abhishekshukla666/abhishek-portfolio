---
{
 "title": "Best Time to Buy and Sell Stock II",
 "lc": 122,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "State machine DP"
 ],
 "chapter": "Kadane's Algorithm",
 "chapterNum": "07",
 "chapterSlug": "kadanes-algorithm",
 "hue": "teal",
 "subtopic": "Classic kadane",
 "weight": 3,
 "technique": "Greedy: add every rise",
 "description": "Same prices, but you may trade as many times as you like, holding at most one share at a time. Return the maximum profit.",
 "problem": [
  "Same prices, but you may trade <b>as many times as you like</b>, holding at most one share at a time. Return the maximum profit.",
  "Walking over hills: collect every uphill step and skip every downhill one."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 × 10⁴; 0 ≤ prices[i] ≤ 10⁴.",
  "You can sell and buy again on the same day."
 ],
 "example": "Input:  prices = [7, 1, 5, 3, 6, 4]\nOutput: 7\n\nInput:  prices = [1, 2, 3, 4, 5]\nOutput: 4",
 "exampleNote": "Buy 1 → sell 5 (+4), buy 3 → sell 6 (+3). In the second case, 1 → 5 equals the sum of the daily rises.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Subarray",
  "url": "/notes/dsa/kadanes-algorithm/maximum-subarray/"
 },
 "next": {
  "title": "Best Sightseeing Pair",
  "url": "/notes/dsa/kadanes-algorithm/best-sightseeing-pair/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every choice (recursion)" time="O(2ⁿ)" space="O(n)" >}}
<p><b>Idea.</b> on each day either do nothing or act: buy if free, sell if holding. Take the better branch.</p>

<ol><li><code>skip = best(day + 1, holding)</code>.</li><li><code>act</code> = sell or buy, then recurse.</li><li>Return <code>max(skip, act)</code>.</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    func best(_ day: Int, _ holding: Bool) -> Int {
        if day == prices.count { return 0 }
        let skip = best(day + 1, holding)
        let act = holding
            ? prices[day] + best(day + 1, false)   // sell
            : -prices[day] + best(day + 1, true)   // buy
        return max(skip, act)
    }
    return best(0, false)
}
```

<p class="dsa-note">Two branches per day. Memoising (day, holding) leads to Approach 2.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Two-state DP: free / hold" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> track the best cash when <b>free</b> (no share) and when <b>holding</b> one. Each day: free = rest or sell; hold = rest or buy.</p>

<ol><li><code>newFree = max(free, hold + p)</code>.</li><li><code>newHold = max(hold, free - p)</code>.</li><li>Return <code>free</code>.</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    var free = 0, hold = Int.min / 2  // best cash without / with a share
    for p in prices {
        let newFree = max(free, hold + p)  // rest or sell
        let newHold = max(hold, free - p)  // rest or buy
        free = newFree
        hold = newHold
    }
    return free
}
```

<p class="dsa-note">Extends directly to fees (#714) and cooldowns (#309).</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Greedy: add every rise" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> any climb from a to b over several days equals the sum of its daily rises. So adding every positive day-to-day difference gives the best possible total.</p>

<ol><li>For each day i ≥ 1.</li><li><code>prices[i] &gt; prices[i - 1]</code> → add the difference.</li></ol>

```swift
func maxProfit(_ prices: [Int]) -> Int {
    var profit = 0
    for i in 1..<prices.count where prices[i] > prices[i - 1] {
        profit += prices[i] - prices[i - 1]
    }
    return profit
}
```

<p class="dsa-note">Shortest code; only valid with no fee or cooldown.</p><p class="dsa-why"><b>Why <code>Int.min / 2</code>?</b> <code>hold + p</code> on day 0 would overflow <code>Int.min</code>, which traps in Swift. Halving leaves room for the addition.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">prices = <code>[7, 1, 5, 3, 6, 4]</code> · greedy</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>prices[i − 1] → prices[i]</th><th>difference</th><th>added?</th><th>profit</th></tr></thead><tbody><tr><td>1</td><td>7 → 1</td><td>−6</td><td>No</td><td>0</td></tr><tr><td>2</td><td>1 → 5</td><td>+4</td><td>Yes</td><td>4</td></tr><tr><td>3</td><td>5 → 3</td><td>−2</td><td>No</td><td>4</td></tr><tr><td>4</td><td>3 → 6</td><td>+3</td><td>Yes</td><td>7</td></tr><tr class="hit"><td>5</td><td>6 → 4</td><td>−2</td><td>No</td><td>7 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The two rises match the two trades: 1 → 5 and 3 → 6.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(2ⁿ)</td><td>O(n)</td><td>Shows the choices</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Free / hold DP</td><td>O(n)</td><td>O(1)</td><td>Fees, cooldowns, k trades</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Add every rise</td><td>O(n)</td><td>O(1)</td><td>Default for this exact problem</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Unlimited trades, no fee → <b>sum of positive differences</b>. Any extra rule (fee, cooldown, k trades) → <b>state-machine DP</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 0 · prices only fall → 0 · flat prices → 0 · same-day sell and buy is allowed.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock/">#121 Stock I</a> · <a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-with-transaction-fee/">#714 Stock with Transaction Fee</a> · <a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-with-cooldown/">#309 Stock with Cooldown</a> · <a href="/notes/dsa/state-machine-dp/best-time-to-buy-and-sell-stock-iv/">#188 Stock IV</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Add prices[i] − prices[i − 1] whenever it's positive. For fees or cooldowns, switch to free/hold DP. O(n), O(1).</p></div></div>
