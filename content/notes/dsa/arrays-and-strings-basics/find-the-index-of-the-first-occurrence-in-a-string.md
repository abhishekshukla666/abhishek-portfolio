---
{
 "title": "Find the Index of the First Occurrence in a String",
 "lc": 28,
 "difficulty": "Easy",
 "tags": [
  "KMP",
  "Rabin–Karp"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Traversal and counting",
 "weight": 4,
 "technique": "KMP prefix table",
 "description": "Return the index where needle first appears in haystack, or −1 if it doesn't.",
 "problem": [
  "Return the index where <code>needle</code> first appears in <code>haystack</code>, or −1 if it doesn't.",
  "Like finding a phrase in a book: you could restart at every position, or be clever and use what you've already read to skip ahead."
 ],
 "constraints": [
  "1 ≤ |haystack|, |needle| ≤ 10⁴; lowercase letters."
 ],
 "example": "Input:  haystack = \"sadbutsad\", needle = \"sad\"\nOutput: 0\n\nInput:  haystack = \"leetcode\", needle = \"leeto\"\nOutput: -1",
 "exampleNote": "\"sad\" appears at 0 and 6; the first is returned.",
 "approachCount": 3,
 "best": {
  "time": "O(n + m)",
  "space": "O(m)"
 },
 "prev": {
  "title": "Longest Common Prefix",
  "url": "/notes/dsa/arrays-and-strings-basics/longest-common-prefix/"
 },
 "next": {
  "title": "Third Maximum Number",
  "url": "/notes/dsa/arrays-and-strings-basics/third-maximum-number/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every start" time="O(n·m)" space="O(n + m)" >}}
<p><b>Idea.</b> at each start i, compare needle character by character; stop at the first mismatch.</p>

<ol><li>For i in 0…n − m.</li><li>Match all m characters → return i.</li></ol>

```swift
func strStr(_ haystack: String, _ needle: String) -> Int {
    let h = Array(haystack.utf8), n = Array(needle.utf8)
    guard n.count <= h.count else { return -1 }
    for i in 0...(h.count - n.count) {
        var j = 0
        while j < n.count && h[i + j] == n[j] { j += 1 }
        if j == n.count { return i }
    }
    return -1
}
```

<p class="dsa-note">Fine for these limits; bad for "aaaa…ab" patterns.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Rabin–Karp rolling hash" time="O(n + m) avg" space="O(n + m)" >}}
<p><b>Idea.</b> hash the needle and each window of the same length. Sliding the window updates the hash in O(1). Only compare characters when the hashes match.</p>

<ol><li>Hash needle and the first window.</li><li>Equal hashes → confirm character by character.</li><li>Roll: drop the left byte, add the next.</li></ol>

```swift
func strStr(_ haystack: String, _ needle: String) -> Int {
    let h = Array(haystack.utf8), p = Array(needle.utf8)
    let m = p.count
    guard m <= h.count else { return -1 }
    let base = 256, mod = 1_000_000_007
    var high = 1  // base^(m - 1) % mod
    for _ in 1..<m { high = high * base % mod }
    var hp = 0, hw = 0
    for i in 0..<m {
        hp = (hp * base + Int(p[i])) % mod
        hw = (hw * base + Int(h[i])) % mod
    }
    for i in 0...(h.count - m) {
        if hp == hw && h[i..<(i + m)].elementsEqual(p) {
            return i
        }
        if i + m < h.count {  // roll the window right
            hw = (hw - Int(h[i]) * high % mod + mod) % mod
            hw = (hw * base + Int(h[i + m])) % mod
        }
    }
    return -1
}
```

<p class="dsa-note">Worst case O(n·m) with many hash collisions.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="KMP" time="O(n + m)" space="O(m)" >}}
<p><b>Idea.</b> <code>lps[i]</code> = length of the longest proper prefix of the needle that is also a suffix of <code>needle[0...i]</code>. On a mismatch, jump back to <code>lps[j - 1]</code> instead of restarting: the text is never re-read.</p>

<ol><li>Build <code>lps</code> in O(m).</li><li>Scan the haystack; mismatch → <code>j = lps[j - 1]</code>.</li><li><code>j == m</code> → return <code>i - m + 1</code>.</li></ol>

```swift
func strStr(_ haystack: String, _ needle: String) -> Int {
    let text = Array(haystack.utf8), pat = Array(needle.utf8)
    var lps = [Int](repeating: 0, count: pat.count)
    var k = 0
    for i in pat.indices.dropFirst() {
        while k > 0 && pat[i] != pat[k] { k = lps[k - 1] }
        if pat[i] == pat[k] { k += 1 }
        lps[i] = k
    }
    var j = 0
    for (i, ch) in text.enumerated() {
        while j > 0 && ch != pat[j] { j = lps[j - 1] }
        if ch == pat[j] { j += 1 }
        if j == pat.count { return i - j + 1 }
    }
    return -1
}
```

<p class="dsa-note">Guaranteed linear.</p><p class="dsa-why"><b>In production:</b> <code>haystack.range(of: needle)</code> (Foundation) or <code>firstRange(of:)</code> (Swift 5.7+). Convert the String.Index to an offset with <code>haystack.distance(from:to:)</code>.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">needle = <code>"aabaaac"</code> · searching "aabaaabaaac" then finds it at index 4</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>pat[i]</th><th>k before</th><th>lps[i]</th></tr></thead><tbody><tr><td>1</td><td>a</td><td>0</td><td>1</td></tr><tr><td>2</td><td>b</td><td>1</td><td>0 (fall back to 0)</td></tr><tr><td>3</td><td>a</td><td>0</td><td>1</td></tr><tr><td>4</td><td>a</td><td>1</td><td>2</td></tr><tr><td>5</td><td>a</td><td>2</td><td>2 (fall back, then extend)</td></tr><tr class="hit"><td>6</td><td>c</td><td>2</td><td>0 → lps = [0,1,0,1,2,2,0] ✓</td></tr></tbody></table></div>

<p class="dsa-note">During the search, a mismatch on 'c' after "aabaaa" jumps j back to lps[5] = 2 instead of restarting.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n·m)</td><td>O(n + m)</td><td>Fine for small inputs</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Rabin–Karp</td><td>O(n + m) average</td><td>O(n + m)</td><td>Many patterns, or 2D search</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>KMP</td><td>O(n + m)</td><td>O(m)</td><td>Guaranteed linear</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Find a pattern in a text with a <b>guaranteed bound</b> → KMP. Many patterns of one length, or substrings to compare by hash → rolling hash.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Needle longer than haystack → −1 · needle at the very end · repeated prefixes ("aaaa") are KMP's best showcase · the hash subtraction needs <code>+ mod</code> to stay non-negative.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/rotate-string/">#796 Rotate String</a> · <a href="/notes/dsa/string-matching/repeated-substring-pattern/">#459 Repeated Substring Pattern</a> · <a href="/notes/dsa/string-matching/shortest-palindrome/">#214 Shortest Palindrome</a> · <a href="/notes/dsa/string-matching/longest-happy-prefix/">#1392 Longest Happy Prefix</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>KMP: lps[i] = longest prefix that is also a suffix of pat[0…i]. On mismatch j = lps[j − 1]; at j == m return i − m + 1. O(n + m).</p></div></div>
