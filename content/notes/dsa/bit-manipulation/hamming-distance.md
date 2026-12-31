---
{
 "title": "Hamming Distance",
 "lc": 461,
 "difficulty": "Easy",
 "tags": [
  "XOR",
  "Popcount"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "Bit counting",
 "weight": 6,
 "technique": "Popcount of x ^ y",
 "description": "Count the bit positions where x and y differ.",
 "problem": [
  "Count the bit positions where x and y <b>differ</b>.",
  "Like comparing two rows of light switches and counting the switches set differently."
 ],
 "constraints": [
  "0 ≤ x, y ≤ 2³¹ − 1."
 ],
 "example": "Input:  x = 1, y = 4\nOutput: 2\n\n1 = 0001\n4 = 0100",
 "exampleNote": "Bits 0 and 2 differ.",
 "approachCount": 3,
 "best": {
  "time": "O(1)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Counting Bits",
  "url": "/notes/dsa/bit-manipulation/counting-bits/"
 },
 "next": {
  "title": "Power of Two",
  "url": "/notes/dsa/bit-manipulation/power-of-two/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare bit by bit" time="O(32)" space="O(1)" >}}
<p><b>Idea.</b> read bit i of both numbers and count the positions that differ.</p>

<ol><li>For i in 0..&lt;32: bits differ → count.</li></ol>

```swift
func hammingDistance(_ x: Int, _ y: Int) -> Int {
    var count = 0
    for i in 0..<32 where (x >> i) & 1 != (y >> i) & 1 {
        count += 1
    }
    return count
}
```

<p class="dsa-note">Always 32 steps.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="XOR, then Kernighan" time="O(differing bits)" space="O(1)" >}}
<p><b>Idea.</b> <code>x ^ y</code> has a 1 exactly where the bits differ. Count its 1 bits by clearing them one at a time.</p>

<ol><li><code>d = x ^ y</code>.</li><li>While d ≠ 0: <code>d &amp;= d - 1</code>, count += 1.</li></ol>

```swift
func hammingDistance(_ x: Int, _ y: Int) -> Int {
    var d = x ^ y, count = 0
    while d != 0 {
        d &= d - 1
        count += 1
    }
    return count
}
```

<p class="dsa-note">Combines two toolkit moves.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="XOR + nonzeroBitCount" time="O(1)" space="O(1)" >}}
<p><b>Idea.</b> the same idea with the built-in popcount.</p>

<ol><li><code>(x ^ y).nonzeroBitCount</code>.</li></ol>

```swift
func hammingDistance(_ x: Int, _ y: Int) -> Int {
    (x ^ y).nonzeroBitCount
}
```

<p class="dsa-note">One line.</p><p class="dsa-why"><b>Generalising:</b> #477 Total Hamming Distance asks for the sum over all pairs. Don't XOR every pair: for each bit position, count k numbers with a 1 there; that bit contributes k · (n − k).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">x = 1, y = 4 (4 bits shown)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Value</th><th>Binary</th></tr></thead><tbody><tr><td>x = 1</td><td>0001</td></tr><tr><td>y = 4</td><td>0100</td></tr><tr><td>x ^ y</td><td>0101</td></tr><tr class="hit"><td>popcount</td><td>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each 1 in x ^ y marks one differing position.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Bit by bit</td><td>O(32)</td><td>O(1)</td><td>Explains the idea</td></tr><tr><td><span class="dsa-dot hue-amber"></span>XOR + Kernighan</td><td>O(k)</td><td>O(1)</td><td>Without built-ins</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>XOR + nonzeroBitCount</td><td>O(1)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Where do two bit patterns differ" → <b>XOR</b> them, then count the 1 bits.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>x == y → 0 · one of them 0 → popcount of the other · large values near 2³¹.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/number-of-1-bits/">#191 Number of 1 Bits</a> · #477 Total Hamming Distance · <a href="/notes/dsa/bit-manipulation/counting-bits/">#338 Counting Bits</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>(x ^ y).nonzeroBitCount: XOR marks differing bits, popcount counts them. O(1).</p></div></div>
