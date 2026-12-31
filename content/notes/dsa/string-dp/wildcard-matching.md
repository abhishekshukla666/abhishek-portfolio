---
{
 "title": "Wildcard Matching",
 "lc": 44,
 "difficulty": "Hard",
 "tags": [
  "Pattern DP",
  "Greedy backtracking"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Pattern matching DP",
 "weight": 9,
 "technique": "'*' = match empty (left) or one more char (up)",
 "description": "Pattern p uses '?' (any single character) and '*' (any sequence, including empty). Return true if p matches all of s.",
 "problem": [
  "Pattern p uses '?' (any single character) and '*' (any sequence, including empty). Return true if p matches all of s.",
  "dp[i][j] = s[..i] matches p[..j]. A letter or '?' must match s's last char: take the diagonal. A '*' either matches nothing (dp[i][j − 1]) or swallows one more character of s (dp[i − 1][j]). A greedy scan remembering the last '*' also works in O(1) space."
 ],
 "constraints": [
  "0 ≤ |s|, |p| ≤ 2000; s lowercase; p lowercase, '?' or '*'."
 ],
 "example": "\"aa\", \"a\" → false\n\"aa\", \"*\" → true\n\"cb\", \"?a\" → false\n\"adceb\", \"*a*b\" → true",
 "exampleNote": "The match must cover all of s.",
 "approachCount": 3,
 "best": {
  "time": "O(n · m) worst",
  "space": "O(1)"
 },
 "prev": {
  "title": "Word Break II",
  "url": "/notes/dsa/string-dp/word-break-ii/"
 },
 "next": {
  "title": "Regular Expression Matching",
  "url": "/notes/dsa/string-dp/regular-expression-matching/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> f(i, j) = s[i…] matches p[j…]. '*': skip it, or consume s[i] and stay on the star.</p>

<ol><li>j == m → i == n.</li><li>'*' → f(i, j + 1) || (i &lt; n && f(i + 1, j)).</li><li>Else chars match and f(i + 1, j + 1).</li></ol>

```swift
func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p)
    var memo: [Int: Bool] = [:]
    func f(_ i: Int, _ j: Int) -> Bool {
        if j == b.count { return i == a.count }
        if let v = memo[i * 2001 + j] { return v }
        let v: Bool
        if b[j] == "*" {
            v = f(i, j + 1) || (i < a.count && f(i + 1, j))
        } else {
            v = i < a.count && (b[j] == "?" || b[j] == a[i])
                && f(i + 1, j + 1)
        }
        memo[i * 2001 + j] = v
        return v
    }
    return f(0, 0)
}
```

<p class="dsa-note">Two choices per star; memo keeps it polynomial.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Bottom-up table" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> dp[0][j] is true only while p[..j] is all stars. Fill row by row.</p>

<ol><li>'*': dp[i][j] = dp[i][j − 1] || dp[i − 1][j].</li><li>Else dp[i − 1][j − 1] && chars match.</li><li>Return dp[n][m].</li></ol>

```swift
func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p), n = a.count, m = b.count
    let row = [Bool](repeating: false, count: m + 1)
    var dp = [[Bool]](repeating: row, count: n + 1)
    dp[0][0] = true
    for j in stride(from: 1, through: m, by: 1) {
        dp[0][j] = dp[0][j - 1] && b[j - 1] == "*"
    }
    for i in stride(from: 1, through: n, by: 1) {
        for j in stride(from: 1, through: m, by: 1) {
            if b[j - 1] == "*" {
                dp[i][j] = dp[i][j - 1] || dp[i - 1][j]  // empty / one more
            } else {
                dp[i][j] = dp[i - 1][j - 1]
                    && (b[j - 1] == "?" || b[j - 1] == a[i - 1])
            }
        }
    }
    return dp[n][m]
}
```

<p class="dsa-note">Rolls to one row like LCS.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Greedy with the last star" time="O(n · m) worst" space="O(1)" >}}
<p><b>Idea.</b> match greedily. On a '*', remember where it is and where s was. On a mismatch, go back to just after that star and let it swallow one more character.</p>

<ol><li>Match or '?' → advance both.</li><li>'*' → star = j, mark = i, j += 1.</li><li>Mismatch with a star → j = star + 1, mark += 1, i = mark.</li><li>Finally skip trailing stars.</li></ol>

```swift
func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p)
    var i = 0, j = 0, star = -1, mark = 0
    while i < a.count {
        if j < b.count && (b[j] == "?" || b[j] == a[i]) {
            i += 1; j += 1
        } else if j < b.count && b[j] == "*" {
            star = j; mark = i; j += 1  // star matches empty first
        } else if star >= 0 {
            j = star + 1; mark += 1; i = mark  // star takes one more
        } else {
            return false
        }
    }
    while j < b.count && b[j] == "*" { j += 1 }
    return j == b.count
}
```

<p class="dsa-note">Only the last star matters: an earlier one can't do better.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"adceb", "*a*b" · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>j</th><th>Event</th><th>star, mark</th></tr></thead><tbody><tr><td>0</td><td>0</td><td>'*' saved</td><td>0, 0</td></tr><tr><td>0</td><td>1</td><td>a = a</td><td>0, 0</td></tr><tr><td>1</td><td>2</td><td>'*' saved</td><td>2, 1</td></tr><tr><td>1</td><td>3</td><td>d ≠ b → star takes d</td><td>2, 2</td></tr><tr><td>2, 3</td><td>3</td><td>c, e ≠ b → star takes them</td><td>2, 4</td></tr><tr class="hit"><td>4</td><td>3</td><td>b = b → i 5, j 4 = end</td><td>true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(nm)</td><td>O(nm)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(nm)</td><td>O(nm)</td><td>Safe default</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Greedy last star</td><td>O(nm) worst</td><td>O(1)</td><td>Fast in practice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Match with <b>? and *</b> (any sequence) → dp: star = left (empty) or up (one more char).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty s with p = "***" → true · empty p → s empty · consecutive stars.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/regular-expression-matching/">#10 Regular Expression Matching</a> · <a href="/notes/dsa/string-dp/edit-distance/">#72 Edit Distance</a> · #1023 Camelcase Matching</p></div><div class="tk hue-green"><span class="num">In one line</span><p>'*': dp[i][j − 1] || dp[i − 1][j]; else diag && match.</p></div></div>
