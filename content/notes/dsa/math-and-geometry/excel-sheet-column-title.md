---
{
 "title": "Excel Sheet Column Title",
 "lc": 168,
 "difficulty": "Easy",
 "tags": [
  "Base conversion",
  "Bijective base 26"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Number basics",
 "weight": 4,
 "technique": "Subtract 1 before each % 26: there is no zero digit",
 "description": "Given a column number, return its Excel title: 1 → A, 26 → Z, 27 → AA, 28 → AB, …",
 "problem": [
  "Given a column number, return its Excel title: 1 → A, 26 → Z, 27 → AA, 28 → AB, …",
  "It looks like base 26, but the digits run 1 … 26 (A … Z) with no zero. Subtracting 1 before each step shifts them to 0 … 25, so n % 26 gives the letter and n / 26 the rest."
 ],
 "constraints": [
  "1 ≤ columnNumber ≤ 2³¹ − 1."
 ],
 "example": "1 → \"A\"\n28 → \"AB\"\n701 → \"ZY\"",
 "exampleNote": "701 = 26 · 26 + 25 → Z (26), Y (25).",
 "approachCount": 2,
 "best": {
  "time": "O(log n)",
  "space": "O(log n)"
 },
 "prev": {
  "title": "Roman to Integer",
  "url": "/notes/dsa/math-and-geometry/roman-to-integer/"
 },
 "next": {
  "title": "Greatest Common Divisor of Strings",
  "url": "/notes/dsa/math-and-geometry/greatest-common-divisor-of-strings/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Skip whole lengths, then plain base 26" time="O(log n)" space="O(log n)" >}}
<p><b>Idea.</b> there are 26 titles of length 1, 26² of length 2, … Find the length L, then the offset inside that block is an ordinary L-digit base-26 number with A = 0.</p>

<ol><li>Grow L while n is beyond the first 26 + 26² + … titles.</li><li>k = offset inside the block.</li><li>Write k in base 26 with L digits.</li></ol>

```swift
func convertToTitle(_ columnNumber: Int) -> String {
    var length = 1, first = 1, block = 26  // first number of each length
    while columnNumber >= first + block {
        first += block
        block *= 26
        length += 1
    }
    var k = columnNumber - first, out: [Character] = []
    for _ in 0..<length {
        out.append(Character(UnicodeScalar(65 + k % 26)!))
        k /= 26
    }
    return String(out.reversed())
}
```

<p class="dsa-note">Explains why the −1 trick works.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Subtract 1, then % 26" time="O(log n)" space="O(log n)" >}}
<p><b>Idea.</b> n − 1 turns the 1 … 26 digit into 0 … 25. Take the letter, divide, repeat.</p>

<ol><li>n −= 1.</li><li>letter = A + n % 26; n /= 26.</li><li>Repeat while n &gt; 0; reverse.</li></ol>

```swift
func convertToTitle(_ columnNumber: Int) -> String {
    var n = columnNumber, out: [Character] = []
    while n > 0 {
        n -= 1  // digits are 1…26, not 0…25
        out.append(Character(UnicodeScalar(65 + n % 26)!))
        n /= 26
    }
    return String(out.reversed())
}
```

<p class="dsa-note">Forgetting the −1 turns 26 into "A@".</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">701 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>n before</th><th>n − 1</th><th>% 26</th><th>Letter</th><th>n after</th></tr></thead><tbody><tr><td>701</td><td>700</td><td>24</td><td>Y</td><td>26</td></tr><tr class="hit"><td>26</td><td>25</td><td>25</td><td>Z</td><td>0 → "ZY" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Block offset</td><td>O(log n)</td><td>O(log n)</td><td>Explains the system</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>−1 then % 26</td><td>O(log n)</td><td>O(log n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Base conversion with digits <b>1 … k (no zero)</b> → subtract 1 before taking % k.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>26 → Z · 27 → AA · 2³¹ − 1 → FXSHRXW.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#171 Excel Sheet Column Number · <a href="/notes/dsa/math-and-geometry/roman-to-integer/">#13 Roman to Integer</a> · #504 Base 7</p></div><div class="tk hue-green"><span class="num">In one line</span><p>while n &gt; 0: n −= 1; letter n % 26; n /= 26; reverse.</p></div></div>
