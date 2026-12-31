---
{
 "title": "Reverse Bits",
 "lc": 190,
 "difficulty": "Easy",
 "tags": [
  "32-bit",
  "Masks"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "Bit masking",
 "weight": 8,
 "technique": "Shift out, shift in",
 "description": "Reverse the order of the 32 bits of n: bit 0 becomes bit 31, bit 1 becomes bit 30, and so on.",
 "problem": [
  "Reverse the order of the <b>32 bits</b> of n: bit 0 becomes bit 31, bit 1 becomes bit 30, and so on.",
  "Like reading a 32-character barcode from the other end."
 ],
 "constraints": [
  "n is a 32-bit unsigned value.",
  "Follow-up: if it's called many times, how would you optimise it?"
 ],
 "example": "Input:  43261596\n  00000010100101000001111010011100\nOutput: 964176192\n  00111001011110000010100101000000",
 "exampleNote": "Leading zeros matter: they become trailing zeros.",
 "approachCount": 3,
 "best": {
  "time": "O(1)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Power of Two",
  "url": "/notes/dsa/bit-manipulation/power-of-two/"
 },
 "next": {
  "title": "Bitwise AND of Numbers Range",
  "url": "/notes/dsa/bit-manipulation/bitwise-and-of-numbers-range/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Pad a binary string and reverse it" time="O(32)" space="O(32)" >}}
<p><b>Idea.</b> write n in binary, pad it to 32 characters, reverse the string, parse it back.</p>

<ol><li><code>String(n, radix: 2)</code>, pad with zeros.</li><li>Reverse and parse.</li></ol>

```swift
func reverseBits(_ n: Int) -> Int {
    let bits = String(n, radix: 2)
    let pad = String(repeating: "0", count: 32 - bits.count)
    return Int(String((pad + bits).reversed()), radix: 2)!
}
```

<p class="dsa-note">Correct, but string work for a bit problem.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Shift out, shift in" time="O(32)" space="O(1)" >}}
<p><b>Idea.</b> 32 times: take the lowest bit of x and push it onto the right of the result. The first bit taken ends up highest.</p>

<ol><li><code>result = (result &lt;&lt; 1) | (x &amp; 1)</code>.</li><li><code>x &gt;&gt;= 1</code>; repeat 32 times.</li></ol>

```swift
func reverseBits(_ n: Int) -> Int {
    var x = n, result = 0
    for _ in 0..<32 {
        result = (result << 1) | (x & 1)  // take lowest bit
        x >>= 1
    }
    return result
}
```

<p class="dsa-note">The standard answer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Swap halves with masks" time="O(1)" space="O(1)" >}}
<p><b>Idea.</b> swap the two 16-bit halves, then the bytes inside each half, then the nibbles, the bit pairs, and finally neighbouring bits. Five steps reverse all 32 bits.</p>

<ol><li>Swap 16, 8, 4, 2, 1-bit blocks.</li><li>Each step: <code>(x &amp; mask) &gt;&gt; k | (x &amp; ~mask) &lt;&lt; k</code>.</li></ol>

```swift
func reverseBits(_ n: Int) -> Int {
    var x = UInt32(truncatingIfNeeded: n)
    x = (x >> 16) | (x << 16)
    x = ((x & 0xFF00FF00) >> 8) | ((x & 0x00FF00FF) << 8)
    x = ((x & 0xF0F0F0F0) >> 4) | ((x & 0x0F0F0F0F) << 4)
    x = ((x & 0xCCCCCCCC) >> 2) | ((x & 0x33333333) << 2)
    x = ((x & 0xAAAAAAAA) >> 1) | ((x & 0x55555555) << 1)
    return Int(x)
}
```

<p class="dsa-note">No loop: five fixed operations.</p><p class="dsa-why"><b>Why UInt32?</b> The masks and shifts must act on exactly 32 bits; in 64-bit Int, <code>x &lt;&lt; 16</code> would keep bits that should fall off. <b>Follow-up:</b> cache the reverse of all 256 bytes and combine 4 lookups.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">x = <code>10110001</code> · the 32-bit version adds one more swap level</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Bits</th></tr></thead><tbody><tr><td>start</td><td>1011 0001</td></tr><tr><td>swap 4-bit halves</td><td>0001 1011</td></tr><tr><td>swap 2-bit pairs</td><td>01 00 11 10</td></tr><tr class="hit"><td>swap neighbouring bits</td><td>1000 1101 ✓</td></tr></tbody></table></div>

<p class="dsa-note">10110001 read backwards is 10001101.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Binary string</td><td>O(32)</td><td>O(32)</td><td>Quick check</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Shift out, shift in</td><td>O(32)</td><td>O(1)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Mask swaps</td><td>O(1)</td><td>O(1)</td><td>Called very often</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Reverse or reorder bits → shift one out of x and into the result; for speed, <b>swap blocks with masks</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Leading zeros must become trailing zeros (always loop 32 times) · n = 0 → 0 · all 32 bits set.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/number-of-1-bits/">#191 Number of 1 Bits</a> · <a href="/notes/dsa/math-and-geometry/reverse-integer/">#7 Reverse Integer</a> · #1009 Complement of Base 10 Integer</p></div><div class="tk hue-green"><span class="num">In one line</span><p>32 times: result = (result << 1) | (x & 1); x >>= 1. Or five mask swaps on UInt32.</p></div></div>
