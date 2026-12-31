---
{
 "title": "Remove Covered Intervals",
 "lc": 1288,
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
 "weight": 5,
 "technique": "Start ascending, end descending; covered if end ≤ max end so far",
 "description": "Interval [a, b) is covered by [c, d) when c ≤ a and b ≤ d. Remove every covered interval and return how many remain. All intervals are distinct.",
 "problem": [
  "Interval [a, b) is covered by [c, d) when c ≤ a and b ≤ d. Remove every covered interval and return how many remain. All intervals are distinct.",
  "Sort by start, and for equal starts put the longer one first. Then every earlier interval starts at or before the current one, so the current one is covered exactly when some earlier end reaches past it, which is the running max end."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; 0 ≤ start &lt; end ≤ 10⁵."
 ],
 "example": "[[1, 4], [3, 6], [2, 8]] → 2\n[[1, 4], [2, 3]] → 1",
 "exampleNote": "[3, 6] lies inside [2, 8].",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Insert Interval",
  "url": "/notes/dsa/intervals/insert-interval/"
 },
 "next": {
  "title": "Interval List Intersections",
  "url": "/notes/dsa/intervals/interval-list-intersections/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check each interval against all others" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> an interval stays if no other interval contains it.</p>

<ol><li>For each i: any j ≠ i with s_j ≤ s_i and e_i ≤ e_j?</li><li>Count the ones with none.</li></ol>

```swift
func removeCoveredIntervals(_ intervals: [[Int]]) -> Int {
    intervals.indices.filter { i in
        !intervals.indices.contains { j in
            j != i && intervals[j][0] <= intervals[i][0]
                && intervals[i][1] <= intervals[j][1]
        }
    }.count
}
```

<p class="dsa-note">Fine at n = 1000.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort (start ↑, end ↓) + running max end" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> in this order, an interval whose end doesn't go past the max end so far is covered by an earlier one. Otherwise it survives and raises the max.</p>

<ol><li>Sort by start asc; ties by end desc.</li><li>end &gt; maxEnd → count += 1; maxEnd = end.</li><li>Else covered.</li></ol>

```swift
func removeCoveredIntervals(_ intervals: [[Int]]) -> Int {
    let s = intervals.sorted {
        $0[0] != $1[0] ? $0[0] < $1[0] : $0[1] > $1[1]
    }
    var count = 0, maxEnd = -1
    for iv in s where iv[1] > maxEnd {  // not covered
        count += 1
        maxEnd = iv[1]
    }
    return count
}
```

<p class="dsa-note">The end-descending tie-break makes [1, 4] come before [1, 2], so [1, 2] is seen as covered.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 4], [3, 6], [2, 8]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Sorted</th><th>maxEnd before</th><th>Covered?</th><th>count</th></tr></thead><tbody><tr><td>[1, 4]</td><td>−1</td><td>no</td><td>1</td></tr><tr><td>[2, 8]</td><td>4</td><td>no</td><td>2</td></tr><tr class="hit"><td>[3, 6]</td><td>8</td><td>yes (6 ≤ 8)</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + max end</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Interval inside another" → sort by <b>start asc, end desc</b>, compare with the running max end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal starts (tie-break matters) · nested chains · nothing covered.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a> · <a href="/notes/dsa/longest-increasing-subsequence/russian-doll-envelopes/">#354 Russian Doll Envelopes</a> · <a href="/notes/dsa/intervals/non-overlapping-intervals/">#435 Non-overlapping Intervals</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort (start ↑, end ↓); end &gt; maxEnd → keep, maxEnd = end.</p></div></div>
