---
{
 "title": "Coin Change II",
 "lc": 518,
 "difficulty": "Medium",
 "tags": [
  "Unbounded knapsack",
  "Counting combinations"
 ],
 "chapter": "Knapsack",
 "chapterNum": "27",
 "chapterSlug": "knapsack",
 "hue": "coral",
 "subtopic": "Unbounded knapsack",
 "weight": 7,
 "technique": "Coins outer, amounts inner = combinations",
 "description": "Return the number of combinations of coins (unlimited supply) that sum to amount. Order doesn't matter: 1 + 2 and 2 + 1 are the same.",
 "problem": [
  "Return the number of combinations of coins (unlimited supply) that sum to amount. Order doesn't matter: 1 + 2 and 2 + 1 are the same.",
  "To count each multiset once, decide coin by coin: first how many of coin 0, then coin 1, and so on. In the table that means coins in the outer loop and amounts in the inner, forward loop. Swapping the loops would count orderings instead."
 ],
 "constraints": [
  "1 ≤ coins.length ≤ 300; 1 ≤ coins[i] ≤ 5000; 0 ≤ amount ≤ 5000; the answer fits a signed 32-bit integer."
 ],
 "example": "amount 5, [1, 2, 5] → 4\namount 3, [2] → 0\namount 10, [10] → 1",
 "exampleNote": "First: 5, 2+2+1, 2+1+1+1, 1+1+1+1+1.",
 "approachCount": 2,
 "best": {
  "time": "O(C · A)",
  "space": "O(A)"
 },
 "prev": {
  "title": "Coin Change",
  "url": "/notes/dsa/knapsack/coin-change/"
 },
 "next": {
  "title": "Perfect Squares",
  "url": "/notes/dsa/knapsack/perfect-squares/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memo on (coin index, amount)" time="O(C · A)" space="O(C · A)" >}}
<p><b>Idea.</b> f(i, a) = ways to make a using coins i…: use coin i again (stay on i) or move past it.</p>

<ol><li>a == 0 → 1; no coins or a &lt; 0 → 0.</li><li>f(i, a − coins[i]) + f(i + 1, a).</li><li>Memoise.</li></ol>

```swift
func change(_ amount: Int, _ coins: [Int]) -> Int {
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ a: Int) -> Int {
        if a == 0 { return 1 }
        if i == coins.count || a < 0 { return 0 }
        let key = i * 5001 + a
        if let v = memo[key] { return v }
        let v = f(i, a - coins[i]) + f(i + 1, a)  // reuse or move on
        memo[key] = v
        return v
    }
    return f(0, amount)
}
```

<p class="dsa-note">Staying on i is what allows reuse; moving on prevents reordering.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="1-D table, coins outer" time="O(C · A)" space="O(A)" >}}
<p><b>Idea.</b> after processing coins 0…i, dp[a] = combinations using only those coins. A forward inner loop lets coin i be reused.</p>

<ol><li>dp[0] = 1.</li><li>For each coin c, a from c up to amount: dp[a] += dp[a − c].</li><li>Return dp[amount].</li></ol>

```swift
func change(_ amount: Int, _ coins: [Int]) -> Int {
    var dp = [Int](repeating: 0, count: amount + 1)
    dp[0] = 1
    for c in coins where c <= amount {
        for a in c...amount {
            dp[a] &+= dp[a - c]  // forward: c can repeat
        }
    }
    return dp[amount]
}
```

<p class="dsa-note">Forward = unbounded. Swap the loops and you get #377 (orderings).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">amount 5, [1, 2, 5] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>After coin</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead><tbody><tr><td>start</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td></tr><tr><td>2</td><td>1</td><td>1</td><td>2</td><td>2</td><td>3</td><td>3</td></tr><tr class="hit"><td>5</td><td>1</td><td>1</td><td>2</td><td>2</td><td>3</td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(C·A)</td><td>O(C·A)</td><td>From the recursion</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>1-D coins outer</td><td>O(C·A)</td><td>O(A)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count <b>combinations</b> (order ignored) with reuse → items outer, totals inner forward.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>amount 0 → 1 · no coin fits → 0 · intermediate counts can exceed 32 bits (&amp;+= avoids a trap).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/coin-change/">#322 Coin Change</a> · #377 Combination Sum IV · <a href="/notes/dsa/backtracking/combination-sum/">#39 Combination Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[0] = 1; for coin: for a in c…amount: dp[a] += dp[a − c].</p></div></div>
