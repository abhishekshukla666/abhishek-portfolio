---
{
 "title": "Interleaving String",
 "lc": 97,
 "difficulty": "Medium",
 "tags": [
  "Two-string DP",
  "Boolean table"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Two-String DP",
 "weight": 3,
 "technique": "dp[i][j] = s3's first i + j chars can be built from s1[..i] and s2[..j]",
 "description": "Return true if s3 is formed by interleaving s1 and s2: merging them while keeping each string's own character order.",
 "problem": [
  "Return true if s3 is formed by interleaving s1 and s2: merging them while keeping each string's own character order.",
  "After using i characters of s1 and j of s2, exactly i + j characters of s3 are matched, so (i, j) is the whole state. The next character of s3 must come from s1 or from s2; dp[i][j] is true if either source matches and the state before it was true."
 ],
 "constraints": [
  "0 ≤ |s1|, |s2| ≤ 100; |s3| ≤ 200."
 ],
 "example": "\"aabcc\", \"dbbca\", \"aadbbcbcac\" → true\n\"aabcc\", \"dbbca\", \"aadbbbaccc\" → false",
 "exampleNote": "Lengths must add up, or the answer is false at once.",
 "approachCount": 3,
 "best": {
  "time": "O(n · m)",
  "space": "O(m)"
 },
 "prev": {
  "title": "Edit Distance",
  "url": "/notes/dsa/string-dp/edit-distance/"
 },
 "next": {
  "title": "Minimum Deletions to Make String Balanced",
  "url": "/notes/dsa/string-dp/minimum-deletions-to-make-string-balanced/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion on (i, j)" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> f(i, j): can s3[i + j…] be built from s1[i…] and s2[j…]? Try taking the next char from s1, then from s2.</p>

<ol><li>Length check.</li><li>Both used up → true.</li><li>Take from s1 if it matches s3[k], or from s2.</li></ol>

```swift
func isInterleave(_ s1: String, _ s2: String, _ s3: String) -> Bool {
    let a = Array(s1), b = Array(s2), c = Array(s3)
    if a.count + b.count != c.count { return false }
    var memo: [Int: Bool] = [:]
    func f(_ i: Int, _ j: Int) -> Bool {
        if i == a.count && j == b.count { return true }
        if let v = memo[i * 101 + j] { return v }
        let k = i + j
        let v = (i < a.count && a[i] == c[k] && f(i + 1, j))
             || (j < b.count && b[j] == c[k] && f(i, j + 1))
        memo[i * 101 + j] = v
        return v
    }
    return f(0, 0)
}
```

<p class="dsa-note">Without memo, matching letters in both strings cause exponential branching.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Boolean table" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> dp[i][j] = s1[..i] and s2[..j] interleave to s3[..i + j]. Coming from above uses s1's char; from the left uses s2's.</p>

<ol><li>dp[0][0] = true.</li><li>dp[i][j] = (up && s1[i − 1] == s3[i + j − 1]) || (left && s2[j − 1] == s3[i + j − 1]).</li><li>Return dp[n][m].</li></ol>

```swift
func isInterleave(_ s1: String, _ s2: String, _ s3: String) -> Bool {
    let a = Array(s1), b = Array(s2), c = Array(s3)
    let n = a.count, m = b.count
    if n + m != c.count { return false }
    let row = [Bool](repeating: false, count: m + 1)
    var dp = [[Bool]](repeating: row, count: n + 1)
    for i in 0...n {
        for j in 0...m {
            if i == 0 && j == 0 { dp[0][0] = true; continue }
            let up = i > 0 && dp[i - 1][j] && a[i - 1] == c[i + j - 1]
            let left = j > 0 && dp[i][j - 1] && b[j - 1] == c[i + j - 1]
            dp[i][j] = up || left
        }
    }
    return dp[n][m]
}
```

<p class="dsa-note">Row 0 and column 0 use one string only.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One row" time="O(n · m)" space="O(m)" >}}
<p><b>Idea.</b> dp[j] before the update is "up"; dp[j − 1] after its update is "left".</p>

<ol><li>Same rule, one array.</li><li>Process j left to right inside each row.</li></ol>

```swift
func isInterleave(_ s1: String, _ s2: String, _ s3: String) -> Bool {
    let a = Array(s1), b = Array(s2), c = Array(s3)
    let n = a.count, m = b.count
    if n + m != c.count { return false }
    var dp = [Bool](repeating: false, count: m + 1)
    for i in 0...n {
        for j in 0...m {
            if i == 0 && j == 0 { dp[0] = true; continue }
            let up = i > 0 && dp[j] && a[i - 1] == c[i + j - 1]
            let left = j > 0 && dp[j - 1] && b[j - 1] == c[i + j - 1]
            dp[j] = up || left
        }
    }
    return dp[m]
}
```

<p class="dsa-note">The follow-up asks for O(|s2|) memory: this is it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s1 "aab" (rows), s2 "axy" (columns), s3 "aaxaby" · approach 2 (T = true)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th></th><th>""</th><th>a</th><th>x</th><th>y</th></tr></thead><tbody><tr><td>""</td><td>T</td><td>T</td><td>·</td><td>·</td></tr><tr><td>a</td><td>T</td><td>T</td><td>T</td><td>·</td></tr><tr><td>a</td><td>T</td><td>·</td><td>T</td><td>·</td></tr><tr class="hit"><td>b</td><td>·</td><td>·</td><td>T</td><td>T ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(nm)</td><td>O(nm)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(nm)</td><td>O(nm)</td><td>Easy to trace</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One row</td><td>O(nm)</td><td>O(m)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Can a string be <b>merged</b> from two others in order → state (used of s1, used of s2).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Length mismatch → false · s1 or s2 empty → plain equality · shared letters in both.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/longest-common-subsequence/">#1143 Longest Common Subsequence</a> · <a href="/notes/dsa/string-dp/edit-distance/">#72 Edit Distance</a> · <a href="/notes/dsa/string-dp/distinct-subsequences/">#115 Distinct Subsequences</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[i][j] = (up && s1 char) || (left && s2 char) vs s3[i + j − 1].</p></div></div>
