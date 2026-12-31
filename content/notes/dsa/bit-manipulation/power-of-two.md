---
{
 "title": "Power of Two",
 "lc": 231,
 "difficulty": "Easy",
 "tags": [
  "x & (x − 1)",
  "One bit"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "Bit masking",
 "weight": 7,
 "technique": "Exactly one set bit",
 "description": "Return true if n is a power of two (1, 2, 4, 8, …).",
 "problem": [
  "Return <code>true</code> if n is a <b>power of two</b> (1, 2, 4, 8, …).",
  "In binary a power of two is a single 1 followed by zeros, like a light board with exactly one bulb on."
 ],
 "constraints": [
  "−2³¹ ≤ n ≤ 2³¹ − 1.",
  "Follow-up: no loops or recursion."
 ],
 "example": "Input:  1   → true  (2⁰)\nInput:  16  → true  (2⁴)\nInput:  3   → false",
 "exampleNote": "0 and negatives are never powers of two.",
 "approachCount": 3,
 "best": {
  "time": "O(1)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Hamming Distance",
  "url": "/notes/dsa/bit-manipulation/hamming-distance/"
 },
 "next": {
  "title": "Reverse Bits",
  "url": "/notes/dsa/bit-manipulation/reverse-bits/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Divide by 2 while even" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> keep halving while the number is even; a power of two ends at exactly 1.</p>

<ol><li>n ≤ 0 → false.</li><li>While even: halve.</li><li>Ends at 1 → true.</li></ol>

```swift
func isPowerOfTwo(_ n: Int) -> Bool {
    guard n > 0 else { return false }
    var x = n
    while x % 2 == 0 { x /= 2 }
    return x == 1
}
```

<p class="dsa-note">Uses a loop, so it misses the follow-up.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Count the set bits" time="O(1)" space="O(1)" >}}
<p><b>Idea.</b> a power of two has exactly one 1 bit.</p>

<ol><li><code>n &gt; 0 &amp;&amp; n.nonzeroBitCount == 1</code>.</li></ol>

```swift
func isPowerOfTwo(_ n: Int) -> Bool {
    n > 0 && n.nonzeroBitCount == 1
}
```

<p class="dsa-note"><code>nonzeroBitCount</code> is a single CPU instruction.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="n & (n − 1) == 0" time="O(1)" space="O(1)" >}}
<p><b>Idea.</b> <code>n − 1</code> flips the lowest 1 bit and every 0 below it. ANDing with n clears that lowest 1 bit; if nothing is left, there was only one.</p>

<ol><li><code>n &gt; 0</code>.</li><li><code>n &amp; (n - 1) == 0</code>.</li></ol>

```swift
func isPowerOfTwo(_ n: Int) -> Bool {
    n > 0 && n & (n - 1) == 0  // only one set bit
}
```

<p class="dsa-note">The classic real-world answer.</p><p class="dsa-why"><b>Why <code>n &gt; 0</code>?</b> 0 &amp; −1 is 0, which would wrongly pass. Negative numbers fail the check anyway in two's complement, but the guard keeps intent clear. In Swift, <code>&amp;</code> binds tighter than <code>==</code>, so no extra parentheses are needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n &amp; (n − 1) for a few values (4 bits shown)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>n</th><th>n in binary</th><th>n − 1</th><th>n &amp; (n − 1)</th><th>Power of two?</th></tr></thead><tbody><tr class="hit"><td>8</td><td>1000</td><td>0111</td><td>0000</td><td>yes ✓</td></tr><tr><td>6</td><td>0110</td><td>0101</td><td>0100</td><td>no</td></tr><tr><td>1</td><td>0001</td><td>0000</td><td>0000</td><td>yes</td></tr></tbody></table></div>

<p class="dsa-note">For 6, clearing the lowest 1 bit still leaves a 1 behind.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Divide by 2</td><td>O(log n)</td><td>O(1)</td><td>Without bit tricks</td></tr><tr><td><span class="dsa-dot hue-amber"></span>nonzeroBitCount</td><td>O(1)</td><td>O(1)</td><td>Most readable in Swift</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>n &amp; (n − 1)</td><td>O(1)</td><td>O(1)</td><td>Default real-world answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Exactly one bit set" or "power of two" → <code>n &gt; 0 &amp;&amp; n &amp; (n − 1) == 0</code>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>0 → false · negative numbers → false · 1 → true (2⁰) · the largest power, 2³⁰, in range.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/number-of-1-bits/">#191 Number of 1 Bits</a> · #342 Power of Four · #326 Power of Three</p></div><div class="tk hue-green"><span class="num">In one line</span><p>n > 0 && n & (n − 1) == 0: clearing the lowest set bit leaves nothing. O(1).</p></div></div>
