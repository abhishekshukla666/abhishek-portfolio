---
{
 "title": "Repeated String Match",
 "lc": 686,
 "difficulty": "Medium",
 "tags": [
  "String search",
  "KMP"
 ],
 "chapter": "String Matching",
 "chapterNum": "35",
 "chapterSlug": "string-matching",
 "hue": "blue",
 "subtopic": "",
 "weight": 2,
 "technique": "Only ⌈|b| / |a|⌉ or one more copy can work",
 "description": "Return the minimum number of times a must be repeated so that b is a substring of the result, or −1 if impossible.",
 "problem": [
  "Return the minimum number of times a must be repeated so that b is a substring of the result, or −1 if impossible.",
  "A match of b covers at least ⌈|b| / |a|⌉ copies. It may start in the middle of a copy, needing one more copy at the end, but never more: starting later than position |a| would just shift into the next copy. So check q = ⌈|b|/|a|⌉ and q + 1 copies. KMP can scan the infinite repetition directly without building it."
 ],
 "constraints": [
  "1 ≤ |a|, |b| ≤ 10⁴; lowercase letters."
 ],
 "example": "\"abcd\", \"cdabcdab\" → 3\n\"a\", \"aa\" → 2\n\"abc\", \"wxyz\" → -1",
 "exampleNote": "First: \"abcdabcdabcd\" contains it.",
 "approachCount": 2,
 "best": {
  "time": "O(|a| + |b|)",
  "space": "O(|b|)"
 },
 "prev": {
  "title": "Repeated Substring Pattern",
  "url": "/notes/dsa/string-matching/repeated-substring-pattern/"
 },
 "next": {
  "title": "Number of Distinct Substrings in a String",
  "url": "/notes/dsa/string-matching/number-of-distinct-substrings-in-a-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Build q and q + 1 copies" time="O(|a| + |b|) · search" space="O(|a| + |b|)" >}}
<p><b>Idea.</b> repeat a until it's at least as long as b; test it and one more copy.</p>

<ol><li>t = a repeated until |t| ≥ |b|; count = q.</li><li>b in t → q; b in t + a → q + 1.</li><li>Else −1.</li></ol>

```swift
func repeatedStringMatch(_ a: String, _ b: String) -> Int {
    var t = a, q = 1
    while t.count < b.count {
        t += a
        q += 1
    }
    if t.contains(b) { return q }
    if (t + a).contains(b) { return q + 1 }  // match straddles
    return -1
}
```

<p class="dsa-note">Search cost depends on the library's contains.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="KMP over the virtual repetition" time="O(|a| + |b|)" space="O(|b|)" >}}
<p><b>Idea.</b> read a[i % |a|] as the text for i = 0 … |a| + |b| − 1 (any match must start inside the first copy). When KMP completes a match ending at index i, the copies used are ⌈(i + 1) / |a|⌉.</p>

<ol><li>lps of b (prefixFunction from #459).</li><li>Scan the virtual text with the KMP matcher.</li><li>Full match → ⌈(i + 1) / n⌉; else −1.</li></ol>

```swift
func repeatedStringMatch(_ a: String, _ b: String) -> Int {
    let t = Array(a), p = Array(b), n = t.count
    let lps = prefixFunction(p)  // from #459
    var j = 0
    for i in 0..<(n + p.count) {  // starts must lie in copy 1
        let ch = t[i % n]
        while j > 0 && ch != p[j] { j = lps[j - 1] }
        if ch == p[j] { j += 1 }
        if j == p.count { return (i + 1 + n - 1) / n }  // ceil
    }
    return -1
}
```

<p class="dsa-note">No repeated string is ever built.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">a = "abcd", b = "cdabcdab" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>a[i % 4]</th><th>j after</th></tr></thead><tbody><tr><td>0, 1</td><td>a, b</td><td>0, 0</td></tr><tr><td>2, 3</td><td>c, d</td><td>1, 2</td></tr><tr><td>4 … 7</td><td>a b c d</td><td>3 … 6</td></tr><tr class="hit"><td>8, 9</td><td>a, b</td><td>7, 8 = |b|</td></tr></tbody></table></div>

<p class="dsa-note">Match ends at i = 9 → ⌈10 / 4⌉ = 3 copies ✓.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>q and q + 1 copies</td><td>O(|a| + |b|)·search</td><td>O(|a| + |b|)</td><td>Quick to write</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>KMP virtual text</td><td>O(|a| + |b|)</td><td>O(|b|)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Search inside a <b>repeated</b> text → bound the copies, or run KMP over index % |a|.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>b shorter than a · b needs a letter a lacks → −1 · a == b → 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-matching/repeated-substring-pattern/">#459 Repeated Substring Pattern</a> · <a href="/notes/dsa/arrays-and-strings-basics/find-the-index-of-the-first-occurrence-in-a-string/">#28 Find the Index of the First Occurrence</a> · <a href="/notes/dsa/arrays-and-strings-basics/rotate-string/">#796 Rotate String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>check ⌈|b|/|a|⌉ and +1; or KMP over a[i % n] for i &lt; n + |b|.</p></div></div>
