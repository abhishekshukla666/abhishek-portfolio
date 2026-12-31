---
{
 "title": "Max Consecutive Ones",
 "lc": 485,
 "difficulty": "Easy",
 "tags": [
  "Running count",
  "One pass"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Traversal and counting",
 "weight": 1,
 "technique": "Running count, reset on 0",
 "description": "nums holds only 0s and 1s. Return the length of the longest run of consecutive 1s.",
 "problem": [
  "<code>nums</code> holds only 0s and 1s. Return the length of the <b>longest run of consecutive 1s</b>.",
  "Like counting your longest streak of workout days on a calendar: the streak grows on each 1 and breaks on a 0."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; each value is 0 or 1."
 ],
 "example": "Input:  [1, 1, 0, 1, 1, 1]\nOutput: 3\n\nInput:  [1, 0, 1, 1, 0, 1]\nOutput: 2",
 "exampleNote": "The last three 1s form the longest run.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Length of Last Word",
  "url": "/notes/dsa/arrays-and-strings-basics/length-of-last-word/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Measure a run from every index" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each index, walk right while the values are 1 and record the length.</p>

<ol><li>For each start i.</li><li>Walk j while <code>nums[j] == 1</code>.</li><li><code>best = max(best, j - i)</code>.</li></ol>

```swift
func findMaxConsecutiveOnes(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        var j = i
        while j < nums.count && nums[j] == 1 { j += 1 }
        best = max(best, j - i)
    }
    return best
}
```

<p class="dsa-note">All 1s costs n²/2 steps.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Split on zeros" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> splitting on 0 leaves exactly the runs of 1s. The longest piece is the answer.</p>

<ol><li><code>split(separator: 0)</code>.</li><li>Max of the piece lengths, or 0.</li></ol>

```swift
func findMaxConsecutiveOnes(_ nums: [Int]) -> Int {
    nums.split(separator: 0).map(\.count).max() ?? 0
}
```

<p class="dsa-note">A neat one-liner; the split creates slices for every run.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Running count" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep the length of the current run: +1 on a 1, reset to 0 on a 0. Track the best seen.</p>

<ol><li><code>run = x == 1 ? run + 1 : 0</code>.</li><li><code>best = max(best, run)</code>.</li></ol>

```swift
func findMaxConsecutiveOnes(_ nums: [Int]) -> Int {
    var run = 0, best = 0
    for x in nums {
        run = (x == 1) ? run + 1 : 0
        best = max(best, run)
    }
    return best
}
```

<p class="dsa-note">One pass, two variables.</p><p class="dsa-why"><b>Swift detail:</b> <code>split</code> returns <code>ArraySlice</code> views, not copies of the numbers, but it still allocates an array of slices. The running count allocates nothing.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 1, 0, 1, 1, 1]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>run</th><th>best</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>1</td><td>1</td></tr><tr><td>1</td><td>1</td><td>2</td><td>2</td></tr><tr><td>2</td><td>0</td><td>0</td><td>2</td></tr><tr><td>3</td><td>1</td><td>1</td><td>2</td></tr><tr><td>4</td><td>1</td><td>2</td><td>2</td></tr><tr class="hit"><td>5</td><td>1</td><td>3</td><td>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The 0 at index 2 resets the run; best keeps the earlier 2 until the run passes it.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Run from every index</td><td>O(n²)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Split on zeros</td><td>O(n)</td><td>O(n)</td><td>Quick Swift one-liner</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Running count</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Longest run of X" → a <b>running counter</b> that resets when the run breaks.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All zeros → 0 · all ones → n · a run at the very end must still update best (it does: best updates every step).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#487 Max Consecutive Ones II · <a href="/notes/dsa/sliding-window/max-consecutive-ones-iii/">#1004 Max Consecutive Ones III (sliding window)</a> · <a href="/notes/dsa/arrays-and-strings-basics/number-of-zero-filled-subarrays/">#2348 Number of Zero-Filled Subarrays</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>run = x == 1 ? run + 1 : 0; best = max(best, run). O(n), O(1).</p></div></div>
