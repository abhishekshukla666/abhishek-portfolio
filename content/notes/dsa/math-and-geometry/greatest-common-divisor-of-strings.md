---
{
 "title": "Greatest Common Divisor of Strings",
 "lc": 1071,
 "difficulty": "Easy",
 "tags": [
  "Strings",
  "GCD"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "blue",
 "subtopic": "Number basics",
 "weight": 5,
 "technique": "A common divisor exists iff a + b == b + a; its length is gcd(|a|, |b|)",
 "description": "t divides s if s is t repeated some number of times. Return the longest string that divides both str1 and str2.",
 "problem": [
  "t divides s if s is t repeated some number of times. Return the longest string that divides both str1 and str2.",
  "If both are repeats of some t, then str1 + str2 and str2 + str1 are the same string (both are t repeated). Conversely, if they're equal, both strings are repeats of a common block, and the longest such block has length gcd(|str1|, |str2|)."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 1000; uppercase letters."
 ],
 "example": "\"ABCABC\", \"ABC\" → \"ABC\"\n\"ABABAB\", \"ABAB\" → \"AB\"\n\"LEET\", \"CODE\" → \"\"",
 "exampleNote": "Second: gcd(6, 4) = 2.",
 "approachCount": 2,
 "best": {
  "time": "O(n + m)",
  "space": "O(n + m)"
 },
 "prev": {
  "title": "Excel Sheet Column Title",
  "url": "/notes/dsa/math-and-geometry/excel-sheet-column-title/"
 },
 "next": {
  "title": "Reverse Integer",
  "url": "/notes/dsa/math-and-geometry/reverse-integer/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try each length from the largest" time="O(min · (n + m))" space="O(n + m)" >}}
<p><b>Idea.</b> a candidate must be a prefix whose length divides both lengths. Test from the longest down.</p>

<ol><li>For L = min length down to 1, dividing both lengths.</li><li>prefix repeated reproduces both → return it.</li><li>Else "".</li></ol>

```swift
func gcdOfStrings(_ str1: String, _ str2: String) -> String {
    let a = Array(str1), b = Array(str2)
    for L in stride(from: min(a.count, b.count), through: 1, by: -1)
        where a.count % L == 0 && b.count % L == 0 {
        let t = Array(a[0..<L])
        func tiles(_ s: [Character]) -> Bool {  // s = t repeated?
            s.indices.allSatisfy { s[$0] == t[$0 % L] }
        }
        if tiles(a) && tiles(b) { return String(t) }
    }
    return ""
}
```

<p class="dsa-note">Clear and fast enough at length 1000.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Concatenation test + gcd of lengths" time="O(n + m)" space="O(n + m)" >}}
<p><b>Idea.</b> str1 + str2 == str2 + str1 decides existence; the prefix of length gcd(|str1|, |str2|) is the answer.</p>

<ol><li>Unequal concatenations → "".</li><li>g = gcd(n, m) with Euclid.</li><li>Return the first g characters.</li></ol>

```swift
func gcdOfStrings(_ str1: String, _ str2: String) -> String {
    guard str1 + str2 == str2 + str1 else { return "" }
    func gcd(_ a: Int, _ b: Int) -> Int { b == 0 ? a : gcd(b, a % b) }
    let g = gcd(str1.count, str2.count)
    return String(str1.prefix(g))
}
```

<p class="dsa-note">Euclid's algorithm: gcd(a, b) = gcd(b, a % b).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"ABABAB", "ABAB" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Value</th></tr></thead><tbody><tr><td>a + b</td><td>ABABABABAB</td></tr><tr><td>b + a</td><td>ABABABABAB (equal)</td></tr><tr><td>gcd(6, 4)</td><td>gcd(4, 2) = gcd(2, 0) = 2</td></tr><tr class="hit"><td>prefix</td><td>"AB" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Try lengths</td><td>O(min·(n+m))</td><td>O(n+m)</td><td>Shows the definition</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Concat + gcd</td><td>O(n+m)</td><td>O(n+m)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Common <b>repeating block</b> of two strings → a + b == b + a, then gcd of lengths.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No common block → "" · identical strings → the string · one a repeat of the other.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-matching/repeated-substring-pattern/">#459 Repeated Substring Pattern</a> · #914 X of a Kind in a Deck · #1979 GCD of Array</p></div><div class="tk hue-green"><span class="num">In one line</span><p>a + b == b + a ? prefix(gcd(|a|, |b|)) : "".</p></div></div>
