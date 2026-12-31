---
{
 "title": "Sort Colors",
 "lc": 75,
 "difficulty": "Medium",
 "tags": [
  "Dutch national flag",
  "Three pointers"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Read/Write (in-place partitioning)",
 "weight": 17,
 "technique": "low / mid / high partition",
 "description": "nums holds only 0, 1 and 2 (red, white, blue). Sort it in place, without the library sort, ideally in one pass.",
 "problem": [
  "<code>nums</code> holds only 0, 1 and 2 (red, white, blue). Sort it <b>in place</b>, without the library sort, ideally in one pass.",
  "Like sorting a queue of red, white and blue cards: reds go to the front, blues to the back, and whites end up in the middle by themselves."
 ],
 "constraints": [
  "1 ≤ n ≤ 300; nums[i] ∈ {0, 1, 2}.",
  "Follow-up: one pass, O(1) extra space."
 ],
 "example": "Input:  [2, 0, 2, 1, 1, 0]\nOutput: [0, 0, 1, 1, 2, 2]\n\nInput:  [2, 0, 1]\nOutput: [0, 1, 2]",
 "exampleNote": "Only three distinct values, so counting or partitioning beats comparison sorting.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "String Compression",
  "url": "/notes/dsa/two-pointers/string-compression/"
 },
 "next": {
  "title": "Merge Sorted Array",
  "url": "/notes/dsa/two-pointers/merge-sorted-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Library sort" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> just sort. It works, but it's exactly what the problem asks you not to do.</p>

<ol><li><code>nums.sort()</code>.</li></ol>

```swift
func sortColors(_ nums: inout [Int]) {
    nums.sort()
}
```

<p class="dsa-note">Ignores that there are only three values.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Count, then overwrite" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> count the 0s, 1s and 2s in one pass, then write that many of each in a second pass.</p>

<ol><li>count[v] += 1.</li><li>Rewrite the array: count[0] zeros, then ones, then twos.</li></ol>

```swift
func sortColors(_ nums: inout [Int]) {
    var count = [0, 0, 0]
    for x in nums { count[x] += 1 }
    var i = 0
    for v in 0...2 {
        for _ in 0..<count[v] {
            nums[i] = v
            i += 1
        }
    }
}
```

<p class="dsa-note">Two passes; fine unless one pass is required.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Dutch national flag: low, mid, high" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep three regions: [0, low) are 0s, [low, mid) are 1s, (high, end] are 2s, and [mid, high] is unknown. Look at nums[mid]: a 0 swaps to low, a 2 swaps to high, a 1 stays.</p>

<ol><li>0 → swap with low; low += 1, mid += 1.</li><li>1 → mid += 1.</li><li>2 → swap with high; high −= 1 (don't move mid).</li></ol>

```swift
func sortColors(_ nums: inout [Int]) {
    var low = 0, mid = 0, high = nums.count - 1
    while mid <= high {
        switch nums[mid] {
        case 0:
            nums.swapAt(low, mid)
            low += 1; mid += 1
        case 1:
            mid += 1
        default:  // 2
            nums.swapAt(mid, high)
            high -= 1  // the swapped-in value is unchecked
        }
    }
}
```

<p class="dsa-note">One pass, every element looked at once or twice.</p><p class="dsa-why"><b>Why mid stays after swapping a 2?</b> The value that came from high hasn't been looked at yet. After swapping a 0, the value from low is already known to be a 1 (or it's mid itself), so mid can move on.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[2, 0, 2, 1, 1, 0]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>low, mid, high</th><th>nums[mid]</th><th>Action</th><th>nums after</th></tr></thead><tbody><tr><td>0, 0, 5</td><td class=mono>2</td><td class=mono>swap mid ↔ high; high = 4</td><td class=mono>[0, 0, 2, 1, 1, 2]</td></tr><tr><td>0, 0, 4</td><td class=mono>0</td><td class=mono>swap low ↔ mid; both + 1</td><td class=mono>[0, 0, 2, 1, 1, 2]</td></tr><tr><td>1, 1, 4</td><td class=mono>0</td><td class=mono>swap; both + 1</td><td class=mono>[0, 0, 2, 1, 1, 2]</td></tr><tr><td>2, 2, 4</td><td class=mono>2</td><td class=mono>swap mid ↔ high; high = 3</td><td class=mono>[0, 0, 1, 1, 2, 2]</td></tr><tr><td>2, 2, 3</td><td class=mono>1</td><td class=mono>mid = 3</td><td class=mono>same</td></tr><tr class="hit"><td>2, 3, 3</td><td class=mono>1</td><td class=mono>mid = 4 &gt; high → done</td><td class=mono>[0, 0, 1, 1, 2, 2] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Row 1 shows why mid stays: the 0 swapped in from the end is checked on the next step.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Library sort</td><td>O(n log n)</td><td>O(n)</td><td>Not allowed here</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Count + overwrite</td><td>O(n)</td><td>O(1)</td><td>Two passes are fine</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dutch national flag</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Partition into <b>three groups</b> in one pass → low / mid / high pointers (Dijkstra's Dutch national flag).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All one colour · already sorted · reversed · n = 1 · don't advance mid after swapping with high.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/move-zeroes/">#283 Move Zeroes</a> · #905 Sort Array By Parity · #2161 Partition Array According to Given Pivot</p></div><div class="tk hue-green"><span class="num">In one line</span><p>low = mid = 0, high = n − 1. While mid ≤ high: 0 → swap low, both ++; 1 → mid++; 2 → swap high, high−−.</p></div></div>
