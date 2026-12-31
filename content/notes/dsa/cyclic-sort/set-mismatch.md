---
{
 "title": "Set Mismatch",
 "lc": 645,
 "difficulty": "Easy",
 "tags": [
  "XOR split",
  "Math"
 ],
 "chapter": "Cyclic Sort",
 "chapterNum": "09",
 "chapterSlug": "cyclic-sort",
 "hue": "teal",
 "subtopic": "",
 "weight": 3,
 "technique": "XOR, then split by a bit",
 "description": "nums should hold 1…n, but one value was duplicated, replacing another, which is now missing. Return [duplicate, missing].",
 "problem": [
  "<code>nums</code> should hold 1…n, but one value was <b>duplicated</b>, replacing another, which is now <b>missing</b>. Return <code>[duplicate, missing]</code>.",
  "Like a numbered coat-check where one ticket was printed twice and another never printed."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁴; 1 ≤ nums[i] ≤ n."
 ],
 "example": "Input:  [1, 2, 2, 4]\nOutput: [2, 3]\n\nInput:  [1, 1]\nOutput: [1, 2]",
 "exampleNote": "2 appears twice; 3 never appears.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find All Numbers Disappeared in an Array",
  "url": "/notes/dsa/cyclic-sort/find-all-numbers-disappeared-in-an-array/"
 },
 "next": {
  "title": "Find the Duplicate Number",
  "url": "/notes/dsa/cyclic-sort/find-the-duplicate-number/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count each value" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> count every value in an array of size n + 1; count 2 is the duplicate, count 0 is the missing one.</p>

<ol><li><code>count[x] += 1</code>.</li><li>Scan 1…n for counts 2 and 0.</li></ol>

```swift
func findErrorNums(_ nums: [Int]) -> [Int] {
    var count = [Int](repeating: 0, count: nums.count + 1)
    for x in nums { count[x] += 1 }
    var dup = 0, missing = 0
    for v in 1...nums.count {
        if count[v] == 2 { dup = v }
        if count[v] == 0 { missing = v }
    }
    return [dup, missing]
}
```

<p class="dsa-note">Simple and linear; uses n extra slots.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Cyclic sort: the duplicate lands in the missing slot" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> swap each value v to index v − 1. One value has two copies, so one copy can't go home; it ends up in the slot of the missing number.</p>

<ol><li>Swap home unless the home already holds the same value.</li><li>Find the index k with a[k] ≠ k + 1.</li><li>Return [a[k], k + 1].</li></ol>

```swift
func findErrorNums(_ nums: [Int]) -> [Int] {
    var a = nums, i = 0
    while i < a.count {
        let home = a[i] - 1
        if a[home] != a[i] { a.swapAt(i, home) } else { i += 1 }
    }
    let k = a.indices.first { a[$0] != $0 + 1 }!
    return [a[k], k + 1]  // [duplicate, missing]
}
```

<p class="dsa-note">One pass to place, one pass to read.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="XOR, then split by a differing bit" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> XOR all values with 1…n: everything cancels except <code>dup ^ missing</code>. Pick a bit where they differ, split all numbers into two groups by that bit, and XOR each group: one group gives dup, the other missing.</p>

<ol><li><code>x = dup ^ missing</code>.</li><li><code>low = 1 &lt;&lt; x.trailingZeroBitCount</code>.</li><li>XOR each group; the one found in nums is dup.</li></ol>

```swift
func findErrorNums(_ nums: [Int]) -> [Int] {
    var x = 0
    for (i, v) in nums.enumerated() { x ^= v ^ (i + 1) }
    let low = 1 << x.trailingZeroBitCount  // dup, miss differ
    var a = 0, b = 0
    for (i, v) in nums.enumerated() {
        if v & low != 0 { a ^= v } else { b ^= v }
        let k = i + 1
        if k & low != 0 { a ^= k } else { b ^= k }
    }
    return nums.contains(a) ? [a, b] : [b, a]
}
```

<p class="dsa-note">The same split trick as Single Number III.</p><p class="dsa-why"><b>Why does the split work?</b> Inside each group, every value other than dup and missing still appears an even number of times and cancels. The dup appears three times in total (twice in nums, once in 1…n), so it survives like a single value. <b>Maths alternative:</b> the sum and the sum of squares give two equations for dup and missing.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 2, 4]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Computation</th><th>Value</th></tr></thead><tbody><tr><td>1</td><td class=mono>x = (1^2^2^4) ^ (1^2^3^4)</td><td class=mono>1 = 001 (= 2 ^ 3)</td></tr><tr><td>2</td><td class=mono>low = lowest set bit of x</td><td class=mono>001</td></tr><tr><td>3</td><td class=mono>odd group: 1 (nums) and 1, 3 (range) → 1 ^ 1 ^ 3</td><td class=mono>a = 3</td></tr><tr><td>4</td><td class=mono>even group: 2, 2, 4 (nums) and 2, 4 (range)</td><td class=mono>b = 2</td></tr><tr class="hit"><td>5</td><td class=mono>3 isn't in nums → [b, a]</td><td class=mono>[2, 3] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Bit 0 separates 2 (even) from 3 (odd).</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count array</td><td>O(n)</td><td>O(n)</td><td>Clearest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Cyclic sort</td><td>O(n)</td><td>O(1) extra</td><td>The topic's pattern</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>XOR split</td><td>O(n)</td><td>O(1)</td><td>Bit-manipulation answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Values 1…n with one repeated and one missing → <b>cyclic sort</b> (the duplicate sits in the missing slot), or XOR split.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicate next to the missing value ([1, 1] → [1, 2]) · the last pass decides which result is the duplicate · n = 2.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/single-number-iii/">#260 Single Number III</a> · <a href="/notes/dsa/cyclic-sort/missing-number/">#268 Missing Number</a> · <a href="/notes/dsa/cyclic-sort/find-the-duplicate-number/">#287 Find the Duplicate Number</a> · #442 Find All Duplicates</p></div><div class="tk hue-green"><span class="num">In one line</span><p>x = XOR(nums) ^ XOR(1…n) = dup ^ miss. Split everything by x's lowest set bit; XOR each group. The one in nums is dup. O(n), O(1).</p></div></div>
