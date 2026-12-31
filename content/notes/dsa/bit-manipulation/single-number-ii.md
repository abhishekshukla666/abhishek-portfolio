---
{
 "title": "Single Number II",
 "lc": 137,
 "difficulty": "Medium",
 "tags": [
  "Bit counts mod 3",
  "State machine"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "XOR tricks",
 "weight": 2,
 "technique": "Count each bit mod 3",
 "description": "Every value appears three times except one, which appears once. Find it in O(n) time and O(1) space.",
 "problem": [
  "Every value appears <b>three times</b> except one, which appears once. Find it in O(n) time and O(1) space.",
  "Like a game where every three matching cards are cleared from the table: the odd card out is all that's left."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 × 10⁴; values fit in 32-bit signed ints.",
  "Negative values are allowed."
 ],
 "example": "Input:  [2, 2, 3, 2]\nOutput: 3\n\nInput:  [0, 1, 0, 1, 0, 1, 99]\nOutput: 99",
 "exampleNote": "XOR alone fails here: three copies don't cancel.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Single Number",
  "url": "/notes/dsa/bit-manipulation/single-number/"
 },
 "next": {
  "title": "Single Number III",
  "url": "/notes/dsa/bit-manipulation/single-number-iii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Frequency map" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> count every value; return the one with count 1.</p>

<ol><li><code>freq[x, default: 0] += 1</code>.</li><li>Find the count of 1.</li></ol>

```swift
func singleNumber(_ nums: [Int]) -> Int {
    var freq: [Int: Int] = [:]
    for x in nums { freq[x, default: 0] += 1 }
    return freq.first { $0.value == 1 }!.key
}
```

<p class="dsa-note">Misses the O(1) space requirement.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Count each bit mod 3" time="O(64·n)" space="O(1)" >}}
<p><b>Idea.</b> at each bit position, the tripled values add a multiple of 3 to the count of 1s. The remainder mod 3 is the single value's bit.</p>

<ol><li>For each bit: count 1s across nums.</li><li><code>count % 3 != 0</code> → set that bit.</li></ol>

```swift
func singleNumber(_ nums: [Int]) -> Int {
    var result = 0
    for bit in 0..<64 {
        var count = 0
        for x in nums { count += (x >> bit) & 1 }
        if count % 3 != 0 { result |= 1 << bit }
    }
    return result
}
```

<p class="dsa-note">Easy to reason about; 64 passes in Swift's Int.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="ones / twos state machine" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> track, for every bit at once, whether its count mod 3 is 1 (<code>ones</code>) or 2 (<code>twos</code>). Each new value moves bits 0 → 1 → 2 → 0.</p>

<ol><li><code>ones = (ones ^ x) &amp; ~twos</code>.</li><li><code>twos = (twos ^ x) &amp; ~ones</code>.</li><li>Return <code>ones</code>.</li></ol>

```swift
func singleNumber(_ nums: [Int]) -> Int {
    var ones = 0, twos = 0
    for x in nums {
        ones = (ones ^ x) & ~twos  // seen once (mod 3)
        twos = (twos ^ x) & ~ones  // seen twice (mod 3)
    }
    return ones
}
```

<p class="dsa-note">One pass, two variables.</p><p class="dsa-why"><b>Negative numbers in Swift:</b> Int is 64-bit and <code>&gt;&gt;</code> on a negative value fills with 1s, so a negative single value has bits 32…63 set and counted like any other. Version 2 loops 64 bits, and <code>1 &lt;&lt; 63</code> is <code>Int.min</code> without trapping, so the sign comes back correctly.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[2, 2, 3, 2]</code> · approach 3, low 2 bits shown</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>x in binary</th><th>ones</th><th>twos</th></tr></thead><tbody><tr><td>2</td><td class=mono>10</td><td class=mono>10</td><td class=mono>00</td></tr><tr><td>2</td><td class=mono>10</td><td class=mono>00</td><td class=mono>10</td></tr><tr><td>3</td><td class=mono>11</td><td class=mono>01</td><td class=mono>00</td></tr><tr class="hit"><td>2</td><td class=mono>10</td><td class=mono>11</td><td class=mono>00 → ones = 3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Bit 1 is seen three times (2, 2, 2 plus 3's bit 1 makes four → one left); bit 0 once.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Frequency map</td><td>O(n)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Bit counts mod 3</td><td>O(64·n)</td><td>O(1)</td><td>Easy to explain</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>ones / twos</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Every value appears k times except one" → count each <b>bit mod k</b> (or a small state machine per bit).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Negative single value · single value 0 · works for any k by counting bits mod k.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/single-number/">#136 Single Number</a> · <a href="/notes/dsa/bit-manipulation/single-number-iii/">#260 Single Number III</a> · #1442 Count Triplets That Can Form Two Arrays of Equal XOR</p></div><div class="tk hue-green"><span class="num">In one line</span><p>ones = (ones ^ x) & ~twos; twos = (twos ^ x) & ~ones; return ones. Or count each bit mod 3. O(n), O(1).</p></div></div>
