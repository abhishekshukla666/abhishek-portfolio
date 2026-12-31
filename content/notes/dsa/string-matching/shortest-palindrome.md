---
{
 "title": "Shortest Palindrome",
 "lc": 214,
 "difficulty": "Hard",
 "tags": [
  "KMP",
  "Rolling hash",
  "Palindromes"
 ],
 "chapter": "String Matching",
 "chapterNum": "35",
 "chapterSlug": "string-matching",
 "hue": "blue",
 "subtopic": "",
 "weight": 4,
 "technique": "Longest palindromic prefix = lps of s + \"#\" + reverse(s)",
 "description": "Add characters only in front of s to make it a palindrome. Return the shortest such palindrome.",
 "problem": [
  "Add characters only in front of s to make it a palindrome. Return the shortest such palindrome.",
  "Keep the longest prefix of s that is already a palindrome; the rest, reversed, goes in front. A prefix of s is a palindrome when it equals a suffix of reverse(s). So the answer comes from the longest border of s + \"#\" + reverse(s), which the prefix function computes in O(n). The # stops a border from crossing the middle."
 ],
 "constraints": [
  "0 ≤ s.length ≤ 5 · 10⁴; lowercase letters."
 ],
 "example": "\"aacecaaa\" → \"aaacecaaa\"\n\"abcd\" → \"dcbabcd\"",
 "exampleNote": "First: \"aacecaa\" is already a palindrome; add one \"a\".",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Number of Distinct Substrings in a String",
  "url": "/notes/dsa/string-matching/number-of-distinct-substrings-in-a-string/"
 },
 "next": {
  "title": "Longest Happy Prefix",
  "url": "/notes/dsa/string-matching/longest-happy-prefix/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Test prefixes from longest" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> find the longest k with s[0..&lt;k] a palindrome by direct checking.</p>

<ol><li>For k = n down to 0: is s[..&lt;k] a palindrome?</li><li>Answer = reverse(s[k…]) + s.</li></ol>

```swift
func shortestPalindrome(_ s: String) -> String {
    let c = Array(s)
    func isPal(_ k: Int) -> Bool {  // is c[0..<k] a palindrome?
        var i = 0, j = k - 1
        while i < j {
            if c[i] != c[j] { return false }
            i += 1; j -= 1
        }
        return true
    }
    var k = c.count
    while !isPal(k) { k -= 1 }
    return String(c[k...].reversed()) + s
}
```

<p class="dsa-note">Quadratic on "aaaa…ab".</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Rolling hash of prefix and its reverse" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> grow the prefix one character at a time, keeping its forward hash and the hash of its reversal. Equal hashes (verified) mark a palindromic prefix.</p>

<ol><li>fwd = fwd · B + c; bwd = bwd + c · Bⁱ.</li><li>fwd == bwd → candidate; verify.</li><li>Keep the longest.</li></ol>

```swift
func shortestPalindrome(_ s: String) -> String {
    let c = Array(s.utf8), mod = 1_000_000_007, base = 131
    var fwd = 0, bwd = 0, pw = 1, best = 0
    for i in c.indices {
        let x = Int(c[i])
        fwd = (fwd * base + x) % mod  // hash of c[0...i]
        bwd = (bwd + x * pw) % mod  // hash of its reverse
        pw = pw * base % mod
        if fwd == bwd && c[0...i].elementsEqual(c[0...i].reversed()) {
            best = i + 1
        }
    }
    let tail = c[best...].reversed().map { Character(UnicodeScalar($0)) }
    return String(tail) + s
}
```

<p class="dsa-note">Verification keeps it exact; on random text it rarely runs.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Prefix function of s + # + reverse(s)" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the last lps value of t = s + "#" + reverse(s) is the longest prefix of s that equals a suffix of reverse(s), i.e. the longest palindromic prefix.</p>

<ol><li>t = s + "#" + reverse(s).</li><li>k = prefixFunction(t).last.</li><li>Answer = reverse(s[k…]) + s.</li></ol>

```swift
func shortestPalindrome(_ s: String) -> String {
    let c = Array(s)
    if c.isEmpty { return s }
    let t = c + ["#"] + c.reversed()
    let k = prefixFunction(t).last!  // from #459
    return String(c[k...].reversed()) + s
}
```

<p class="dsa-note">The separator keeps k ≤ n.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"aacecaaa" · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Value</th></tr></thead><tbody><tr><td>t</td><td>aacecaaa # aaacecaa</td></tr><tr><td>lps tail</td><td>… 3 4 5 6 7</td></tr><tr><td>k</td><td>7 → "aacecaa" is a palindrome</td></tr><tr class="hit"><td>add</td><td>reverse("a") + s = "aaacecaaa" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Test prefixes</td><td>O(n²)</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Rolling hash</td><td>O(n)</td><td>O(n)</td><td>No KMP needed</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix function</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest <b>palindromic prefix</b> → border of s + "#" + reverse(s).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty → "" · already a palindrome → s · no repeated letters → reverse(s[1…]) + s.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/longest-palindromic-substring/">#5 Longest Palindromic Substring</a> · <a href="/notes/dsa/string-matching/longest-happy-prefix/">#1392 Longest Happy Prefix</a> · <a href="/notes/dsa/tries/palindrome-pairs/">#336 Palindrome Pairs</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>k = lps(s + # + rev s).last; return rev(s[k…]) + s.</p></div></div>
