---
{
 "title": "Ones and Zeroes",
 "lc": 474,
 "difficulty": "Medium",
 "tags": [
  "0/1 knapsack",
  "Two capacities"
 ],
 "chapter": "Knapsack",
 "chapterNum": "27",
 "chapterSlug": "knapsack",
 "hue": "coral",
 "subtopic": "0/1 knapsack",
 "weight": 4,
 "technique": "Knapsack with two budgets: zeros ≤ m, ones ≤ n",
 "description": "Given binary strings, return the size of the largest subset with at most m zeros and at most n ones in total.",
 "problem": [
  "Given binary strings, return the size of the largest subset with at most m zeros and at most n ones in total.",
  "Each string is an item with two weights (its zeros and its ones) and value 1. That's a 0/1 knapsack with two capacities: dp[i][j] = most strings using at most i zeros and j ones, both loops running backwards."
 ],
 "constraints": [
  "1 ≤ strs.length ≤ 600; length ≤ 100; 1 ≤ m, n ≤ 100."
 ],
 "example": "[\"10\", \"0001\", \"111001\", \"1\", \"0\"]\nm = 5, n = 3 → 4\n[\"10\", \"0\", \"1\"], m = 1, n = 1 → 2",
 "exampleNote": "First: \"10\", \"0001\", \"1\", \"0\" use 5 zeros, 3 ones.",
 "approachCount": 2,
 "best": {
  "time": "O(k · m · n)",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Last Stone Weight II",
  "url": "/notes/dsa/knapsack/last-stone-weight-ii/"
 },
 "next": {
  "title": "Profitable Schemes",
  "url": "/notes/dsa/knapsack/profitable-schemes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised take or skip" time="O(k · m · n)" space="O(k · m · n)" >}}
<p><b>Idea.</b> f(i, zeros left, ones left) = best count from strings i…: skip, or take if it fits.</p>

<ol><li>Count zeros and ones per string once.</li><li>Recurse with both budgets.</li><li>Memoise on the triple.</li></ol>

```swift
func findMaxForm(_ strs: [String], _ m: Int, _ n: Int) -> Int {
    let cnt = strs.map { s in
        (s.filter { $0 == "0" }.count, s.filter { $0 == "1" }.count)
    }
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ m: Int, _ n: Int) -> Int {
        if i == cnt.count { return 0 }
        let key = (i * 101 + m) * 101 + n
        if let v = memo[key] { return v }
        var best = f(i + 1, m, n)  // skip
        let (z, o) = cnt[i]
        if z <= m && o <= n { best = max(best, 1 + f(i + 1, m - z, n - o)) }
        memo[key] = best
        return best
    }
    return f(0, m, n)
}
```

<p class="dsa-note">k = number of strings.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="2-D table over both budgets" time="O(k · m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> the 1-D knapsack trick in two dimensions: for each string, sweep both budgets from high to low so it's counted once.</p>

<ol><li>dp[i][j] = 0.</li><li>For each string (z, o): for i from m down to z, j from n down to o: dp[i][j] = max(dp[i][j], dp[i − z][j − o] + 1).</li><li>Return dp[m][n].</li></ol>

```swift
func findMaxForm(_ strs: [String], _ m: Int, _ n: Int) -> Int {
    let row = [Int](repeating: 0, count: n + 1)
    var dp = [[Int]](repeating: row, count: m + 1)
    for s in strs {
        let z = s.filter { $0 == "0" }.count, o = s.count - z
        if z > m || o > n { continue }
        for i in stride(from: m, through: z, by: -1) {
            for j in stride(from: n, through: o, by: -1) {
                dp[i][j] = max(dp[i][j], dp[i - z][j - o] + 1)
            }
        }
    }
    return dp[m][n]
}
```

<p class="dsa-note">Both loops backwards: each string at most once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">["10", "0", "1"], m = 1, n = 1 · approach 2 (dp[zeros][ones])</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>After</th><th>dp[0][1]</th><th>dp[1][0]</th><th>dp[1][1]</th></tr></thead><tbody><tr><td>"10" (1, 1)</td><td>0</td><td>0</td><td>1</td></tr><tr><td>"0" (1, 0)</td><td>0</td><td>1</td><td>1</td></tr><tr class="hit"><td>"1" (0, 1)</td><td>1</td><td>1</td><td>max(1, dp[1][0] + 1) = 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(k·m·n)</td><td>O(k·m·n)</td><td>From the recursion</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>2-D backwards</td><td>O(k·m·n)</td><td>O(m·n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pick items under <b>two</b> resource limits → knapsack with a 2-D capacity, both loops backwards.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Strings that don't fit alone are skipped · m or n = 0 · duplicate strings.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/partition-equal-subset-sum/">#416 Partition Equal Subset Sum</a> · <a href="/notes/dsa/knapsack/profitable-schemes/">#879 Profitable Schemes</a> · #2585 Number of Ways to Earn Points</p></div><div class="tk hue-green"><span class="num">In one line</span><p>per string (z, o): for i ↓, j ↓: dp[i][j] = max(dp[i][j], dp[i − z][j − o] + 1).</p></div></div>
