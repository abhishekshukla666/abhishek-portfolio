---
{
 "title": "Shortest Unsorted Continuous Subarray",
 "lc": 581,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Two scans"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 33,
 "technique": "Last index below the max, first above the min",
 "description": "Find the shortest subarray that, if sorted, makes the whole array sorted. Return its length.",
 "problem": [
  "Find the shortest subarray that, if sorted, makes the whole array sorted. Return its length.",
  "An element is out of place if something bigger comes before it, or something smaller comes after it. The window spans the outermost such elements."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴.",
  "Follow-up: O(n)."
 ],
 "example": "[2, 6, 4, 8, 10, 9, 15] → 5\n[1, 2, 3, 4]            → 0\n[1]                     → 0",
 "exampleNote": "Sorting [6, 4, 8, 10, 9] fixes everything.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Max Chunks To Make Sorted",
  "url": "/notes/dsa/stacks/max-chunks-to-make-sorted/"
 },
 "next": {
  "title": "Next Greater Node In Linked List",
  "url": "/notes/dsa/stacks/next-greater-node-in-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort a copy, compare" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> positions that differ from the sorted array must be inside the window.</p>

<ol><li>s = sorted.</li><li>First and last i with nums[i] ≠ s[i].</li></ol>

```swift
func findUnsortedSubarray(_ nums: [Int]) -> Int {
    let s = nums.sorted()
    let diff = nums.indices.filter { nums[$0] != s[$0] }
    guard let l = diff.first, let r = diff.last else { return 0 }
    return r - l + 1
}
```

<p class="dsa-note">Simple, but sorting is more than needed.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Stacks find where each side must start" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> left to right with an increasing stack: anything popped is out of place, and the smallest popped index is the left edge. Right to left with a decreasing stack gives the right edge.</p>

<ol><li>Forward: pop while nums[top] &gt; nums[i]; left = min(left, popped).</li><li>Backward: pop while nums[top] &lt; nums[i]; right = max(right, popped).</li></ol>

```swift
func findUnsortedSubarray(_ nums: [Int]) -> Int {
    var left = nums.count, right = -1, stack: [Int] = []
    for i in nums.indices {
        while let t = stack.last, nums[t] > nums[i] {
            left = min(left, stack.removeLast())
        }
        stack.append(i)
    }
    stack.removeAll()
    for i in nums.indices.reversed() {
        while let t = stack.last, nums[t] < nums[i] {
            right = max(right, stack.removeLast())
        }
        stack.append(i)
    }
    return right > left ? right - left + 1 : 0
}
```

<p class="dsa-note">Each index is pushed and popped at most once per pass.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Running max from the left, running min from the right" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> going right, the last i with nums[i] &lt; max so far is the right edge. Going left, the last j with nums[j] &gt; min so far is the left edge. Do both in one loop.</p>

<ol><li>maxSeen from the left; nums[i] &lt; maxSeen → end = i.</li><li>minSeen from the right; nums[j] &gt; minSeen → start = j.</li><li>end == −1 → 0.</li></ol>

```swift
func findUnsortedSubarray(_ nums: [Int]) -> Int {
    let n = nums.count
    var maxSeen = Int.min, minSeen = Int.max
    var end = -1, start = 0
    for i in 0..<n {
        maxSeen = max(maxSeen, nums[i])
        if nums[i] < maxSeen { end = i }  // bigger value before
        let j = n - 1 - i
        minSeen = min(minSeen, nums[j])
        if nums[j] > minSeen { start = j }  // smaller value after
    }
    return end == -1 ? 0 : end - start + 1
}
```

<p class="dsa-note">Only two numbers of state per direction.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[2, 6, 4, 8, 10, 9, 15]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Direction</th><th>Out of place</th><th>Edge</th></tr></thead><tbody><tr><td>Left → right (max)</td><td class=mono>4 (max 6), 9 (max 10)</td><td class=mono>end = 5</td></tr><tr><td>Right → left (min)</td><td class=mono>10 (min 9), 8? no, 6 (min 4)</td><td class=mono>start = 1</td></tr><tr class="hit"><td>Length</td><td class=mono>5 − 1 + 1</td><td class=mono>5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort + compare</td><td>O(n log n)</td><td>O(n)</td><td>Simplest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Two stacks</td><td>O(n)</td><td>O(n)</td><td>Shows the edges</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Running max / min</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Smallest window to sort → right edge = last value <b>below the running max</b>; left edge = last value <b>above the running min</b> from the right.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already sorted (0) · reversed (n) · duplicates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/max-chunks-to-make-sorted/">#769 Max Chunks To Make Sorted</a> · #1574 Shortest Subarray to be Removed to Make Array Sorted</p></div><div class="tk hue-green"><span class="num">In one line</span><p>end = last i below max-so-far; start = last j above min-so-far from the right; end − start + 1.</p></div></div>
