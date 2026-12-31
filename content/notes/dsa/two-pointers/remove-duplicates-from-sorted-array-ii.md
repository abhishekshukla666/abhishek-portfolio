---
{
 "title": "Remove Duplicates from Sorted Array II",
 "lc": 80,
 "difficulty": "Medium",
 "tags": [
  "Read/write pointer",
  "At most k"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Read/Write (in-place partitioning)",
 "weight": 15,
 "technique": "Compare with nums[write − 2]",
 "description": "nums is sorted. Keep each value at most twice, in order, at the front, and return how many values were kept.",
 "problem": [
  "<code>nums</code> is sorted. Keep each value <b>at most twice</b>, in order, at the front, and return how many values were kept.",
  "Like a guest list that allows each family at most two tickets: copy a name only if the list doesn't already end with two of it."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 × 10⁴; sorted non-decreasing.",
  "In place, O(1) extra space."
 ],
 "example": "Input:  [1, 1, 1, 2, 2, 3]\nOutput: 5, nums = [1, 1, 2, 2, 3, _]\n\nInput:  [0,0,1,1,1,1,2,3,3]\nOutput: 7",
 "exampleNote": "The third 1 is dropped; everything else stays.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Remove Duplicates from Sorted Array",
  "url": "/notes/dsa/two-pointers/remove-duplicates-from-sorted-array/"
 },
 "next": {
  "title": "String Compression",
  "url": "/notes/dsa/two-pointers/string-compression/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Measure each run, rebuild" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> find each run of equal values and keep <code>min(2, run length)</code> copies in a new array.</p>

<ol><li>Find the run <code>i..&lt;j</code>.</li><li>Append min(2, j − i) copies.</li><li>Copy back.</li></ol>

```swift
func removeDuplicates(_ nums: inout [Int]) -> Int {
    var kept: [Int] = []
    var i = 0
    while i < nums.count {
        var j = i
        while j < nums.count && nums[j] == nums[i] { j += 1 }
        kept += Array(repeating: nums[i], count: min(2, j - i))
        i = j
    }
    for (k, x) in kept.enumerated() { nums[k] = x }
    return kept.count
}
```

<p class="dsa-note">Clear, but not in place.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Write pointer + run counter" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> track how long the current run is. Copy a value forward only while its run is at most 2.</p>

<ol><li>Same as previous → run += 1; else run = 1.</li><li><code>run &lt;= 2</code> → write it.</li></ol>

```swift
func removeDuplicates(_ nums: inout [Int]) -> Int {
    var write = 0, run = 0
    for read in nums.indices {
        let same = read > 0 && nums[read] == nums[read - 1]
        run = same ? run + 1 : 1
        if run <= 2 {
            nums[write] = nums[read]
            write += 1
        }
    }
    return write
}
```

<p class="dsa-note">Works, but needs the extra counter.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Compare with nums[write − 2]" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the array is sorted, so if the new value equals the value two slots back in the kept part, there are already two copies. Otherwise keep it.</p>

<ol><li><code>write &lt; 2</code> → always keep.</li><li><code>nums[read] != nums[write - 2]</code> → keep.</li><li>Return <code>write</code>.</li></ol>

```swift
func removeDuplicates(_ nums: inout [Int]) -> Int {
    var write = 0
    for read in nums.indices
    where write < 2 || nums[read] != nums[write - 2] {
        nums[write] = nums[read]
        write += 1
    }
    return write
}
```

<p class="dsa-note">Change the 2 to k for "at most k copies".</p><p class="dsa-why"><b>Swift trap:</b> writing <code>for x in nums</code> and assigning <code>nums[write] = x</code> inside the loop makes the loop hold its own reference to the buffer, so the first write triggers a <b>full copy-on-write</b>: O(n) extra memory. Loop over <code>nums.indices</code> instead.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 1, 1, 2, 2, 3]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>read</th><th>nums[read]</th><th>nums[write − 2]</th><th>Action</th><th>write after</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>— (write &lt; 2)</td><td>keep</td><td>1</td></tr><tr><td>1</td><td>1</td><td>— (write &lt; 2)</td><td>keep</td><td>2</td></tr><tr><td>2</td><td>1</td><td>1</td><td>skip</td><td>2</td></tr><tr><td>3</td><td>2</td><td>1</td><td>keep → nums[2] = 2</td><td>3</td></tr><tr><td>4</td><td>2</td><td>1</td><td>keep → nums[3] = 2</td><td>4</td></tr><tr class="hit"><td>5</td><td>3</td><td>2</td><td>keep → nums[4] = 3</td><td>5 ✓</td></tr></tbody></table></div>

<p class="dsa-note">At read = 4, nums[write − 2] is nums[2], which was just overwritten with 2... wait, write is 3 there, so it compares with nums[1] = 1 and keeps the second 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Measure runs, rebuild</td><td>O(n)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Run counter</td><td>O(n)</td><td>O(1)</td><td>Works for any k too</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Compare with write − 2</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sorted + in place + <b>at most k copies</b> → compare with <code>nums[write - k]</code>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n ≤ 2 → n · all values equal → 2 · iterate <code>indices</code>, not values, to avoid a copy-on-write.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/remove-duplicates-from-sorted-array/">#26 Remove Duplicates from Sorted Array</a> · <a href="/notes/dsa/two-pointers/remove-element/">#27 Remove Element</a> · <a href="/notes/dsa/two-pointers/move-zeroes/">#283 Move Zeroes</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Keep nums[read] if write < 2 or it differs from nums[write − 2]; copy it to write. O(n), O(1). k copies → write − k.</p></div></div>
