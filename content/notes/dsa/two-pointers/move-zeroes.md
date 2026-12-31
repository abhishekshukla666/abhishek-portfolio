---
{
 "title": "Move Zeroes",
 "lc": 283,
 "difficulty": "Easy",
 "tags": [
  "Read/write pointer",
  "In place"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Read/Write (in-place partitioning)",
 "weight": 12,
 "technique": "Read/write pointer",
 "description": "Move every 0 to the end of nums. Keep the non-zero values in their original order, and do it in place, without copying the array.",
 "problem": [
  "Move every <code>0</code> to the <b>end</b> of <code>nums</code>. Keep the non-zero values in their <b>original order</b>, and do it <b>in place</b>, without copying the array.",
  "Like a queue where everyone holding a zero ticket steps to the back, and everyone else keeps their place in line."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; values fit in a 32-bit Int.",
  "Follow-up: keep the number of operations small."
 ],
 "example": "Input:  nums = [0, 1, 0, 3, 12]\nOutput: [1, 3, 12, 0, 0]\n\nInput:  nums = [0]\nOutput: [0]",
 "exampleNote": "1, 3, 12 keep their order; only the zeros move.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Trapping Rain Water",
  "url": "/notes/dsa/two-pointers/trapping-rain-water/"
 },
 "next": {
  "title": "Remove Element",
  "url": "/notes/dsa/two-pointers/remove-element/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Copy into a new array" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> collect the non-zero values in a new array, pad it with zeros, then copy it back.</p>

<ol><li>Append each non-zero to <code>result</code>.</li><li>Fill the rest with zeros.</li><li><code>nums = result</code>.</li></ol>

```swift
func moveZeroes(_ nums: inout [Int]) {
    var result: [Int] = []
    result.reserveCapacity(nums.count)
    for num in nums where num != 0 {
        result.append(num)
    }
    let zeros = nums.count - result.count
    result += Array(repeating: 0, count: zeros)
    nums = result
}
```

<p class="dsa-note">Correct, but it breaks the in-place rule.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Swap into the write slot" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> <code>write</code> marks the next slot for a non-zero; <code>read</code> scans everything. Each non-zero is swapped into <code>write</code>, so zeros drift back on their own.</p>

<ol><li>On a non-zero → <code>swapAt(write, read)</code>.</li><li><code>write += 1</code>.</li></ol>

```swift
func moveZeroes(_ nums: inout [Int]) {
    var write = 0  // next slot for a non-zero
    for read in nums.indices where nums[read] != 0 {
        nums.swapAt(write, read)
        write += 1
    }
}
```

<p class="dsa-note"><b>Invariant:</b> <code>nums[0..&lt;write]</code> holds the non-zeros in order; <code>nums[write..&lt;read]</code> holds only zeros.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Swap only when needed" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> same scan, but skip the swap when <code>read == write</code>. Leading non-zeros are already in place, so no memory writes are wasted on them.</p>

<ol><li>Non-zero and <code>read != write</code> → swap.</li><li>Non-zero → <code>write += 1</code>.</li></ol>

```swift
func moveZeroes(_ nums: inout [Int]) {
    var write = 0
    for read in nums.indices where nums[read] != 0 {
        if read != write {
            nums.swapAt(write, read)  // skip no-op swaps
        }
        write += 1
    }
}
```

<p class="dsa-note">An array with no zeros gets zero writes.</p><p class="dsa-why"><b>Staff-level point:</b> Swift's <code>swapAt</code> already returns early when both indices are equal, so in Swift Approaches 2 and 3 do the same number of writes. Say this in an real-world; the explicit check still documents intent and matters in languages whose swap has no guard.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[0, 1, 0, 3, 12]</code> · each row shows the array before that step's action.</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>read</th><th>write</th><th>Array and pointers</th><th>Action</th></tr></thead><tbody><tr><td><b>Step 1</b></td><td>0</td><td>0</td><td><span class="mini"><span class="cell"><i class="w">write</i><span class="c cur">0</span><i class="r">read</i></span><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">0</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">12</span><i class="r"></i></span></span></td><td><span class="mono">nums[0] = 0 → skip</span><br><span class="sub">write stays 0</span></td></tr><tr><td><b>Step 2</b></td><td>1</td><td>0</td><td><span class="mini"><span class="cell"><i class="w">write</i><span class="c z">0</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c cur">1</span><i class="r">read</i></span><span class="cell"><i class="w"></i><span class="c ">0</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">12</span><i class="r"></i></span></span></td><td><span class="mono">swapAt(0, 1)</span><br><span class="sub">write 0 → 1</span></td></tr><tr><td><b>Step 3</b></td><td>2</td><td>1</td><td><span class="mini"><span class="cell"><i class="w"></i><span class="c set">1</span><i class="r"></i></span><span class="cell"><i class="w">write</i><span class="c z">0</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c cur">0</span><i class="r">read</i></span><span class="cell"><i class="w"></i><span class="c ">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">12</span><i class="r"></i></span></span></td><td><span class="mono">nums[2] = 0 → skip</span><br><span class="sub">write stays 1</span></td></tr><tr><td><b>Step 4</b></td><td>3</td><td>1</td><td><span class="mini"><span class="cell"><i class="w"></i><span class="c set">1</span><i class="r"></i></span><span class="cell"><i class="w">write</i><span class="c z">0</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c z">0</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c cur">3</span><i class="r">read</i></span><span class="cell"><i class="w"></i><span class="c ">12</span><i class="r"></i></span></span></td><td><span class="mono">swapAt(1, 3)</span><br><span class="sub">write 1 → 2</span></td></tr><tr><td><b>Step 5</b></td><td>4</td><td>2</td><td><span class="mini"><span class="cell"><i class="w"></i><span class="c set">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">3</span><i class="r"></i></span><span class="cell"><i class="w">write</i><span class="c z">0</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c z">0</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c cur">12</span><i class="r">read</i></span></span></td><td><span class="mono">swapAt(2, 4)</span><br><span class="sub">write 2 → 3</span></td></tr><tr class="hit"><td><b>Done</b></td><td>5</td><td>3</td><td><span class="mini"><span class="cell"><i class="w"></i><span class="c set">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">12</span><i class="r"></i></span><span class="cell"><i class="w">write</i><span class="c z">0</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c z">0</span><i class="r"></i></span></span></td><td><span class="mono">[1, 3, 12, 0, 0] ✓</span><br><span class="sub">read ran past the end</span></td></tr></tbody></table></div>

<p class="dsa-note">Everything left of <code>write</code> (index 3) is non-zero and in order; everything from <code>write</code> on is zero.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Writes</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Extra array</td><td>O(n)</td><td>O(n)</td><td>Always n</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Swap into write slot</td><td>O(n)</td><td>O(1)</td><td>2 per non-zero (unguarded swap)</td><td>Clear in-place answer</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Swap only when needed</td><td>O(n)</td><td>O(1)</td><td>2 per non-zero that sits after a zero</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"In place" + "keep relative order" + "split into two groups" → a <b>slow write pointer</b> and a <b>fast read pointer</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All zeros → no swaps · no zeros → no writes in Approach 3 · one element → unchanged · negatives are non-zero (check <code>!= 0</code>) · <code>nums.filter</code> + zeros allocates a new array: Approach 1 in disguise.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/remove-element/">#27 Remove Element</a> · <a href="/notes/dsa/two-pointers/remove-duplicates-from-sorted-array/">#26 Remove Duplicates from Sorted Array</a> · <a href="/notes/dsa/two-pointers/sort-colors/">#75 Sort Colors</a> · #905 Sort Array By Parity</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Slow <code>write</code> pointer for the next non-zero slot, fast <code>read</code> pointer scans. On a non-zero, swap into <code>write</code> (skip if same index) and advance. O(n) time, O(1) space, order kept.</p></div></div>
