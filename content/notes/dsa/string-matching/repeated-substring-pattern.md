---
{
 "title": "Repeated Substring Pattern",
 "lc": 459,
 "difficulty": "Easy",
 "tags": [
  "KMP",
  "Prefix function",
  "String trick"
 ],
 "chapter": "String Matching",
 "chapterNum": "35",
 "chapterSlug": "string-matching",
 "hue": "blue",
 "subtopic": "",
 "weight": 1,
 "technique": "s is a repeat iff s occurs inside (s + s) minus its ends",
 "description": "Return true if s can be built by repeating one of its proper substrings several times.",
 "problem": [
  "Return true if s can be built by repeating one of its proper substrings several times.",
  "If s = t·t·…·t, then s + s contains s starting somewhere other than 0 or n, so s appears in (s + s) with the first and last characters removed. KMP gives another view: lps[n − 1] is the longest proper prefix that is also a suffix, and s is periodic exactly when the leftover n − lps divides n."
 ],
 "constraints": [
  "1 ≤ s.length ≤ 10⁴; lowercase letters."
 ],
 "example": "\"abab\" → true\n\"aba\" → false\n\"abcabcabcabc\" → true",
 "exampleNote": "Third: \"abc\" × 4 (also \"abcabc\" × 2).",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": null,
 "next": {
  "title": "Repeated String Match",
  "url": "/notes/dsa/string-matching/repeated-string-match/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every block length" time="O(n · d(n))" space="O(n)" >}}
<p><b>Idea.</b> a block length L must divide n; check whether the first L characters tile the string.</p>

<ol><li>For L in 1 … n / 2 with n % L == 0.</li><li>s[i] == s[i % L] for all i → true.</li></ol>

```swift
func repeatedSubstringPattern(_ s: String) -> Bool {
    let c = Array(s), n = c.count
    for L in stride(from: 1, through: n / 2, by: 1) where n % L == 0 {
        if c.indices.allSatisfy({ c[$0] == c[$0 % L] }) { return true }
    }
    return false
}
```

<p class="dsa-note">d(n) = number of divisors, small in practice.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Look for s inside (s + s)[1 ..< 2n − 1]" time="O(n) with KMP" space="O(n)" >}}
<p><b>Idea.</b> removing the first and last characters destroys the two trivial copies; any copy left means s is a rotation of itself, which happens only for repeats.</p>

<ol><li>t = (s + s) without its first and last character.</li><li>Return t contains s.</li></ol>

```swift
func repeatedSubstringPattern(_ s: String) -> Bool {
    let t = (s + s).dropFirst().dropLast()  // no trivial copies
    return t.contains(s)
}
```

<p class="dsa-note">contains may be quadratic in the worst case; KMP makes it linear.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Prefix function (KMP)" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> lps[i] = length of the longest proper prefix of s[0…i] that is also its suffix. With L = lps[n − 1] &gt; 0, the smallest period is n − L; s repeats iff it divides n.</p>

<ol><li>Build lps: on mismatch fall back k = lps[k − 1]; on match k += 1.</li><li>L = lps[n − 1].</li><li>L &gt; 0 && n % (n − L) == 0.</li></ol>

```swift
func prefixFunction(_ p: [Character]) -> [Int] {
    var lps = [Int](repeating: 0, count: p.count), k = 0
    for i in stride(from: 1, to: p.count, by: 1) {
        while k > 0 && p[i] != p[k] { k = lps[k - 1] }  // fall back
        if p[i] == p[k] { k += 1 }
        lps[i] = k
    }
    return lps
}

func repeatedSubstringPattern(_ s: String) -> Bool {
    let n = s.count, L = prefixFunction(Array(s)).last!
    return L > 0 && n % (n - L) == 0  // period n − L divides n
}
```

<p class="dsa-note">prefixFunction is reused by the rest of this topic.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"abcabcabcabc" · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>0–2</th><th>3</th><th>4</th><th>5</th><th>…</th><th>11</th></tr></thead><tbody><tr><td>s[i]</td><td>a b c</td><td>a</td><td>b</td><td>c</td><td>…</td><td>c</td></tr><tr class="hit"><td>lps[i]</td><td>0 0 0</td><td>1</td><td>2</td><td>3</td><td>…</td><td>9</td></tr></tbody></table></div>

<p class="dsa-note">L = 9, period 12 − 9 = 3, and 12 % 3 == 0 → true ✓.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Block lengths</td><td>O(n·d(n))</td><td>O(n)</td><td>Direct check</td></tr><tr><td><span class="dsa-dot hue-amber"></span>(s + s) trick</td><td>O(n)</td><td>O(n)</td><td>Shortest code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix function</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Is a string <b>periodic</b> → s in (s + s)[1…−1], or period n − lps[n − 1] divides n.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single character → false · all same letters → true · "aba" (border but not a repeat).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-matching/repeated-string-match/">#686 Repeated String Match</a> · <a href="/notes/dsa/string-matching/longest-happy-prefix/">#1392 Longest Happy Prefix</a> · <a href="/notes/dsa/arrays-and-strings-basics/find-the-index-of-the-first-occurrence-in-a-string/">#28 Find the Index of the First Occurrence</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>L = lps.last; L &gt; 0 && n % (n − L) == 0.</p></div></div>
