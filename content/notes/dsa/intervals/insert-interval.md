---
{
 "title": "Insert Interval",
 "lc": 57,
 "difficulty": "Medium",
 "tags": [
  "Sweep",
  "Three phases"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Merge and intersect",
 "weight": 4,
 "technique": "Before, overlapping, after",
 "description": "intervals is sorted and non-overlapping. Insert newInterval, merging where needed, and return the result still sorted and non-overlapping.",
 "problem": [
  "intervals is sorted and non-overlapping. Insert newInterval, merging where needed, and return the result still sorted and non-overlapping.",
  "Because the list is already sorted, it splits into three stretches: intervals that end before the new one starts, intervals that overlap it, and intervals that start after it ends. Only the middle stretch gets merged."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴; intervals sorted by start and disjoint."
 ],
 "example": "[[1,2],[3,5],[6,7],[8,10],[12,16]]\nnew = [4, 8]\n→ [[1,2],[3,10],[12,16]]\n[[1,3],[6,9]], [2,5] → [[1,5],[6,9]]",
 "exampleNote": "[4, 8] overlaps [3, 5], [6, 7] and [8, 10].",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Merge Intervals",
  "url": "/notes/dsa/intervals/merge-intervals/"
 },
 "next": {
  "title": "Remove Covered Intervals",
  "url": "/notes/dsa/intervals/remove-covered-intervals/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Append, sort, merge" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> treat it as Merge Intervals with one extra interval.</p>

<ol><li>Append newInterval.</li><li>Sort by start.</li><li>Merge sweep.</li></ol>

```swift
func insert(_ intervals: [[Int]],
            _ newInterval: [Int]) -> [[Int]] {
    var out: [[Int]] = []
    for iv in (intervals + [newInterval]).sorted(by: { $0[0] < $1[0] }) {
        if let last = out.last, iv[0] <= last[1] {
            out[out.count - 1][1] = max(last[1], iv[1])
        } else {
            out.append(iv)
        }
    }
    return out
}
```

<p class="dsa-note">Throws away the fact that the input is already sorted.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One pass in three phases" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> copy intervals ending before the new one starts; fold every interval starting at or before cur's end into cur; append cur and the rest.</p>

<ol><li>While end &lt; cur.start: copy.</li><li>While start ≤ cur.end: cur = union.</li><li>Append cur, then the remainder.</li></ol>

```swift
func insert(_ intervals: [[Int]],
            _ newInterval: [Int]) -> [[Int]] {
    var out: [[Int]] = [], cur = newInterval, i = 0
    let n = intervals.count
    while i < n && intervals[i][1] < cur[0] {  // entirely before
        out.append(intervals[i]); i += 1
    }
    while i < n && intervals[i][0] <= cur[1] {  // overlapping
        cur = [min(cur[0], intervals[i][0]),
               max(cur[1], intervals[i][1])]
        i += 1
    }
    out.append(cur)
    out += intervals[i...]  // entirely after
    return out
}
```

<p class="dsa-note">O(n) is optimal since the output itself can be n long.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the first example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Interval</th><th>Phase</th><th>cur</th><th>out</th></tr></thead><tbody><tr><td>[1, 2]</td><td>before (2 &lt; 4)</td><td>[4, 8]</td><td>[1, 2]</td></tr><tr><td>[3, 5]</td><td>overlap</td><td>[3, 8]</td><td></td></tr><tr><td>[6, 7]</td><td>overlap</td><td>[3, 8]</td><td></td></tr><tr><td>[8, 10]</td><td>overlap (8 ≤ 8)</td><td>[3, 10]</td><td></td></tr><tr class="hit"><td>[12, 16]</td><td>after</td><td></td><td>[1, 2] [3, 10] [12, 16] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Append + sort</td><td>O(n log n)</td><td>O(n)</td><td>Reuse Merge Intervals</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Three phases</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Add one interval to a <b>sorted, disjoint</b> list → before / overlap / after in one pass.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty list · new interval before all or after all · it swallows everything.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a> · <a href="/notes/dsa/data-structure-design/range-module/">#715 Range Module</a> · #352 Data Stream as Disjoint Intervals</p></div><div class="tk hue-green"><span class="num">In one line</span><p>copy end &lt; new start; fold start ≤ cur end into cur; append cur + rest.</p></div></div>
