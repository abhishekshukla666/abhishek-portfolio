---
{
 "title": "Profitable Schemes",
 "lc": 879,
 "difficulty": "Hard",
 "tags": [
  "0/1 knapsack",
  "Counting",
  "Capped dimension"
 ],
 "chapter": "Knapsack",
 "chapterNum": "27",
 "chapterSlug": "knapsack",
 "hue": "coral",
 "subtopic": "0/1 knapsack",
 "weight": 5,
 "technique": "Count by (members used, profit capped at minProfit)",
 "description": "Crime i needs group[i] members and earns profit[i]; a member can join only one crime. Count the subsets of crimes using at most n members with total profit",
 "problem": [
  "Crime i needs group[i] members and earns profit[i]; a member can join only one crime. Count the subsets of crimes using at most n members with total profit at least minProfit, modulo 10⁹ + 7.",
  "Counting 0/1 knapsack with two dimensions: members used and profit made. Profit only matters up to minProfit, so cap it there: every \"profit ≥ minProfit\" state merges into one bucket, which keeps the table small."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; 0 ≤ minProfit ≤ 100; 1 ≤ crimes ≤ 100; group[i] ≤ 100; profit[i] ≤ 100."
 ],
 "example": "n = 5, minProfit = 3\ngroup [2, 2], profit [2, 3] → 2\nn = 10, minProfit = 5\ngroup [2, 3, 5], profit [6, 7, 8] → 7",
 "exampleNote": "First: {1} and {0, 1}.",
 "approachCount": 2,
 "best": {
  "time": "O(k · n · P)",
  "space": "O(n · P)"
 },
 "prev": {
  "title": "Ones and Zeroes",
  "url": "/notes/dsa/knapsack/ones-and-zeroes/"
 },
 "next": {
  "title": "Coin Change",
  "url": "/notes/dsa/knapsack/coin-change/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised take or skip" time="O(k · n · P)" space="O(k · n · P)" >}}
<p><b>Idea.</b> f(i, members used, profit so far capped at P) = number of valid ways for crimes i…</p>

<ol><li>At the end: 1 if profit ≥ P.</li><li>Skip, or take if members still fit (cap profit).</li><li>Memoise; mod each sum.</li></ol>

```swift
func profitableSchemes(_ n: Int, _ minProfit: Int,
                       _ group: [Int], _ profit: [Int]) -> Int {
    let mod = 1_000_000_007
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ used: Int, _ p: Int) -> Int {
        if i == group.count { return p >= minProfit ? 1 : 0 }
        let key = (i * 101 + used) * 101 + p
        if let v = memo[key] { return v }
        var r = f(i + 1, used, p)
        if used + group[i] <= n {
            r += f(i + 1, used + group[i], min(minProfit, p + profit[i]))
        }
        memo[key] = r % mod
        return r % mod
    }
    return f(0, 0, 0)
}
```

<p class="dsa-note">k = number of crimes, P = minProfit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Table: members × capped profit" time="O(k · n · P)" space="O(n · P)" >}}
<p><b>Idea.</b> dp[m][q] = ways using exactly m members with profit q (capped). For each crime, sweep members backwards so it's used once; any q order works since the cap merges into a different index only from below.</p>

<ol><li>dp[0][0] = 1.</li><li>For each crime (g, p), m from n down to g, q from P down to 0: dp[m][min(P, q + p)] += dp[m − g][q].</li><li>Answer Σ dp[m][P].</li></ol>

```swift
func profitableSchemes(_ n: Int, _ minProfit: Int,
                       _ group: [Int], _ profit: [Int]) -> Int {
    let mod = 1_000_000_007, P = minProfit
    let row = [Int](repeating: 0, count: P + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    dp[0][0] = 1  // no crimes, no members, no profit
    for (g, p) in zip(group, profit) where g <= n {
        for m in stride(from: n, through: g, by: -1) {
            for q in stride(from: P, through: 0, by: -1) {
                let to = min(P, q + p)  // cap at minProfit
                dp[m][to] = (dp[m][to] + dp[m - g][q]) % mod
            }
        }
    }
    return dp.reduce(0) { ($0 + $1[P]) % mod }
}
```

<p class="dsa-note">The member loop going backwards is what keeps it 0/1.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 5, P = 3, group [2, 2], profit [2, 3] · approach 2 (nonzero cells)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>After</th><th>Cells (members, profit) → ways</th></tr></thead><tbody><tr><td>start</td><td>(0, 0) → 1</td></tr><tr><td>crime 0 (2, 2)</td><td>(0, 0) 1 · (2, 2) 1</td></tr><tr><td>crime 1 (2, 3)</td><td>(0, 0) 1 · (2, 2) 1 · (2, 3) 1 · (4, 3) 1</td></tr><tr class="hit"><td>answer</td><td>dp[2][3] + dp[4][3] = 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(k·n·P)</td><td>O(k·n·P)</td><td>From the recursion</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Capped table</td><td>O(k·n·P)</td><td>O(n·P)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count subsets under a budget with an <b>"at least" goal</b> → cap the goal dimension at its threshold.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>minProfit = 0 → every subset that fits counts (including empty) · crimes too big for n · mod every addition.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/ones-and-zeroes/">#474 Ones and Zeroes</a> · <a href="/notes/dsa/knapsack/target-sum/">#494 Target Sum</a> · #2585 Number of Ways to Earn Points</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[members][min(P, profit)]; members backwards; sum dp[m][P].</p></div></div>
