---
{
 "title": "Meeting Rooms",
 "lc": 252,
 "difficulty": "Easy",
 "tags": [
  "Sorting",
  "Overlap check",
  "Premium"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Interval basics",
 "weight": 2,
 "technique": "Sorted by start, only neighbours can clash",
 "description": "Given meeting times [start, end), can one person attend all of them? A meeting ending at 10 and another starting at 10 don't clash.",
 "problem": [
  "Given meeting times [start, end), can one person attend all of them? A meeting ending at 10 and another starting at 10 don't clash.",
  "Once meetings are sorted by start time, if any two overlap then some meeting overlaps the one just before it. So one pass over neighbours is enough."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴; 0 ≤ start &lt; end ≤ 10⁶.",
  "LeetCode Premium problem."
 ],
 "example": "[[0, 30], [5, 10], [15, 20]] → false\n[[7, 10], [2, 4]] → true",
 "exampleNote": "[5, 10] starts before [0, 30] ends.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Summary Ranges",
  "url": "/notes/dsa/intervals/summary-ranges/"
 },
 "next": {
  "title": "Merge Intervals",
  "url": "/notes/dsa/intervals/merge-intervals/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> two meetings overlap when each starts before the other ends.</p>

<ol><li>For every pair a, b: a.start &lt; b.end and b.start &lt; a.end → false.</li><li>No clash → true.</li></ol>

```swift
func canAttendMeetings(_ intervals: [[Int]]) -> Bool {
    for i in intervals.indices {
        for j in intervals.indices where j > i {
            let a = intervals[i], b = intervals[j]
            if a[0] < b[1] && b[0] < a[1] { return false }  // overlap
        }
    }
    return true
}
```

<p class="dsa-note">The overlap test itself is worth memorising.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort by start, compare neighbours" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> after sorting, a clash means some meeting starts before the previous one ends.</p>

<ol><li>Sort by start.</li><li>Any s[i].start &lt; s[i − 1].end → false.</li><li>Else true.</li></ol>

```swift
func canAttendMeetings(_ intervals: [[Int]]) -> Bool {
    let s = intervals.sorted { $0[0] < $1[0] }
    for i in s.indices.dropFirst() where s[i][0] < s[i - 1][1] {
        return false  // starts before the previous one ends
    }
    return true
}
```

<p class="dsa-note">Space is for the sorted copy.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0, 30], [5, 10], [15, 20]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>s[i]</th><th>Previous end</th><th>Clash?</th></tr></thead><tbody><tr class="hit"><td>1</td><td>[5, 10]</td><td>30</td><td>5 &lt; 30 → false ✓</td></tr></tbody></table></div>

<p class="dsa-note">Sorted order is [0, 30], [5, 10], [15, 20]; the first comparison already fails.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²)</td><td>O(1)</td><td>Tiny inputs</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + neighbours</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Does anything overlap?" → <b>sort by start</b> and compare each interval with the previous one.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty list → true · touching meetings are fine · one meeting.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/meeting-rooms-ii/">#253 Meeting Rooms II</a> · <a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a> · <a href="/notes/dsa/intervals/non-overlapping-intervals/">#435 Non-overlapping Intervals</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by start; any start &lt; previous end → false.</p></div></div>
