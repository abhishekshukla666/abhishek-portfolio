---
{
 "title": "Longest Happy Prefix",
 "lc": 1392,
 "difficulty": "Hard",
 "tags": [
  "KMP",
  "Rolling hash"
 ],
 "chapter": "String Matching",
 "chapterNum": "35",
 "chapterSlug": "string-matching",
 "hue": "blue",
 "subtopic": "",
 "weight": 5,
 "technique": "Answer = s[..< lps[n − 1]]",
 "description": "A happy prefix is a non-empty prefix that is also a suffix, excluding s itself. Return the longest one, or \"\".",
 "problem": [
  "A happy prefix is a non-empty prefix that is also a suffix, excluding s itself. Return the longest one, or \"\".",
  "That's exactly what the prefix function's last value measures: lps[n − 1] is the length of the longest proper prefix of s that is also a suffix. Rolling hashes can find it too, by comparing the hash of each prefix with the hash of the suffix of the same length."
 ],
 "constraints": [
  "1 ≤ s.length ≤ 10⁵; lowercase letters."
 ],
 "example": "\"level\" → \"l\"\n\"ababab\" → \"abab\"",
 "exampleNote": "Prefix and suffix may overlap: \"abab\" is both.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Shortest Palindrome",
  "url": "/notes/dsa/string-matching/shortest-palindrome/"
 },
 "next": {
  "title": "Longest Duplicate Substring",
  "url": "/notes/dsa/string-matching/longest-duplicate-substring/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare each prefix with the suffix" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> try lengths from n − 1 down; the first match is the longest.</p>

<ol><li>For L = n − 1 … 1.</li><li>s[..&lt;L] == s[n − L…] → return it.</li><li>Else "".</li></ol>

```swift
func longestPrefix(_ s: String) -> String {
    let c = Array(s), n = c.count
    for L in stride(from: n - 1, through: 1, by: -1)
        where c[0..<L].elementsEqual(c[(n - L)...]) {
        return String(c[0..<L])
    }
    return ""
}
```

<p class="dsa-note">Worst case on "aaaa…ab".</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Rolling hash from both ends" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> extend the prefix hash forward and the suffix hash backward together; equal hashes for length L are a candidate (verify to be exact).</p>

<ol><li>pre = pre · B + s[i]; suf = suf + s[n − 1 − i] · Bⁱ.</li><li>Equal and verified → best = i + 1.</li><li>Return s[..&lt;best].</li></ol>

```swift
func longestPrefix(_ s: String) -> String {
    let c = Array(s.utf8), n = c.count, mod = 1_000_000_007, base = 131
    var pre = 0, suf = 0, pw = 1, best = 0
    for i in 0..<(n - 1) {
        pre = (pre * base + Int(c[i])) % mod
        suf = (suf + Int(c[n - 1 - i]) * pw) % mod
        pw = pw * base % mod
        let L = i + 1
        if pre == suf && c[0..<L].elementsEqual(c[(n - L)...]) {
            best = L
        }
    }
    return String(decoding: c[0..<best], as: UTF8.self)
}
```

<p class="dsa-note">Verification only runs on hash matches.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Prefix function" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> build lps for the whole string; its last value is the length of the longest border.</p>

<ol><li>lps = prefixFunction(s).</li><li>Return the first lps[n − 1] characters.</li></ol>

```swift
func longestPrefix(_ s: String) -> String {
    let c = Array(s)
    let k = prefixFunction(c).last!  // from #459
    return String(c[0..<k])
}
```

<p class="dsa-note">Shortest correct solution.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"ababab" · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead><tbody><tr><td>s[i]</td><td>a</td><td>b</td><td>a</td><td>b</td><td>a</td><td>b</td></tr><tr class="hit"><td>lps[i]</td><td>0</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td></tr></tbody></table></div>

<p class="dsa-note">lps[5] = 4 → "abab" ✓.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Compare lengths</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Rolling hash</td><td>O(n)</td><td>O(1)</td><td>Alternative</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix function</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest string that is <b>both prefix and suffix</b> → the last value of the prefix function.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No border → "" · all same letter → n − 1 letters · single character → "".</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-matching/repeated-substring-pattern/">#459 Repeated Substring Pattern</a> · <a href="/notes/dsa/string-matching/shortest-palindrome/">#214 Shortest Palindrome</a> · <a href="/notes/dsa/arrays-and-strings-basics/find-the-index-of-the-first-occurrence-in-a-string/">#28 Find the Index of the First Occurrence</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>s[..&lt; prefixFunction(s).last].</p></div></div>
