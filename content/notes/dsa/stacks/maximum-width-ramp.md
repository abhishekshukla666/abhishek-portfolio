---
{
 "title": "Maximum Width Ramp",
 "lc": 962,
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
 "weight": 31,
 "technique": "Candidate starts decrease; scan ends from the right",
 "description": "A ramp is i < j with nums[i] ≤ nums[j]; its width is j − i. Return the widest ramp (0 if none).",
 "problem": [
  "A ramp is i &lt; j with nums[i] ≤ nums[j]; its width is j − i. Return the widest ramp (0 if none).",
  "A start is only useful if it's smaller than every start before it. Those candidates form a decreasing stack; then try ends from the far right."
 ],
 "constraints": [
  "2 ≤ n ≤ 5 · 10⁴."
 ],
 "example": "[6, 0, 8, 2, 1, 5]          → 4\n[9,8,1,0,1,9,4,0,4,1]       → 7",
 "exampleNote": "In the first, i = 1 (0) and j = 5 (5).",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "132 Pattern",
  "url": "/notes/dsa/stacks/132-pattern/"
 },
 "next": {
  "title": "Max Chunks To Make Sorted",
  "url": "/notes/dsa/stacks/max-chunks-to-make-sorted/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> check all i &lt; j.</p>

<ol><li>nums[i] ≤ nums[j] → best = max(best, j − i).</li></ol>

```swift
func maxWidthRamp(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        for j in stride(from: nums.count - 1, to: i + best,
                        by: -1) where nums[i] <= nums[j] {
            best = j - i; break  // widest for this i
        }
    }
    return best
}
```

<p class="dsa-note">2.5 · 10⁹ pairs at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort indices by value" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> in value order, any earlier index (smaller value) can start a ramp to the current one. Track the smallest index seen so far.</p>

<ol><li>Sort indices by (value, index).</li><li>best = max(best, j − minIndex); minIndex = min(minIndex, j).</li></ol>

```swift
func maxWidthRamp(_ nums: [Int]) -> Int {
    let order = nums.indices.sorted {
        (nums[$0], $0) < (nums[$1], $1)
    }
    var best = 0, minIndex = Int.max
    for j in order {
        best = max(best, j - minIndex)
        minIndex = min(minIndex, j)
    }
    return best
}
```

<p class="dsa-note">Ties by index keep equal values valid.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Decreasing stack of starts, ends from the right" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> push i only if nums[i] is smaller than every earlier start. Then walk j from the right: while the top start fits (≤ nums[j]), record the width and pop it, since no further-left j can beat this width for that start.</p>

<ol><li>Pass 1: push strictly smaller values.</li><li>Pass 2 (j from the end): while nums[top] ≤ nums[j]: best = max(best, j − top); pop.</li></ol>

```swift
func maxWidthRamp(_ nums: [Int]) -> Int {
    var stack: [Int] = []  // candidate starts, values falling
    for (i, x) in nums.enumerated()
    where stack.isEmpty || nums[stack.last!] > x {
        stack.append(i)
    }
    var best = 0
    for j in nums.indices.reversed() {
        while let i = stack.last, nums[i] <= nums[j] {
            best = max(best, j - i)
            stack.removeLast()
        }
    }
    return best
}
```

<p class="dsa-note">Each index is pushed and popped once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[6, 0, 8, 2, 1, 5]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Phase</th><th>Detail</th><th>best</th></tr></thead><tbody><tr><td>Starts</td><td class=mono>indices 0 (6), 1 (0)</td><td class=mono></td></tr><tr><td>j = 5 (5)</td><td class=mono>1 (0) ≤ 5 → width 4, pop</td><td class=mono>4</td></tr><tr><td>j = 4…2</td><td class=mono>6 &gt; values until j = 2 (8)</td><td class=mono></td></tr><tr class="hit"><td>j = 2 (8)</td><td class=mono>0 (6) ≤ 8 → width 2</td><td class=mono>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort indices</td><td>O(n log n)</td><td>O(n)</td><td>Neat idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack + right scan</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Maximise j − i subject to a[i] ≤ a[j] → <b>decreasing stack of starts</b>, then ends from the right.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Strictly decreasing (0) · all equal (n − 1) · n = 2.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1124 Longest Well-Performing Interval · <a href="/notes/dsa/stacks/132-pattern/">#456 132 Pattern</a> · <a href="/notes/dsa/stacks/daily-temperatures/">#739 Daily Temperatures</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Push i if smaller than every earlier start; from the right, pop starts ≤ nums[j], best = j − i.</p></div></div>
