---
{
 "title": "Edit Distance",
 "lc": 72,
 "difficulty": "Medium",
 "tags": [
  "Two-string DP",
  "Levenshtein"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Two-String DP",
 "weight": 2,
 "technique": "Insert = left, delete = up, replace = diagonal, each + 1",
 "description": "Return the minimum number of single-character insertions, deletions and replacements that turn word1 into word2.",
 "problem": [
  "Return the minimum number of single-character insertions, deletions and replacements that turn word1 into word2.",
  "Look at the last characters of the two prefixes. Equal: no cost, solve the shorter prefixes. Otherwise do one operation: delete from word1 (up), insert word2's last char (left), or replace (diagonal), and pay 1. Base cases: turning a prefix into empty costs its length."
 ],
 "constraints": [
  "0 ≤ lengths ≤ 500; lowercase letters."
 ],
 "example": "\"horse\", \"ros\" → 3\n\"intention\", \"execution\" → 5",
 "exampleNote": "First: horse → rorse → rose → ros.",
 "approachCount": 3,
 "best": {
  "time": "O(n · m)",
  "space": "O(m)"
 },
 "prev": {
  "title": "Longest Common Subsequence",
  "url": "/notes/dsa/string-dp/longest-common-subsequence/"
 },
 "next": {
  "title": "Interleaving String",
  "url": "/notes/dsa/string-dp/interleaving-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion on (i, j)" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> f(i, j) = cost to turn a[i…] into b[j…]. One side exhausted → insert or delete the rest.</p>

<ol><li>i == n → m − j; j == m → n − i.</li><li>Equal heads → f(i + 1, j + 1).</li><li>Else 1 + min(delete, insert, replace).</li></ol>

```swift
func minDistance(_ word1: String, _ word2: String) -> Int {
    let a = Array(word1), b = Array(word2)
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ j: Int) -> Int {
        if i == a.count { return b.count - j }  // insert the rest
        if j == b.count { return a.count - i }  // delete the rest
        if let v = memo[i * 501 + j] { return v }
        let v = a[i] == b[j] ? f(i + 1, j + 1)
            : 1 + min(f(i + 1, j), f(i, j + 1), f(i + 1, j + 1))
        memo[i * 501 + j] = v
        return v
    }
    return f(0, 0)
}
```

<p class="dsa-note">Three moves map to the three neighbours.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Bottom-up table" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> dp[i][j] = edits to turn a's first i chars into b's first j. dp[i][0] = i, dp[0][j] = j.</p>

<ol><li>Equal → dp[i − 1][j − 1].</li><li>Else 1 + min(up, left, diagonal).</li><li>Return dp[n][m].</li></ol>

```swift
func minDistance(_ word1: String, _ word2: String) -> Int {
    let a = Array(word1), b = Array(word2), n = a.count, m = b.count
    let row = [Int](repeating: 0, count: m + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    for i in 0...n { dp[i][0] = i }
    for j in 0...m { dp[0][j] = j }
    for i in stride(from: 1, through: n, by: 1) {
        for j in stride(from: 1, through: m, by: 1) {
            dp[i][j] = a[i - 1] == b[j - 1] ? dp[i - 1][j - 1]
                : 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
        }
    }
    return dp[n][m]
}
```

<p class="dsa-note">Classic Levenshtein table.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One row + diagonal" time="O(n · m)" space="O(m)" >}}
<p><b>Idea.</b> same rolling trick as LCS; the row starts at i (cost of deleting i chars).</p>

<ol><li>dp = 0…m.</li><li>Row i: diag = dp[0]; dp[0] = i.</li><li>dp[j] = equal ? diag : 1 + min(up, dp[j − 1], diag).</li></ol>

```swift
func minDistance(_ word1: String, _ word2: String) -> Int {
    let b = Array(word2), m = b.count
    var dp = Array(0...m)  // empty word1 → insert j chars
    for (i, ch) in word1.enumerated() {
        var diag = dp[0]
        dp[0] = i + 1
        for j in stride(from: 1, through: m, by: 1) {
            let up = dp[j]
            dp[j] = ch == b[j - 1] ? diag : 1 + min(up, dp[j - 1], diag)
            diag = up
        }
    }
    return dp[m]
}
```

<p class="dsa-note">up is the old dp[j], read before it's overwritten.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"horse" (rows) → "ros" (columns) · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th></th><th>""</th><th>r</th><th>o</th><th>s</th></tr></thead><tbody><tr><td>""</td><td>0</td><td>1</td><td>2</td><td>3</td></tr><tr><td>h</td><td>1</td><td>1</td><td>2</td><td>3</td></tr><tr><td>o</td><td>2</td><td>2</td><td>1</td><td>2</td></tr><tr><td>r</td><td>3</td><td>2</td><td>2</td><td>2</td></tr><tr><td>s</td><td>4</td><td>3</td><td>3</td><td>2</td></tr><tr class="hit"><td>e</td><td>5</td><td>4</td><td>4</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(nm)</td><td>O(nm)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(nm)</td><td>O(nm)</td><td>Recover the edits</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One row</td><td>O(nm)</td><td>O(m)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Minimum <b>insert / delete / replace</b> between two strings → Levenshtein table.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Either empty → the other's length · identical → 0 · one char apart.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/longest-common-subsequence/">#1143 Longest Common Subsequence</a> · #583 Delete Operation for Two Strings · <a href="/notes/dsa/arrays-and-strings-basics/one-edit-distance/">#161 One Edit Distance</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>equal: diag; else 1 + min(up, left, diag); borders i and j.</p></div></div>
