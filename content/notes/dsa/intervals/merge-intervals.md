---
{
 "title": "Merge Intervals",
 "lc": 56,
 "difficulty": "Medium",
 "tags": [
  "Sorting",
  "Sweep"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Merge and intersect",
 "weight": 3,
 "technique": "Sort by start; extend the last block or start a new one",
 "description": "Merge all overlapping intervals and return the non-overlapping intervals that cover the same points. Touching intervals like [1, 4] and [4, 5] merge.",
 "problem": [
  "Merge all overlapping intervals and return the non-overlapping intervals that cover the same points. Touching intervals like [1, 4] and [4, 5] merge.",
  "Sorted by start, an interval either overlaps the block you're building (its start ≤ the block's end) or begins a new block. Nothing later can reach back into a closed block."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; 0 ≤ start ≤ end ≤ 10⁴."
 ],
 "example": "[[1, 3], [2, 6], [8, 10], [15, 18]]\n→ [[1, 6], [8, 10], [15, 18]]\n[[1, 4], [4, 5]] → [[1, 5]]",
 "exampleNote": "[1, 3] and [2, 6] overlap, so they become [1, 6].",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Meeting Rooms",
  "url": "/notes/dsa/intervals/meeting-rooms/"
 },
 "next": {
  "title": "Insert Interval",
  "url": "/notes/dsa/intervals/insert-interval/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Absorb overlapping blocks as you go" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> keep a list of disjoint blocks. Each new interval swallows every block it overlaps, growing as it goes, and is then added.</p>

<ol><li>cur = interval.</li><li>For each block: overlap → cur = union; drop the block.</li><li>Append cur; sort at the end.</li></ol>

```swift
func merge(_ intervals: [[Int]]) -> [[Int]] {
    var out: [[Int]] = []
    for iv in intervals {
        var cur = iv
        out = out.filter { o in  // absorb every block it touches
            guard o[0] <= cur[1] && cur[0] <= o[1] else { return true }
            cur = [min(cur[0], o[0]), max(cur[1], o[1])]
            return false
        }
        out.append(cur)
    }
    return out.sorted { $0[0] < $1[0] }
}
```

<p class="dsa-note">One pass suffices: a union of overlapping intervals is a single interval.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort by start, then sweep" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> after sorting, compare each interval with the last block: start ≤ last end → extend the end; otherwise it starts a new block.</p>

<ol><li>Sort by start.</li><li>Overlap → last.end = max(last.end, end).</li><li>Else append.</li></ol>

```swift
func merge(_ intervals: [[Int]]) -> [[Int]] {
    var out: [[Int]] = []
    for iv in intervals.sorted(by: { $0[0] < $1[0] }) {
        if let last = out.last, iv[0] <= last[1] {
            out[out.count - 1][1] = max(last[1], iv[1])  // extend
        } else {
            out.append(iv)
        }
    }
    return out
}
```

<p class="dsa-note">max matters: [1, 10] then [2, 3] must stay [1, 10].</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort starts and ends separately" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sort all starts and all ends on their own. A block closes at ends[i] exactly when the next start is beyond it, because every start up to i has a matching end by then.</p>

<ol><li>starts and ends, each sorted.</li><li>i is last, or starts[i + 1] &gt; ends[i] → emit [starts[begin], ends[i]].</li><li>begin = i + 1.</li></ol>

```swift
func merge(_ intervals: [[Int]]) -> [[Int]] {
    let starts = intervals.map { $0[0] }.sorted()
    let ends = intervals.map { $0[1] }.sorted()
    var out: [[Int]] = [], begin = 0
    for i in starts.indices {
        // a block closes when the next start is past this end
        if i == starts.count - 1 || starts[i + 1] > ends[i] {
            out.append([starts[begin], ends[i]])
            begin = i + 1
        }
    }
    return out
}
```

<p class="dsa-note">No tuples to compare; it works because only the counts of starts and ends matter.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 3], [2, 6], [8, 10], [15, 18]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Interval</th><th>Last block</th><th>Overlap?</th><th>out</th></tr></thead><tbody><tr><td>[1, 3]</td><td>none</td><td></td><td>[1, 3]</td></tr><tr><td>[2, 6]</td><td>[1, 3]</td><td>2 ≤ 3 yes</td><td>[1, 6]</td></tr><tr><td>[8, 10]</td><td>[1, 6]</td><td>no</td><td>[1, 6] [8, 10]</td></tr><tr class="hit"><td>[15, 18]</td><td>[8, 10]</td><td>no</td><td>[1, 6] [8, 10] [15, 18] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Absorb blocks</td><td>O(n²)</td><td>O(n)</td><td>No sorting first</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort + sweep</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Split starts/ends</td><td>O(n log n)</td><td>O(n)</td><td>Neat variant</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Overlapping intervals to combine → <b>sort by start</b>, extend the last block while start ≤ its end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One interval · touching ends merge · one interval inside another · unsorted input.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/insert-interval/">#57 Insert Interval</a> · <a href="/notes/dsa/intervals/interval-list-intersections/">#986 Interval List Intersections</a> · <a href="/notes/dsa/intervals/meeting-rooms/">#252 Meeting Rooms</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by start; start ≤ last end → last end = max; else append.</p></div></div>
