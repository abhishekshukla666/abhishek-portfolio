---
{
 "title": "Longest Palindromic Substring",
 "lc": 5,
 "difficulty": "Medium",
 "tags": [
  "Expand from center",
  "DP"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Expand from center",
 "weight": 23,
 "technique": "Grow outward from each center",
 "description": "Return the longest substring of s that reads the same forwards and backwards.",
 "problem": [
  "Return the <b>longest substring</b> of s that reads the same forwards and backwards.",
  "Like ripples from a stone: start at a point and spread outward while both sides still match."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; digits and English letters."
 ],
 "example": "Input:  \"babad\" → \"bab\" (\"aba\" also ok)\nInput:  \"cbbd\"  → \"bb\"",
 "exampleNote": "Even-length palindromes like \"bb\" have a center between two letters.",
 "approachCount": 3,
 "best": {
  "time": "O(n²)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Backspace String Compare",
  "url": "/notes/dsa/two-pointers/backspace-string-compare/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every substring" time="O(n³)" space="O(n)" >}}
<p><b>Idea.</b> for every (i, j) longer than the best so far, check whether it's a palindrome.</p>

<ol><li>Two loops over i ≤ j.</li><li>Palindrome check with two pointers inward.</li></ol>

```swift
func longestPalindrome(_ s: String) -> String {
    let a = Array(s)
    var start = 0, len = 1
    for i in a.indices {
        for j in i..<a.count where j - i + 1 > len {
            if isPalindrome(a, i, j) { start = i; len = j - i + 1 }
        }
    }
    return String(a[start..<start + len])
}

private func isPalindrome(_ a: [Character],
                          _ i: Int, _ j: Int) -> Bool {
    var l = i, r = j
    while l < r {
        if a[l] != a[r] { return false }
        l += 1; r -= 1
    }
    return true
}
```

<p class="dsa-note">n² substrings × O(n) check.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="DP table of palindromes" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> s[i…j] is a palindrome if its ends match and the inside s[i+1…j−1] is one. Fill the table from short substrings to long (i from the end).</p>

<ol><li>dp[i][j] = a[i] == a[j] && (j − i &lt; 3 || dp[i+1][j−1]).</li><li>Track the longest true cell.</li></ol>

```swift
func longestPalindrome(_ s: String) -> String {
    let a = Array(s), n = a.count
    var dp = Array(repeating: [Bool](repeating: false, count: n),
                   count: n)
    var start = 0, len = 1
    for i in stride(from: n - 1, through: 0, by: -1) {
        for j in i..<n where a[i] == a[j] {
            if j - i < 3 || dp[i + 1][j - 1] {
                dp[i][j] = true
                if j - i + 1 > len { start = i; len = j - i + 1 }
            }
        }
    }
    return String(a[start..<start + len])
}
```

<p class="dsa-note">A million Bools at n = 1000.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Expand around each center" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> every palindrome has a center: a letter (odd length) or a gap (even length). From each of the 2n − 1 centers, expand while both sides match.</p>

<ol><li>For each c: expand(c, c) and expand(c, c + 1).</li><li>Expand while in bounds and letters match.</li><li>Keep the longest.</li></ol>

```swift
func longestPalindrome(_ s: String) -> String {
    let a = Array(s)
    var start = 0, len = 1
    func expand(_ l: Int, _ r: Int) {
        var l = l, r = r
        while l >= 0 && r < a.count && a[l] == a[r] {
            l -= 1; r += 1
        }
        if r - l - 1 > len { start = l + 1; len = r - l - 1 }
    }
    for c in a.indices {
        expand(c, c)      // odd length
        expand(c, c + 1)  // even length
    }
    return String(a[start..<start + len])
}
```

<p class="dsa-note">Same time as DP, no table.</p><p class="dsa-why"><b>Why r − l − 1?</b> The loop stops one step past the palindrome on both sides, so it spans l + 1 … r − 1. <b>Beyond:</b> Manacher's algorithm reuses mirrored expansions to reach O(n); worth naming, rarely expected in code.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"babad"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Center</th><th>Expands to</th><th>Length</th><th>Best</th></tr></thead><tbody><tr><td>0 (b)</td><td>b</td><td>1</td><td>b</td></tr><tr><td>gap 0–1</td><td>b ≠ a</td><td>0</td><td>b</td></tr><tr><td>1 (a)</td><td>bab</td><td>3</td><td>bab</td></tr><tr><td>2 (b)</td><td>aba</td><td>3</td><td>bab (not longer)</td></tr><tr class="hit"><td>3, 4</td><td>aba is the most</td><td>≤ 3</td><td>bab ✓</td></tr></tbody></table></div>

<p class="dsa-note">"aba" ties but doesn't replace "bab"; both are valid answers.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every substring</td><td>O(n³)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>DP table</td><td>O(n²)</td><td>O(n²)</td><td>DP practice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Expand around center</td><td>O(n²)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Palindromic <b>substrings</b> → expand around all 2n − 1 centers (odd and even).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · all letters equal · even-length answer ("cbbd") · the whole string is a palindrome.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#647 Palindromic Substrings · #516 Longest Palindromic Subsequence · <a href="/notes/dsa/string-matching/shortest-palindrome/">#214 Shortest Palindrome</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each center c: expand(c, c) and expand(c, c + 1) while ends match; length = r − l − 1. O(n²), O(1).</p></div></div>
