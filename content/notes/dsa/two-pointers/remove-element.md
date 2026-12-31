---
{
 "title": "Remove Element",
 "lc": 27,
 "difficulty": "Easy",
 "tags": [
  "Read/write pointer",
  "Swap with end"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Read/Write (in-place partitioning)",
 "weight": 13,
 "technique": "Write pointer or swap with end",
 "description": "Remove every occurrence of val in place and return k, the number of values left. The first k slots must hold them; their order doesn't matter.",
 "problem": [
  "Remove every occurrence of <code>val</code> <b>in place</b> and return <b>k</b>, the number of values left. The first k slots must hold them; their order doesn't matter.",
  "Like clearing one colour of marbles out of a tray: either slide the keepers left, or drop a marble from the end into each gap."
 ],
 "constraints": [
  "0 ≤ n ≤ 100; 0 ≤ nums[i], val ≤ 100.",
  "Order of the kept values may change."
 ],
 "example": "Input:  nums = [3, 2, 2, 3], val = 3\nOutput: 2, nums = [2, 2, _, _]\n\nInput:  nums = [0,1,2,2,3,0,4,2], val = 2\nOutput: 5",
 "exampleNote": "Only the first k slots are checked.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Move Zeroes",
  "url": "/notes/dsa/two-pointers/move-zeroes/"
 },
 "next": {
  "title": "Remove Duplicates from Sorted Array",
  "url": "/notes/dsa/two-pointers/remove-duplicates-from-sorted-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Filter, then copy back" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> build the kept values with <code>filter</code>, write them to the front, return their count.</p>

<ol><li><code>kept = nums.filter { $0 != val }</code>.</li><li>Copy to the front.</li></ol>

```swift
func removeElement(_ nums: inout [Int], _ val: Int) -> Int {
    let kept = nums.filter { $0 != val }
    for (i, x) in kept.enumerated() { nums[i] = x }
    return kept.count
}
```

<p class="dsa-note">Not in place.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Read/write pointer" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> copy every value that isn't <code>val</code> to <code>write</code>. Keeps the original order.</p>

<ol><li><code>nums[read] != val</code> → <code>nums[write] = nums[read]</code>.</li><li><code>write += 1</code>; return write.</li></ol>

```swift
func removeElement(_ nums: inout [Int], _ val: Int) -> Int {
    var write = 0
    for read in nums.indices where nums[read] != val {
        nums[write] = nums[read]
        write += 1
    }
    return write
}
```

<p class="dsa-note">Writes every kept value, even when val is rare.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Swap with the end" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> when <code>nums[i] == val</code>, overwrite it with the last live value and shrink the array by one. Check index i again, because the value pulled in might also be <code>val</code>.</p>

<ol><li><code>nums[i] == val</code> → <code>nums[i] = nums[n - 1]</code>, n −= 1.</li><li>Else i += 1.</li><li>Return n.</li></ol>

```swift
func removeElement(_ nums: inout [Int], _ val: Int) -> Int {
    var i = 0, n = nums.count
    while i < n {
        if nums[i] == val {
            nums[i] = nums[n - 1]  // pull in the last value
            n -= 1                 // re-check index i
        } else {
            i += 1
        }
    }
    return n
}
```

<p class="dsa-note">Writes only as many times as val appears; order is not kept.</p><p class="dsa-why"><b>Swift detail:</b> <code>nums.removeAll { $0 == val }; return nums.count</code> also passes. It works in place in O(n), but it changes the array's count; mention that the judge only reads the first k slots.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[3, 2, 2, 3]</code>, val = 3 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>nums[i]</th><th>Action</th><th>Live part</th><th>n</th></tr></thead><tbody><tr><td>0</td><td class=mono>3</td><td class=mono>pull in last (3)</td><td class=mono>[3, 2, 2]</td><td class=mono>3</td></tr><tr><td>0</td><td class=mono>3</td><td class=mono>pull in last (2)</td><td class=mono>[2, 2]</td><td class=mono>2</td></tr><tr><td>0</td><td class=mono>2</td><td class=mono>keep → i = 1</td><td class=mono>[2, 2]</td><td class=mono>2</td></tr><tr class="hit"><td>1</td><td class=mono>2</td><td class=mono>keep → i = 2 = n, stop</td><td class=mono>[2, 2]</td><td class=mono>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Index 0 is checked twice in a row: the first pulled-in value was another 3.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Filter + copy</td><td>O(n)</td><td>O(n)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Read/write pointer</td><td>O(n)</td><td>O(1)</td><td>Order must be kept</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Swap with end</td><td>O(n)</td><td>O(1)</td><td>Order doesn't matter, val is rare</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Remove items in place, <b>order kept</b> → read/write pointer. <b>Order free</b> → fill each gap from the end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty array → 0 · every value equals val → 0 · val not present → n · re-check index i after pulling in a value.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/remove-duplicates-from-sorted-array/">#26 Remove Duplicates from Sorted Array</a> · <a href="/notes/dsa/two-pointers/move-zeroes/">#283 Move Zeroes</a> · <a href="/notes/dsa/two-pointers/remove-duplicates-from-sorted-array-ii/">#80 Remove Duplicates II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Ordered: copy non-val to write. Unordered: on val, nums[i] = nums[n − 1], n −= 1, re-check i. O(n), O(1).</p></div></div>
