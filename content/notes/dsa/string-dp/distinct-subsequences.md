---
{
 "title": "Distinct Subsequences",
 "lc": 115,
 "difficulty": "Hard",
 "tags": [
  "Two-string DP",
  "Counting"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Two-String DP",
 "weight": 5,
 "technique": "dp[j] += dp[j − 1] when s's char matches t[j − 1]",
 "description": "Return the number of distinct subsequences of s that equal t (counting by chosen positions).",
 "problem": [
  "Return the number of distinct subsequences of s that equal t (counting by chosen positions).",
  "Walk through s. Each character can be skipped, or, if it equals t[j], used as t's j-th letter. So ways(i, j) = ways(i + 1, j) + (match ? ways(i + 1, j + 1) : 0). An empty t is matched exactly one way."
 ],
 "constraints": [
  "1 ≤ |s|, |t| ≤ 1000; the answer fits a 32-bit integer."
 ],
 "example": "\"rabbbit\", \"rabbit\" → 3\n\"babgbag\", \"bag\" → 5",
 "exampleNote": "First: any one of the three b's can be the one left out.",
 "approachCount": 3,
 "best": {
  "time": "O(n · m)",
  "space": "O(m)"
 },
 "prev": {
  "title": "Minimum Deletions to Make String Balanced",
  "url": "/notes/dsa/string-dp/minimum-deletions-to-make-string-balanced/"
 },
 "next": {
  "title": "Shortest Common Supersequence",
  "url": "/notes/dsa/string-dp/shortest-common-supersequence/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion on (i, j)" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> f(i, j) = ways to match t[j…] inside s[i…]: skip s[i], plus use it if it matches t[j].</p>

<ol><li>j == m → 1; i == n → 0.</li><li>r = f(i + 1, j) (+ f(i + 1, j + 1) on a match).</li><li>Memoise.</li></ol>

```swift
func numDistinct(_ s: String, _ t: String) -> Int {
    let a = Array(s), b = Array(t)
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ j: Int) -> Int {
        if j == b.count { return 1 }  // all of t matched
        if a.count - i < b.count - j { return 0 }
        if let v = memo[i * 1001 + j] { return v }
        var r = f(i + 1, j)  // skip a[i]
        if a[i] == b[j] { r &+= f(i + 1, j + 1) }  // use it
        memo[i * 1001 + j] = r
        return r
    }
    return f(0, 0)
}
```

<p class="dsa-note">Early exit when s has fewer chars left than t also helps.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="2-D table over prefixes" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> dp[i][j] = ways s[..i] contains t[..j]. Column 0 is all 1s.</p>

<ol><li>dp[i][j] = dp[i − 1][j] (+ dp[i − 1][j − 1] on a match).</li><li>Return dp[n][m].</li></ol>

```swift
func numDistinct(_ s: String, _ t: String) -> Int {
    let a = Array(s), b = Array(t), n = a.count, m = b.count
    let row = [Int](repeating: 0, count: m + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    for i in 0...n { dp[i][0] = 1 }  // empty t: one way
    for i in stride(from: 1, through: n, by: 1) {
        for j in stride(from: 1, through: m, by: 1) {
            dp[i][j] = dp[i - 1][j]
            if a[i - 1] == b[j - 1] { dp[i][j] &+= dp[i - 1][j - 1] }
        }
    }
    return dp[n][m]
}
```

<p class="dsa-note">&amp;+ wraps instead of trapping on huge intermediate counts.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One row, j backwards" time="O(n · m)" space="O(m)" >}}
<p><b>Idea.</b> updating j from high to low means dp[j − 1] is still the previous row's value: the 0/1 knapsack trick.</p>

<ol><li>dp[0] = 1.</li><li>For each char of s, j from m down to 1: on match dp[j] += dp[j − 1].</li><li>Return dp[m].</li></ol>

```swift
func numDistinct(_ s: String, _ t: String) -> Int {
    let b = Array(t), m = b.count
    var dp = [Int](repeating: 0, count: m + 1)
    dp[0] = 1
    for ch in s {
        for j in stride(from: m, through: 1, by: -1) where ch == b[j - 1] {
            dp[j] &+= dp[j - 1]  // backwards: ch used once
        }
    }
    return dp[m]
}
```

<p class="dsa-note">Each s character is used at most once per match.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"babgbag", t = "bag" · approach 3 (dp[1…3])</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>ch</th><th>b</th><th>ba</th><th>bag</th></tr></thead><tbody><tr><td>b</td><td>1</td><td>0</td><td>0</td></tr><tr><td>a</td><td>1</td><td>1</td><td>0</td></tr><tr><td>b</td><td>2</td><td>1</td><td>0</td></tr><tr><td>g</td><td>2</td><td>1</td><td>1</td></tr><tr><td>b</td><td>3</td><td>1</td><td>1</td></tr><tr><td>a</td><td>3</td><td>4</td><td>1</td></tr><tr class="hit"><td>g</td><td>3</td><td>4</td><td>5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(nm)</td><td>O(nm)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(nm)</td><td>O(nm)</td><td>Easy to trace</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One row backwards</td><td>O(nm)</td><td>O(m)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Count</b> the ways one string appears as a subsequence of another → skip + use on match.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>t longer than s → 0 · t empty → 1 · repeated letters.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/longest-common-subsequence/">#1143 Longest Common Subsequence</a> · #940 Distinct Subsequences II · <a href="/notes/dsa/two-pointers/is-subsequence/">#392 Is Subsequence</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[0] = 1; for ch, j ↓: if ch == t[j − 1]: dp[j] += dp[j − 1].</p></div></div>
