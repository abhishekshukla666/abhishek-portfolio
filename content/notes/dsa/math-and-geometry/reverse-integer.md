---
{
 "title": "Reverse Integer",
 "lc": 7,
 "difficulty": "Medium",
 "tags": [
  "Digits",
  "Overflow"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "blue",
 "subtopic": "Number basics",
 "weight": 6,
 "technique": "Check for overflow before r · 10 + d",
 "description": "Reverse the digits of a signed 32-bit integer x. If the result leaves [−2³¹, 2³¹ − 1], return 0. Assume you can't store 64-bit integers.",
 "problem": [
  "Reverse the digits of a signed 32-bit integer x. If the result leaves [−2³¹, 2³¹ − 1], return 0. Assume you can't store 64-bit integers.",
  "Pop digits with x % 10 and push them onto r with r · 10 + d. Swift's % keeps the sign of x, so negatives work without special cases. The only danger is overflow, which can be detected before the push by comparing r with Int32.max / 10."
 ],
 "constraints": [
  "−2³¹ ≤ x ≤ 2³¹ − 1."
 ],
 "example": "123 → 321\n-123 → -321\n120 → 21\n1534236469 → 0",
 "exampleNote": "Last: 9646324351 doesn't fit in 32 bits.",
 "approachCount": 2,
 "best": {
  "time": "O(d)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Greatest Common Divisor of Strings",
  "url": "/notes/dsa/math-and-geometry/greatest-common-divisor-of-strings/"
 },
 "next": {
  "title": "Multiply Strings",
  "url": "/notes/dsa/math-and-geometry/multiply-strings/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Reverse in 64 bits, then range-check" time="O(d)" space="O(1)" >}}
<p><b>Idea.</b> Swift's Int is 64-bit, so the reversed value can't overflow it; just check the 32-bit range at the end.</p>

<ol><li>r = r · 10 + x % 10; x /= 10.</li><li>Return r if it fits in Int32, else 0.</li></ol>

```swift
func reverse(_ x: Int) -> Int {
    var x = x, r = 0
    while x != 0 {
        r = r * 10 + x % 10  // % keeps the sign
        x /= 10
    }
    return Int(Int32.min)...Int(Int32.max) ~= r ? r : 0
}
```

<p class="dsa-note">Violates the problem's "no 64-bit" assumption, but simple.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Overflow check before each push" time="O(d)" space="O(1)" >}}
<p><b>Idea.</b> r · 10 + d overflows exactly when r &gt; max / 10, or r == max / 10 and d &gt; 7 (max = 2147483647). The negative side mirrors with −8.</p>

<ol><li>d = x % 10; x /= 10.</li><li>Would overflow → 0.</li><li>r = r · 10 + d.</li></ol>

```swift
func reverse(_ x: Int) -> Int {
    let hi = Int(Int32.max), lo = Int(Int32.min)
    var x = x, r = 0
    while x != 0 {
        let d = x % 10
        x /= 10
        if r > hi / 10 || (r == hi / 10 && d > 7) { return 0 }
        if r < lo / 10 || (r == lo / 10 && d < -8) { return 0 }
        r = r * 10 + d  // safe now
    }
    return r
}
```

<p class="dsa-note">Works with Int32 throughout.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">x = -123 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>d</th><th>r after</th></tr></thead><tbody><tr><td>-123</td><td>-3</td><td>-3</td></tr><tr><td>-12</td><td>-2</td><td>-32</td></tr><tr class="hit"><td>-1</td><td>-1</td><td>-321 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>64-bit + check</td><td>O(d)</td><td>O(1)</td><td>When Int is 64-bit</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Pre-push check</td><td>O(d)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Building a number digit by digit under a <b>fixed-width limit</b> → test r against max / 10 before multiplying.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Trailing zeros vanish · Int32.min → 0 · single digit.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/math-and-geometry/palindrome-number/">#9 Palindrome Number</a> · #8 String to Integer (atoi) · <a href="/notes/dsa/bit-manipulation/reverse-bits/">#190 Reverse Bits</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>d = x % 10; overflow if r &gt; max/10 or (== and d &gt; 7); r = r·10 + d.</p></div></div>
