---
{
 "title": "Regular Expression Matching",
 "lc": 10,
 "difficulty": "Hard",
 "tags": [
  "Pattern DP",
  "Recursion"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Pattern matching DP",
 "weight": 10,
 "technique": "x* = skip the pair, or match one x and stay on the pair",
 "description": "Pattern p uses '.' (any single character) and '*' (zero or more of the element before it). Return true if p matches all of s.",
 "problem": [
  "Pattern p uses '.' (any single character) and '*' (zero or more of the element before it). Return true if p matches all of s.",
  "Unlike wildcard, '*' belongs to the character before it. Look at p[j] together with p[j + 1]: if a star follows, either use zero copies (skip both, j + 2) or, if s[i] matches p[j], consume one character and keep the same pair. Otherwise match one character and move both."
 ],
 "constraints": [
  "1 ≤ |s| ≤ 20; 1 ≤ |p| ≤ 20; every '*' follows a valid character."
 ],
 "example": "\"aa\", \"a\" → false\n\"aa\", \"a*\" → true\n\"ab\", \".*\" → true\n\"aab\", \"c*a*b\" → true",
 "exampleNote": "Last: c* matches zero c's, a* matches \"aa\".",
 "approachCount": 3,
 "best": {
  "time": "O(n · m)",
  "space": "O(n · m)"
 },
 "prev": {
  "title": "Wildcard Matching",
  "url": "/notes/dsa/string-dp/wildcard-matching/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Plain recursion" time="exponential" space="O(n + m) stack" >}}
<p><b>Idea.</b> first = does s[i] match p[j]? With a star next: skip the pair, or (first) consume s[i] and stay.</p>

<ol><li>j == m → i == n.</li><li>Star next: f(i, j + 2) || (first && f(i + 1, j)).</li><li>Else first && f(i + 1, j + 1).</li></ol>

```swift
func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p)
    func f(_ i: Int, _ j: Int) -> Bool {
        if j == b.count { return i == a.count }
        let first = i < a.count && (b[j] == "." || b[j] == a[i])
        if j + 1 < b.count && b[j + 1] == "*" {
            return f(i, j + 2) || (first && f(i + 1, j))  // 0 or 1+
        }
        return first && f(i + 1, j + 1)
    }
    return f(0, 0)
}
```

<p class="dsa-note">Fine at length 20 but not in general.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Memoised recursion" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> the same function only ever sees (n + 1)(m + 1) distinct arguments: cache them.</p>

<ol><li>memo[i][j] as Bool?.</li><li>Same three cases.</li></ol>

```swift
func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p)
    let row = [Bool?](repeating: nil, count: b.count + 1)
    var memo = [[Bool?]](repeating: row, count: a.count + 1)
    func f(_ i: Int, _ j: Int) -> Bool {
        if j == b.count { return i == a.count }
        if let v = memo[i][j] { return v }
        let first = i < a.count && (b[j] == "." || b[j] == a[i])
        let v = j + 1 < b.count && b[j + 1] == "*"
            ? f(i, j + 2) || (first && f(i + 1, j))
            : first && f(i + 1, j + 1)
        memo[i][j] = v
        return v
    }
    return f(0, 0)
}
```

<p class="dsa-note">Top-down is the clearest correct version.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bottom-up from the ends" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> dp[i][j] = s[i…] matches p[j…]. Fill i from n down to 0 and j from m − 1 down, so every referenced cell is ready.</p>

<ol><li>dp[n][m] = true.</li><li>Same transition as the recursion.</li><li>Return dp[0][0].</li></ol>

```swift
func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p), n = a.count, m = b.count
    let row = [Bool](repeating: false, count: m + 2)
    var dp = [[Bool]](repeating: row, count: n + 2)
    dp[n][m] = true  // both empty
    for i in stride(from: n, through: 0, by: -1) {
        for j in stride(from: m - 1, through: 0, by: -1) {
            let first = i < n && (b[j] == "." || b[j] == a[i])
            if j + 1 < m && b[j + 1] == "*" {
                dp[i][j] = dp[i][j + 2] || (first && dp[i + 1][j])
            } else {
                dp[i][j] = first && dp[i + 1][j + 1]
            }
        }
    }
    return dp[0][0]
}
```

<p class="dsa-note">Row i = n matters: patterns like a*b* match the empty suffix.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"aab", "c*a*b" · approach 2 (call path that succeeds)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Pattern part</th><th>Choice</th></tr></thead><tbody><tr><td>f(0, 0)</td><td>c*</td><td>c ≠ a → zero c's → f(0, 2)</td></tr><tr><td>f(0, 2)</td><td>a*</td><td>a matches → f(1, 2)</td></tr><tr><td>f(1, 2)</td><td>a*</td><td>a matches → f(2, 2)</td></tr><tr><td>f(2, 2)</td><td>a*</td><td>b ≠ a → zero more → f(2, 4)</td></tr><tr><td>f(2, 4)</td><td>b</td><td>b = b → f(3, 5)</td></tr><tr class="hit"><td>f(3, 5)</td><td>end</td><td>i == 3 == n → true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>exponential</td><td>O(n + m)</td><td>Shows the cases</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Memo</td><td>O(nm)</td><td>O(nm)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Table</td><td>O(nm)</td><td>O(nm)</td><td>No recursion</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Match with <b>. and x*</b> (star repeats the previous element) → look at pairs: skip x*, or eat one char and stay.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty s with "a*b*" → true · ".*" matches anything · star at index 1 only after a char.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/wildcard-matching/">#44 Wildcard Matching</a> · <a href="/notes/dsa/string-dp/edit-distance/">#72 Edit Distance</a> · <a href="/notes/dsa/string-dp/longest-common-subsequence/">#1143 Longest Common Subsequence</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>star next: f(i, j + 2) || (first && f(i + 1, j)); else first && f(i + 1, j + 1).</p></div></div>
