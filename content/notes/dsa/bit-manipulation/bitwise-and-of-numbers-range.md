---
{
 "title": "Bitwise AND of Numbers Range",
 "lc": 201,
 "difficulty": "Medium",
 "tags": [
  "Common prefix",
  "Kernighan"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "Bit masking",
 "weight": 9,
 "technique": "Common binary prefix",
 "description": "Return the bitwise AND of every integer in [left, right].",
 "problem": [
  "Return the bitwise AND of <b>every</b> integer in <code>[left, right]</code>.",
  "Like an odometer: every digit to the right of the ones that never change rolls through 0 somewhere in the range, so only the unchanging prefix survives the AND."
 ],
 "constraints": [
  "0 ≤ left ≤ right ≤ 2³¹ − 1."
 ],
 "example": "Input:  left = 5, right = 7\nOutput: 4\n\n5 = 101, 6 = 110, 7 = 111\nAND  = 100",
 "exampleNote": "Only the leading 1 is shared by all three.",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Reverse Bits",
  "url": "/notes/dsa/bit-manipulation/reverse-bits/"
 },
 "next": {
  "title": "Sum of Two Integers",
  "url": "/notes/dsa/bit-manipulation/sum-of-two-integers/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="AND every number" time="O(right − left)" space="O(1)" >}}
<p><b>Idea.</b> AND them all in a loop.</p>

<ol><li><code>result &amp;= v</code> for v in left…right.</li></ol>

```swift
func rangeBitwiseAnd(_ left: Int, _ right: Int) -> Int {
    var result = left
    for v in left...right { result &= v }
    return result
}
```

<p class="dsa-note">Up to 2³¹ numbers: far too slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Shift to the common prefix" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> shift both ends right until they're equal; that's their common binary prefix. Shift it back left, filling with zeros.</p>

<ol><li>While l ≠ r: shift both right, count shifts.</li><li>Return <code>l &lt;&lt; shifts</code>.</li></ol>

```swift
func rangeBitwiseAnd(_ left: Int, _ right: Int) -> Int {
    var l = left, r = right, shifts = 0
    while l != r {  // strip bits until only the prefix is left
        l >>= 1
        r >>= 1
        shifts += 1
    }
    return l << shifts
}
```

<p class="dsa-note">At most 31 shifts.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Clear right's low bits" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> keep clearing the lowest set bit of <code>right</code> while it's still above <code>left</code>. What remains is the common prefix.</p>

<ol><li>While right &gt; left: <code>right &amp;= right - 1</code>.</li><li>Return right.</li></ol>

```swift
func rangeBitwiseAnd(_ left: Int, _ right: Int) -> Int {
    var r = right
    while r > left {
        r &= r - 1  // drop right's lowest set bit
    }
    return r
}
```

<p class="dsa-note">Loops once per set bit removed.</p><p class="dsa-why"><b>Why only the prefix survives:</b> below the first bit where left and right differ, the range passes through a number with a 0 in every one of those positions (…0111 then …1000). One 0 anywhere makes that bit 0 in the AND.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">left = 5, right = 7 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>l</th><th>r</th><th>Equal?</th><th>shifts</th></tr></thead><tbody><tr><td>101</td><td class=mono>111</td><td class=mono>no</td><td class=mono>0</td></tr><tr><td>010</td><td class=mono>011</td><td class=mono>no</td><td class=mono>1</td></tr><tr class="hit"><td>001</td><td class=mono>001</td><td class=mono>yes → 1 &lt;&lt; 2 = 100 = 4 ✓</td><td class=mono>2</td></tr></tbody></table></div>

<p class="dsa-note">Approach 3 gets there too: 111 → 110 → 100, which is no longer above 101.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>AND every number</td><td>O(right − left)</td><td>O(1)</td><td>Never for large ranges</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Shift to prefix</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Clear right's bits</td><td>O(log n)</td><td>O(1)</td><td>Shorter</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>AND (or OR) over a whole <b>range</b> → only the <b>common binary prefix</b> of the ends matters.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>left == right → left · left = 0 → 0 · ranges crossing a power of two → 0 below that bit.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/number-of-1-bits/">#191 Number of 1 Bits</a> · #2419 Longest Subarray With Maximum Bitwise AND · #1521 Find a Value of a Mysterious Function</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Shift left and right down until equal, then shift back up. Or: while right > left, right &= right − 1. O(log n).</p></div></div>
