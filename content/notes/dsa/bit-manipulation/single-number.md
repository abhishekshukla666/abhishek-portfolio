---
{
 "title": "Single Number",
 "lc": 136,
 "difficulty": "Easy",
 "tags": [
  "XOR",
  "Pairs cancel"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "XOR tricks",
 "weight": 1,
 "technique": "XOR everything",
 "description": "Every value appears twice except one. Find the one, in O(n) time and O(1) extra space.",
 "problem": [
  "Every value appears <b>twice</b> except one. Find the one, in O(n) time and O(1) extra space.",
  "Like socks out of the dryer: pair them all up, and the one without a partner is left over."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 × 10⁴; −3 × 10⁴ ≤ nums[i] ≤ 3 × 10⁴.",
  "Exactly one value appears once."
 ],
 "example": "Input:  [2, 2, 1]\nOutput: 1\n\nInput:  [4, 1, 2, 1, 2]\nOutput: 4",
 "exampleNote": "1 ^ 1 and 2 ^ 2 cancel to 0, leaving 4.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Single Number II",
  "url": "/notes/dsa/bit-manipulation/single-number-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count each value" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each value, count it with a second scan; the one with count 1 is the answer.</p>

<ol><li>For each x, count matches.</li><li>count == 1 → return x.</li></ol>

```swift
func singleNumber(_ nums: [Int]) -> Int {
    for x in nums {
        var count = 0
        for y in nums where y == x { count += 1 }
        if count == 1 { return x }
    }
    return -1  // unreachable for valid input
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Toggle in a Set" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> insert a value the first time you see it, remove it the second time. Only the single value stays.</p>

<ol><li><code>remove(x) == nil</code> → insert it.</li><li>Return the one value left.</li></ol>

```swift
func singleNumber(_ nums: [Int]) -> Int {
    var seen = Set<Int>()
    for x in nums {
        if seen.remove(x) == nil { seen.insert(x) }  // toggle
    }
    return seen.first!
}
```

<p class="dsa-note">Linear, but up to n/2 values in the Set at once.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="XOR everything" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> XOR is like the Set toggle, done bit by bit: <code>x ^ x = 0</code>, <code>x ^ 0 = x</code>, and order doesn't matter. Every pair cancels, leaving the single value.</p>

<ol><li><code>nums.reduce(0, ^)</code>.</li></ol>

```swift
func singleNumber(_ nums: [Int]) -> Int {
    nums.reduce(0, ^)  // pairs cancel: x ^ x = 0
}
```

<p class="dsa-note">One pass, one variable.</p><p class="dsa-why"><b>Why does order not matter?</b> XOR is commutative and associative, so 4 ^ 1 ^ 2 ^ 1 ^ 2 = 4 ^ (1 ^ 1) ^ (2 ^ 2) = 4 ^ 0 ^ 0. Negative numbers work too: their bit patterns cancel just the same.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[4, 1, 2, 1, 2]</code> · approach 3, low 3 bits shown</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>x in binary</th><th>result after ^= x</th><th>result</th></tr></thead><tbody><tr><td>4</td><td>100</td><td>100</td><td>4</td></tr><tr><td>1</td><td>001</td><td>101</td><td>5</td></tr><tr><td>2</td><td>010</td><td>111</td><td>7</td></tr><tr><td>1</td><td>001</td><td>110</td><td>6</td></tr><tr class="hit"><td>2</td><td>010</td><td>100</td><td>4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each bit flips on and back off for a pair; only 4's bit stays on.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count each value</td><td>O(n²)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Set toggle</td><td>O(n)</td><td>O(n)</td><td>Explains the idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>XOR</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Everything appears twice except…" → <b>XOR</b> cancels the pairs.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One element → itself · negative values · the single value can be 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/single-number-ii/">#137 Single Number II</a> · <a href="/notes/dsa/bit-manipulation/single-number-iii/">#260 Single Number III</a> · <a href="/notes/dsa/cyclic-sort/missing-number/">#268 Missing Number</a> · #389 Find the Difference</p></div><div class="tk hue-green"><span class="num">In one line</span><p>XOR all values; pairs cancel (x ^ x = 0), the single one remains. O(n), O(1).</p></div></div>
