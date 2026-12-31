---
{
 "title": "Remove Duplicates from Sorted Array",
 "lc": 26,
 "difficulty": "Easy",
 "tags": [
  "Read/write pointer",
  "Sorted input"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Read/Write (in-place partitioning)",
 "weight": 14,
 "technique": "Read/write pointer",
 "description": "nums is sorted. Keep one copy of each value at the front, in order, and return k, the number of unique values. What sits after index k − 1 doesn't matter.",
 "problem": [
  "<code>nums</code> is <b>sorted</b>. Keep one copy of each value at the front, in order, and return <b>k</b>, the number of unique values. What sits after index k − 1 doesn't matter.",
  "Like copying a guest list: you write a name only when it differs from the last name you wrote."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 × 10⁴; −100 ≤ nums[i] ≤ 100.",
  "Sorted in non-decreasing order; do it in place."
 ],
 "example": "Input:  nums = [1, 1, 2]\nOutput: 2, nums = [1, 2, _]\n\nInput:  nums = [0,0,1,1,1,2,2,3,3,4]\nOutput: 5, nums = [0,1,2,3,4, _...]",
 "exampleNote": "Only the first k slots are checked.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Remove Element",
  "url": "/notes/dsa/two-pointers/remove-element/"
 },
 "next": {
  "title": "Remove Duplicates from Sorted Array II",
  "url": "/notes/dsa/two-pointers/remove-duplicates-from-sorted-array-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set, then sort" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> a Set drops duplicates; sorting restores the order. Copy the result back to the front.</p>

<ol><li><code>Set(nums).sorted()</code>.</li><li>Write it into the first slots.</li><li>Return its count.</li></ol>

```swift
func removeDuplicates(_ nums: inout [Int]) -> Int {
    let unique = Set(nums).sorted()
    for (i, x) in unique.enumerated() { nums[i] = x }
    return unique.count
}
```

<p class="dsa-note">Ignores that the input is already sorted.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Build a new array" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> because the input is sorted, a value is new exactly when it differs from the last one kept.</p>

<ol><li>Append x when <code>result.last != x</code>.</li><li>Copy <code>result</code> to the front.</li></ol>

```swift
func removeDuplicates(_ nums: inout [Int]) -> Int {
    var result: [Int] = []
    for x in nums where result.last != x { result.append(x) }
    for (i, x) in result.enumerated() { nums[i] = x }
    return result.count
}
```

<p class="dsa-note">Linear, but uses a second array.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Write pointer, compare with last kept" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> <code>write</code> is the next free slot; <code>nums[write - 1]</code> is the last value kept. Copy <code>nums[read]</code> forward only when it differs.</p>

<ol><li><code>nums[read] != nums[write - 1]</code> → <code>nums[write] = nums[read]</code>.</li><li><code>write += 1</code>.</li><li>Return <code>write</code>.</li></ol>

```swift
func removeDuplicates(_ nums: inout [Int]) -> Int {
    var write = 1  // nums[0] is always kept
    for read in 1..<nums.count where nums[read] != nums[write - 1] {
        nums[write] = nums[read]
        write += 1
    }
    return write
}
```

<p class="dsa-note">Index 0 is always kept, so both pointers start at 1.</p><p class="dsa-why"><b>Why compare with <code>nums[write - 1]</code>?</b> It generalises: to allow at most k copies (#80), compare with <code>nums[write - k]</code> and start both pointers at k.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]</code> · write starts at 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>read</th><th>nums[read]</th><th>last kept</th><th>Action</th><th>write after</th></tr></thead><tbody><tr><td>1</td><td>0</td><td>0</td><td>skip</td><td>1</td></tr><tr><td>2</td><td>1</td><td>0</td><td>nums[1] = 1</td><td>2</td></tr><tr><td>3</td><td>1</td><td>1</td><td>skip</td><td>2</td></tr><tr><td>4</td><td>1</td><td>1</td><td>skip</td><td>2</td></tr><tr><td>5</td><td>2</td><td>1</td><td>nums[2] = 2</td><td>3</td></tr><tr><td>6</td><td>2</td><td>2</td><td>skip</td><td>3</td></tr><tr><td>7</td><td>3</td><td>2</td><td>nums[3] = 3</td><td>4</td></tr><tr><td>8</td><td>3</td><td>3</td><td>skip</td><td>4</td></tr><tr class="hit"><td>9</td><td>4</td><td>3</td><td>nums[4] = 4</td><td>5 → return 5 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Front of the array: [0, 1, 2, 3, 4].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set, then sort</td><td>O(n log n)</td><td>O(n)</td><td>Unsorted input</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Build a new array</td><td>O(n)</td><td>O(n)</td><td>Explaining the idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Write pointer</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Sorted</b> + in place + keep unique → compare each value with the <b>last value kept</b>, not with every earlier value.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 1 · all values equal → 1 · all unique → n (each step copies a value onto itself) · negatives are fine.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/remove-duplicates-from-sorted-array-ii/">#80 Remove Duplicates from Sorted Array II</a> · <a href="/notes/dsa/two-pointers/remove-element/">#27 Remove Element</a> · <a href="/notes/dsa/two-pointers/move-zeroes/">#283 Move Zeroes</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>write = 1. For each read from 1: if nums[read] differs from nums[write − 1], copy it to nums[write] and advance. Return write. O(n), O(1).</p></div></div>
