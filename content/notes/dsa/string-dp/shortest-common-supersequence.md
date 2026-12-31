---
{
 "title": "Shortest Common Supersequence",
 "lc": 1092,
 "difficulty": "Hard",
 "tags": [
  "Two-string DP",
  "LCS reconstruction"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Two-String DP",
 "weight": 6,
 "technique": "Walk back the LCS table; shared letters once, others from each string",
 "description": "Return the shortest string that has both str1 and str2 as subsequences (any one if several).",
 "problem": [
  "Return the shortest string that has both str1 and str2 as subsequences (any one if several).",
  "Letters of the LCS can be shared; every other letter must appear separately. So the length is n + m − LCS. To build the string, walk back through the LCS table: a match emits the letter once; otherwise move toward the larger neighbour and emit the letter you step past."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 1000; lowercase letters."
 ],
 "example": "\"abac\", \"cab\" → \"cabac\"\n\"aaaaaaaa\", \"aaaaaaaa\" → \"aaaaaaaa\"",
 "exampleNote": "LCS \"ab\" has length 2, so 4 + 3 − 2 = 5.",
 "approachCount": 2,
 "best": {
  "time": "O(n · m)",
  "space": "O(n · m)"
 },
 "prev": {
  "title": "Distinct Subsequences",
  "url": "/notes/dsa/string-dp/distinct-subsequences/"
 },
 "next": {
  "title": "Word Break",
  "url": "/notes/dsa/string-dp/word-break/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memo returning the string" time="O(n · m · (n + m))" space="O(n · m · (n + m))" >}}
<p><b>Idea.</b> f(i, j) = shortest supersequence of a[i…] and b[j…]. Equal heads share; otherwise try each head first and keep the shorter.</p>

<ol><li>One side empty → the other's rest.</li><li>Equal → head + f(i + 1, j + 1).</li><li>Else shorter of a[i] + f(i + 1, j), b[j] + f(i, j + 1).</li></ol>

```swift
func shortestCommonSupersequence(_ str1: String,
                                 _ str2: String) -> String {
    let a = Array(str1), b = Array(str2)
    var memo: [Int: String] = [:]
    func f(_ i: Int, _ j: Int) -> String {
        if i == a.count { return String(b[j...]) }
        if j == b.count { return String(a[i...]) }
        if let v = memo[i * 1001 + j] { return v }
        let v: String
        if a[i] == b[j] {
            v = String(a[i]) + f(i + 1, j + 1)
        } else {
            let x = String(a[i]) + f(i + 1, j)
            let y = String(b[j]) + f(i, j + 1)
            v = x.count <= y.count ? x : y
        }
        memo[i * 1001 + j] = v
        return v
    }
    return f(0, 0)
}
```

<p class="dsa-note">Storing whole strings costs memory; fine for checking.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="LCS table, then walk back" time="O(n · m)" space="O(n · m)" >}}
<p><b>Idea.</b> build the LCS table; from (n, m) step diagonally on matches (emit once), else toward the larger of up/left (emit that string's letter). Add leftovers and reverse.</p>

<ol><li>LCS table.</li><li>Walk back emitting letters.</li><li>Append any remaining prefix; reverse.</li></ol>

```swift
func shortestCommonSupersequence(_ str1: String,
                                 _ str2: String) -> String {
    let a = Array(str1), b = Array(str2), n = a.count, m = b.count
    let row = [Int](repeating: 0, count: m + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    for i in 1...n {
        for j in 1...m {
            dp[i][j] = a[i - 1] == b[j - 1] ? dp[i - 1][j - 1] + 1
                : max(dp[i - 1][j], dp[i][j - 1])
        }
    }
    var out: [Character] = [], i = n, j = m
    while i > 0 && j > 0 {
        if a[i - 1] == b[j - 1] {
            out.append(a[i - 1]); i -= 1; j -= 1  // shared once
        } else if dp[i - 1][j] >= dp[i][j - 1] {
            out.append(a[i - 1]); i -= 1
        } else {
            out.append(b[j - 1]); j -= 1
        }
    }
    while i > 0 { out.append(a[i - 1]); i -= 1 }
    while j > 0 { out.append(b[j - 1]); j -= 1 }
    return String(out.reversed())
}
```

<p class="dsa-note">Each step emits exactly one character.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"abac", "cab" · approach 2 (walk back from (4, 3))</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>(i, j)</th><th>Step</th><th>Emit</th></tr></thead><tbody><tr><td>(4, 3)</td><td>c ≠ b; up (2) ≥ left (1)</td><td>c</td></tr><tr><td>(3, 3)</td><td>a ≠ b; left wins</td><td>b? no: up 1 &lt; left 2 → b</td></tr><tr><td>(3, 2)</td><td>a = a, diagonal</td><td>a</td></tr><tr><td>(2, 1)</td><td>b ≠ c; up 0 ≥ left 0</td><td>b</td></tr><tr><td>(1, 1)</td><td>a ≠ c; up 0 ≥ left 0</td><td>a</td></tr><tr class="hit"><td>(0, 1)</td><td>leftover b[0]</td><td>c → reverse "cabac" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo of strings</td><td>O(nm(n+m))</td><td>O(nm(n+m))</td><td>Checking only</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>LCS + walk back</td><td>O(nm)</td><td>O(nm)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest string <b>containing both</b> as subsequences → length n + m − LCS; rebuild by walking the LCS table.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One contains the other → the longer · no common letters → concatenation · identical strings.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/longest-common-subsequence/">#1143 Longest Common Subsequence</a> · <a href="/notes/dsa/string-dp/edit-distance/">#72 Edit Distance</a> · #583 Delete Operation for Two Strings</p></div><div class="tk hue-green"><span class="num">In one line</span><p>LCS table; walk back: match → once, else step to the larger neighbour; reverse.</p></div></div>
