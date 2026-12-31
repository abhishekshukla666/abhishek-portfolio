---
{
 "title": "Number of 1 Bits",
 "lc": 191,
 "difficulty": "Easy",
 "tags": [
  "Popcount",
  "Kernighan"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "Bit counting",
 "weight": 4,
 "technique": "Clear the lowest set bit",
 "description": "Return how many bits are 1 in the binary form of n (its Hamming weight).",
 "problem": [
  "Return how many bits are <b>1</b> in the binary form of n (its Hamming weight).",
  "Like counting lit windows on a building: you can check every window, or jump straight from one lit window to the next."
 ],
 "constraints": [
  "1 ≤ n ≤ 2³¹ − 1.",
  "Follow-up: if it's called many times, how would you optimise it?"
 ],
 "example": "Input:  11          (1011)\nOutput: 3\n\nInput:  2147483645  (1111…1101)\nOutput: 30",
 "exampleNote": "11 = 8 + 2 + 1.",
 "approachCount": 3,
 "best": {
  "time": "O(1)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Single Number III",
  "url": "/notes/dsa/bit-manipulation/single-number-iii/"
 },
 "next": {
  "title": "Counting Bits",
  "url": "/notes/dsa/bit-manipulation/counting-bits/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check all 32 bits" time="O(32)" space="O(1)" >}}
<p><b>Idea.</b> shift each bit down to position 0 and test it.</p>

<ol><li>For i in 0..&lt;32: <code>(n &gt;&gt; i) &amp; 1 == 1</code> → count.</li></ol>

```swift
func hammingWeight(_ n: Int) -> Int {
    var count = 0
    for i in 0..<32 where (n >> i) & 1 == 1 {
        count += 1
    }
    return count
}
```

<p class="dsa-note">Always 32 steps, even for n = 1.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Brian Kernighan's trick" time="O(set bits)" space="O(1)" >}}
<p><b>Idea.</b> <code>x &amp;= x - 1</code> clears the lowest 1 bit. Count how many times you can do that before x is 0.</p>

<ol><li>While x ≠ 0: <code>x &amp;= x - 1</code>, count += 1.</li></ol>

```swift
func hammingWeight(_ n: Int) -> Int {
    var x = n, count = 0
    while x != 0 {
        x &= x - 1  // clear the lowest set bit
        count += 1
    }
    return count
}
```

<p class="dsa-note">Loops once per 1 bit, not once per bit position.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="nonzeroBitCount" time="O(1)" space="O(1)" >}}
<p><b>Idea.</b> Swift exposes the CPU's population-count instruction directly.</p>

<ol><li><code>n.nonzeroBitCount</code>.</li></ol>

```swift
func hammingWeight(_ n: Int) -> Int {
    n.nonzeroBitCount  // compiles to a single POPCNT
}
```

<p class="dsa-note">What you'd write in production.</p><p class="dsa-why"><b>The follow-up:</b> for many calls, the built-in is already one instruction. Without it, precompute the counts of all 256 bytes once and add up the 4 byte lookups, or use the divide-and-conquer "SWAR" masks (0x55…, 0x33…, 0x0F…) that add neighbouring bit counts in parallel.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = <code>11</code> = 1011 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>x − 1</th><th>x &amp; (x − 1)</th><th>count</th></tr></thead><tbody><tr><td>1011</td><td>1010</td><td>1010</td><td>1</td></tr><tr><td>1010</td><td>1001</td><td>1000</td><td>2</td></tr><tr class="hit"><td>1000</td><td>0111</td><td>0000</td><td>3 → stop ✓</td></tr></tbody></table></div>

<p class="dsa-note">Three loops for three 1 bits; the zero bit in between costs nothing.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Check 32 bits</td><td>O(32)</td><td>O(1)</td><td>Explains bits</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Kernighan</td><td>O(set bits)</td><td>O(1)</td><td>The classic trick</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>nonzeroBitCount</td><td>O(1)</td><td>O(1)</td><td>Production</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Count the 1 bits" → <code>x &amp;= x − 1</code> in a loop, or the built-in popcount.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n with all 31 low bits set · powers of two (one loop) · in other languages the input may be unsigned 32-bit.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/counting-bits/">#338 Counting Bits</a> · <a href="/notes/dsa/bit-manipulation/hamming-distance/">#461 Hamming Distance</a> · <a href="/notes/dsa/bit-manipulation/power-of-two/">#231 Power of Two</a> · <a href="/notes/dsa/bit-manipulation/reverse-bits/">#190 Reverse Bits</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Kernighan: while x ≠ 0 { x &= x − 1; count += 1 }. One loop per set bit. Swift: n.nonzeroBitCount.</p></div></div>
