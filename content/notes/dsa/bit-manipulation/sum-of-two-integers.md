---
{
 "title": "Sum of Two Integers",
 "lc": 371,
 "difficulty": "Medium",
 "tags": [
  "Adder",
  "XOR + carry"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "Bit masking",
 "weight": 10,
 "technique": "XOR sums, AND carries",
 "description": "Return a + b without using + or −.",
 "problem": [
  "Return <code>a + b</code> <b>without using + or −</b>.",
  "Like adding on paper: write the digit sums without carrying, then add the carries shifted one column left, and repeat until there's nothing left to carry."
 ],
 "constraints": [
  "−1000 ≤ a, b ≤ 1000."
 ],
 "example": "Input:  a = 1, b = 2  → 3\nInput:  a = 2, b = 3  → 5\nInput:  a = -1, b = 1 → 0",
 "exampleNote": "Negative numbers must work too.",
 "approachCount": 2,
 "best": {
  "time": "O(64)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Bitwise AND of Numbers Range",
  "url": "/notes/dsa/bit-manipulation/bitwise-and-of-numbers-range/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Simulation" hue="blue" title="Ripple-carry adder, bit by bit" time="O(64)" space="O(1)" >}}
<p><b>Idea.</b> do what a hardware adder does: at each bit, sum bit = x ^ y ^ carry, and carry out = at least two of the three are 1.</p>

<ol><li>For each of 64 bits: read x, y.</li><li><code>s = x ^ y ^ carry</code>.</li><li>New carry = majority of x, y, carry.</li></ol>

```swift
func getSum(_ a: Int, _ b: Int) -> Int {
    var result = 0, carry = 0
    for i in 0..<64 {
        let x = (a >> i) & 1, y = (b >> i) & 1
        let s = x ^ y ^ carry                        // sum bit
        carry = (x & y) | (x & carry) | (y & carry)  // carry out
        result |= s << i
    }
    return result
}
```

<p class="dsa-note">Makes the logic explicit; always 64 steps.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="XOR + carry loop" time="O(64)" space="O(1)" >}}
<p><b>Idea.</b> <code>a ^ b</code> adds every column without carrying. <code>(a &amp; b) &lt;&lt; 1</code> is the carries, moved one column left. Add those two the same way until the carry is 0.</p>

<ol><li><code>carry = (a &amp; b) &lt;&lt; 1</code>.</li><li><code>a = a ^ b</code>; <code>b = carry</code>.</li><li>Stop when b == 0.</li></ol>

```swift
func getSum(_ a: Int, _ b: Int) -> Int {
    var a = a, b = b
    while b != 0 {
        let carry = (a & b) << 1  // columns where both are 1
        a = a ^ b                 // sum without carries
        b = carry
    }
    return a
}
```

<p class="dsa-note">Ends after at most 64 rounds: the carry moves left each time.</p><p class="dsa-why"><b>Why negatives just work in Swift:</b> Int is 64-bit two's complement and <code>&lt;&lt;</code> never traps, so a carry shifted past bit 63 simply disappears, as in hardware. Java and C++ code often masks to 32 bits; Python needs explicit masking because its ints never overflow.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">a = 5 (0101), b = 3 (0011) · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Round</th><th>a = a ^ b</th><th>b = carry</th></tr></thead><tbody><tr><td>1</td><td class=mono>0110</td><td class=mono>0010</td></tr><tr><td>2</td><td class=mono>0100</td><td class=mono>0100</td></tr><tr><td>3</td><td class=mono>0000</td><td class=mono>1000</td></tr><tr class="hit"><td>4</td><td class=mono>1000</td><td class=mono>0000 → a = 8 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The carry walks left one column per round until it lands in an empty column.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Ripple-carry adder</td><td>O(64)</td><td>O(1)</td><td>Explains the hardware</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>XOR + carry loop</td><td>O(64)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Arithmetic <b>without arithmetic operators</b> → XOR is addition without carry; AND then shift left gives the carry.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Negative operands · a or b = 0 · sums that cross zero (−1 + 1) · in Swift, don't mask to 32 bits: 64-bit Int handles the range.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/add-two-numbers/">#2 Add Two Numbers</a> · #67 Add Binary · #29 Divide Two Integers · #989 Add to Array-Form of Integer</p></div><div class="tk hue-green"><span class="num">In one line</span><p>while b ≠ 0: carry = (a & b) << 1; a ^= b; b = carry. Return a. XOR adds, AND finds carries.</p></div></div>
