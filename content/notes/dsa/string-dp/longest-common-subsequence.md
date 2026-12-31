---
{
 "title": "Longest Common Subsequence",
 "lc": 1143,
 "difficulty": "Medium",
 "tags": [
  "Two-string DP",
  "2-D table"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Two-String DP",
 "weight": 1,
 "technique": "Match → diagonal + 1; mismatch → max(up, left)",
 "description": "Return the length of the longest subsequence common to text1 and text2 (0 if none).",
 "problem": [
  "Return the length of the longest subsequence common to text1 and text2 (0 if none).",
  "Compare the last characters of the two prefixes. If they match, they can both end the common subsequence: 1 + LCS of the shorter prefixes. If not, one of them is unused: drop it from one string or the other and take the better. That's dp[i][j] over prefix lengths."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 1000; lowercase letters."
 ],
 "example": "\"abcde\", \"ace\" → 3\n\"abc\", \"abc\" → 3\n\"abc\", \"def\" → 0",
 "exampleNote": "First: \"ace\".",
 "approachCount": 3,
 "best": {
  "time": "O(n · m)",
  "space": "O(m)"
 },
 "prev": null,
 "next": {
  "title": "Edit Distance",
  "url": "/notes/dsa/string-dp/edit-distance/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion on (i, j)" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> f(i, j) = LCS of a[i…] and b[j…]. Equal heads → 1 + f(i + 1, j + 1); else max of skipping either head.</p>

<ol><li>Either string empty → 0.</li><li>Match → diagonal; else max(skip a, skip b).</li><li>Memo in an n × m grid.</li></ol>

```swift
func longestCommonSubsequence(_ text1: String,
                              _ text2: String) -> Int {
    let a = Array(text1), b = Array(text2)
    let row = [Int](repeating: -1, count: b.count)
    var memo = [[Int]](repeating: row, count: a.count)
    func f(_ i: Int, _ j: Int) -> Int {
        if i == a.count || j == b.count { return 0 }
        if memo[i][j] >= 0 { return memo[i][j] }
        memo[i][j] = a[i] == b[j] ? 1 + f(i + 1, j + 1)
                                  : max(f(i + 1, j), f(i, j + 1))
        return memo[i][j]
    }
    return f(0, 0)
}
```

<p class="dsa-note">Recursion depth up to n + m.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Bottom-up table over prefixes" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> dp[i][j] = LCS of the first i chars of a and first j of b. Row 0 and column 0 are 0.</p>

<ol><li>a[i − 1] == b[j − 1] → dp[i − 1][j − 1] + 1.</li><li>Else max(dp[i − 1][j], dp[i][j − 1]).</li><li>Return dp[n][m].</li></ol>

```swift
func longestCommonSubsequence(_ text1: String,
                              _ text2: String) -> Int {
    let a = Array(text1), b = Array(text2), n = a.count, m = b.count
    let row = [Int](repeating: 0, count: m + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    for i in 1...n {
        for j in 1...m {
            dp[i][j] = a[i - 1] == b[j - 1]
                ? dp[i - 1][j - 1] + 1
                : max(dp[i - 1][j], dp[i][j - 1])
        }
    }
    return dp[n][m]
}
```

<p class="dsa-note">Keep this table to rebuild the subsequence itself.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One row + diagonal variable" time="O(n · m)" space="O(m)" >}}
<p><b>Idea.</b> each cell needs up, left and up-left. Keep one row; before overwriting dp[j], save it as the next cell's diagonal.</p>

<ol><li>diag = 0 at the start of each row.</li><li>up = dp[j]; dp[j] = match ? diag + 1 : max(up, dp[j − 1]); diag = up.</li></ol>

```swift
func longestCommonSubsequence(_ text1: String,
                              _ text2: String) -> Int {
    let b = Array(text2), m = b.count
    var dp = [Int](repeating: 0, count: m + 1)
    for ch in text1 {
        var diag = 0  // dp[i - 1][j - 1]
        for j in 1...m {
            let up = dp[j]
            dp[j] = ch == b[j - 1] ? diag + 1 : max(up, dp[j - 1])
            diag = up
        }
    }
    return dp[m]
}
```

<p class="dsa-note">Use the shorter string as b to save memory.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"abcde" (rows) vs "ace" (columns) · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th></th><th>a</th><th>c</th><th>e</th></tr></thead><tbody><tr><td>a</td><td>1</td><td>1</td><td>1</td></tr><tr><td>b</td><td>1</td><td>1</td><td>1</td></tr><tr><td>c</td><td>1</td><td>2</td><td>2</td></tr><tr><td>d</td><td>1</td><td>2</td><td>2</td></tr><tr class="hit"><td>e</td><td>1</td><td>2</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(nm)</td><td>O(nm)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(nm)</td><td>O(nm)</td><td>Rebuild the string</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One row</td><td>O(nm)</td><td>O(m)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Two sequences, find what they <b>share in order</b> → dp[i][j] over prefixes: match diagonal, else max of up/left.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No common letters → 0 · identical strings → length · one string empty.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/edit-distance/">#72 Edit Distance</a> · <a href="/notes/dsa/string-dp/shortest-common-supersequence/">#1092 Shortest Common Supersequence</a> · #583 Delete Operation for Two Strings</p></div><div class="tk hue-green"><span class="num">In one line</span><p>match: dp[i−1][j−1] + 1; else max(dp[i−1][j], dp[i][j−1]).</p></div></div>
