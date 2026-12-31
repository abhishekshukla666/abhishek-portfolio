---
{
 "title": "Single Number III",
 "lc": 260,
 "difficulty": "Medium",
 "tags": [
  "XOR split",
  "Lowest set bit"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "XOR tricks",
 "weight": 3,
 "technique": "XOR, split by a bit",
 "description": "Every value appears twice except two values that appear once. Return those two, in any order, with O(n) time and O(1) space.",
 "problem": [
  "Every value appears <b>twice</b> except <b>two</b> values that appear once. Return those two, in any order, with O(n) time and O(1) space.",
  "Like two odd socks in the laundry: one property where they differ (say, colour) lets you split the pile so each odd sock sits in its own half."
 ],
 "constraints": [
  "2 ≤ n ≤ 3 × 10⁴; values fit in 32-bit signed ints."
 ],
 "example": "Input:  [1, 2, 1, 3, 2, 5]\nOutput: [3, 5]\n\nInput:  [-1, 0]\nOutput: [-1, 0]",
 "exampleNote": "3 = 011 and 5 = 101 differ at bit 1.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Single Number II",
  "url": "/notes/dsa/bit-manipulation/single-number-ii/"
 },
 "next": {
  "title": "Number of 1 Bits",
  "url": "/notes/dsa/bit-manipulation/number-of-1-bits/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Toggle in a Set" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> insert on first sight, remove on second; two values remain.</p>

<ol><li>Toggle each value.</li><li>Return what's left.</li></ol>

```swift
func singleNumber(_ nums: [Int]) -> [Int] {
    var seen = Set<Int>()
    for x in nums {
        if seen.remove(x) == nil { seen.insert(x) }
    }
    return Array(seen)
}
```

<p class="dsa-note">Breaks the space requirement.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort, then scan pairs" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> after sorting, pairs sit next to each other; anything without an equal neighbour is a single.</p>

<ol><li>Sort.</li><li>Equal neighbour → skip 2; else collect and skip 1.</li></ol>

```swift
func singleNumber(_ nums: [Int]) -> [Int] {
    let a = nums.sorted()
    var result: [Int] = []
    var i = 0
    while i < a.count {
        if i + 1 < a.count && a[i] == a[i + 1] {
            i += 2  // a pair
        } else {
            result.append(a[i])
            i += 1
        }
    }
    return result
}
```

<p class="dsa-note">Sorting costs more than the answer needs.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="XOR, then split by the lowest differing bit" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> XOR of everything is <code>a ^ b</code>, which isn't 0 because a ≠ b. Any 1 bit in it is a bit where a and b differ. Split all values by that bit: a and b land in different groups, and every pair lands together and cancels.</p>

<ol><li><code>diff = a ^ b</code>.</li><li><code>low = 1 &lt;&lt; diff.trailingZeroBitCount</code>.</li><li>XOR each group separately.</li></ol>

```swift
func singleNumber(_ nums: [Int]) -> [Int] {
    let diff = nums.reduce(0, ^)  // a ^ b, not 0
    let low = 1 << diff.trailingZeroBitCount  // a, b differ
    var a = 0, b = 0
    for x in nums {
        if x & low != 0 { a ^= x } else { b ^= x }
    }
    return [a, b]
}
```

<p class="dsa-note">Two passes, two variables.</p><p class="dsa-why"><b>Swift trap:</b> the usual <code>diff &amp; -diff</code> traps if diff is <code>Int.min</code>, because negating it overflows. <code>1 &lt;&lt; diff.trailingZeroBitCount</code> picks the same bit and can't trap.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 1, 3, 2, 5]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Computation</th><th>Value</th></tr></thead><tbody><tr><td>1</td><td class=mono>diff = XOR of all = 3 ^ 5</td><td class=mono>0110</td></tr><tr><td>2</td><td class=mono>low = lowest set bit of diff</td><td class=mono>0010</td></tr><tr><td>3</td><td class=mono>bit 1 set: 2, 3, 2 → 2 ^ 3 ^ 2</td><td class=mono>a = 3</td></tr><tr class="hit"><td>4</td><td class=mono>bit 1 clear: 1, 1, 5 → 1 ^ 1 ^ 5</td><td class=mono>b = 5 → [3, 5] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Both 2s go to the same group and cancel, as do both 1s.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set toggle</td><td>O(n)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort + scan</td><td>O(n log n)</td><td>O(n)</td><td>No hashing</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>XOR split</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Two unknowns hidden among pairs → XOR gives <b>a ^ b</b>; its lowest set bit <b>splits</b> the input so each group has one unknown.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Negative values · one of the answers is 0 · use <code>trailingZeroBitCount</code>, not <code>x &amp; -x</code>, in Swift.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/single-number/">#136 Single Number</a> · <a href="/notes/dsa/bit-manipulation/single-number-ii/">#137 Single Number II</a> · <a href="/notes/dsa/cyclic-sort/set-mismatch/">#645 Set Mismatch</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>diff = XOR all; low = 1 << diff.trailingZeroBitCount; XOR values with that bit into a, others into b. O(n), O(1).</p></div></div>
