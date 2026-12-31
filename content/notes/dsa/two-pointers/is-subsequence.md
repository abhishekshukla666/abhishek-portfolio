---
{
 "title": "Is Subsequence",
 "lc": 392,
 "difficulty": "Easy",
 "tags": [
  "Two pointers",
  "Greedy"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Two sequences (parallel pointers)",
 "weight": 20,
 "technique": "Greedy two pointers",
 "description": "Return true if s can be formed by deleting some characters from t without reordering the rest.",
 "problem": [
  "Return <code>true</code> if <code>s</code> can be formed by <b>deleting some characters</b> from <code>t</code> without reordering the rest.",
  "Like checking a shopping list against a shelf you walk past once: tick off the next item whenever you see it, and never walk back."
 ],
 "constraints": [
  "0 ≤ |s| ≤ 100, 0 ≤ |t| ≤ 10⁴; lowercase letters.",
  "Follow-up: many s strings (up to 10⁹) against the same t."
 ],
 "example": "Input:  s = \"abc\", t = \"ahbgdc\"\nOutput: true\n\nInput:  s = \"axc\", t = \"ahbgdc\"\nOutput: false",
 "exampleNote": "a…b…c appear in t in that order; x never appears.",
 "approachCount": 3,
 "best": {
  "time": "O(m log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Merge Strings Alternately",
  "url": "/notes/dsa/two-pointers/merge-strings-alternately/"
 },
 "next": {
  "title": "Valid Word Abbreviation",
  "url": "/notes/dsa/two-pointers/valid-word-abbreviation/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Treat it as LCS" time="O(m·n)" space="O(m·n)" >}}
<p><b>Idea.</b> s is a subsequence of t exactly when the longest common subsequence of the two has length |s|.</p>

<ol><li>Fill the LCS table.</li><li><code>dp[m][n] == m</code> → true.</li></ol>

```swift
func isSubsequence(_ s: String, _ t: String) -> Bool {
    let a = Array(s), b = Array(t)
    let row = [Int](repeating: 0, count: b.count + 1)
    var dp = [[Int]](repeating: row, count: a.count + 1)
    for i in 0..<a.count {
        for j in 0..<b.count {
            dp[i + 1][j + 1] = a[i] == b[j]
                ? dp[i][j] + 1
                : max(dp[i][j + 1], dp[i + 1][j])
        }
    }
    return dp[a.count][b.count] == a.count
}
```

<p class="dsa-note">Correct, but solves a harder problem than asked.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal (one query)" hue="green" title="Greedy two pointers" time="O(n)" space="O(m)" >}}
<p><b>Idea.</b> walk through t once. Whenever the current t character equals the next needed s character, move the s pointer forward. Matching as early as possible never hurts.</p>

<ol><li><code>i = 0</code> (next char of s).</li><li>For each ch in t: equal to <code>a[i]</code> → i += 1.</li><li>Return <code>i == a.count</code>.</li></ol>

```swift
func isSubsequence(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8)
    var i = 0
    for ch in t.utf8 where i < a.count && ch == a[i] {
        i += 1
    }
    return i == a.count
}
```

<p class="dsa-note">O(m) only for the byte copy of s.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal (many queries)" hue="green" title="Index lists + binary search" time="O(m log n)" space="O(n)" >}}
<p><b>Idea.</b> for the follow-up, preprocess t once: for each character, the sorted list of positions where it appears. Each query then jumps to the first position after the previous match with a binary search.</p>

<ol><li>Build <code>positions[ch]</code> once: O(n).</li><li>For each ch of s: first position &gt; prev.</li><li>None → false.</li></ol>

```swift
final class SubsequenceChecker {
    private var positions: [UInt8: [Int]] = [:]

    init(_ t: String) {
        for (j, ch) in t.utf8.enumerated() {
            positions[ch, default: []].append(j)
        }
    }

    func check(_ s: String) -> Bool {
        var prev = -1
        for ch in s.utf8 {
            guard let list = positions[ch] else { return false }
            var lo = 0, hi = list.count  // first index > prev
            while lo < hi {
                let mid = (lo + hi) / 2
                if list[mid] <= prev { lo = mid + 1 } else { hi = mid }
            }
            if lo == list.count { return false }
            prev = list[lo]
        }
        return true
    }
}
```

<p class="dsa-note">Per query: O(m log n) instead of O(n).</p><p class="dsa-why"><b>Why is greedy safe?</b> Matching an s character at the earliest possible spot in t leaves the most of t for the remaining characters. A later match can never do better.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"abc"</code>, t = <code>"ahbgdc"</code> · greedy two pointers</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>j</th><th>t[j]</th><th>Needed s[i]</th><th>Match?</th><th>i after</th></tr></thead><tbody><tr><td>0</td><td>a</td><td>a</td><td>yes</td><td>1</td></tr><tr><td>1</td><td>h</td><td>b</td><td>no</td><td>1</td></tr><tr><td>2</td><td>b</td><td>b</td><td>yes</td><td>2</td></tr><tr><td>3</td><td>g</td><td>c</td><td>no</td><td>2</td></tr><tr><td>4</td><td>d</td><td>c</td><td>no</td><td>2</td></tr><tr class="hit"><td>5</td><td>c</td><td>c</td><td>yes</td><td>3 = |s| → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">i only moves forward, so t is read exactly once.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>LCS table</td><td>O(m·n)</td><td>O(m·n)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-green"></span>Greedy two pointers</td><td>O(n)</td><td>O(m)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Index lists + binary search</td><td>O(n) + O(m log n) per query</td><td>O(n)</td><td>The follow-up: many s strings</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Characters in the same order, not necessarily adjacent" → <b>greedy two pointers</b>. Many queries on one text → <b>preprocess positions + binary search</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty s → true · |s| &gt; |t| → false · repeated characters ("aaa" in "aa") · a character missing from t entirely.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/number-of-matching-subsequences/">#792 Number of Matching Subsequences</a> · <a href="/notes/dsa/string-dp/longest-common-subsequence/">#1143 Longest Common Subsequence</a> · #524 Longest Word in Dictionary through Deleting</p></div><div class="tk hue-green"><span class="num">In one line</span><p>One pass over t; advance i when t's char equals s[i]; answer is i == |s|. For many queries, store each char's positions and binary-search the next one.</p></div></div>
