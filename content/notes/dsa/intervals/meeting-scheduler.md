---
{
 "title": "Meeting Scheduler",
 "lc": 1229,
 "difficulty": "Medium",
 "tags": [
  "Two pointers",
  "Sorting",
  "Premium"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Rooms and resources",
 "weight": 13,
 "technique": "Intersect the two current slots; advance the one that ends first",
 "description": "Two people's free slots (each list disjoint, not necessarily sorted) and a duration. Return the earliest [start, start + duration] that fits inside a slot ",
 "problem": [
  "Two people's free slots (each list disjoint, not necessarily sorted) and a duration. Return the earliest [start, start + duration] that fits inside a slot of both, or [] if none exists.",
  "This is Interval List Intersections with a length check. Sort both lists; overlap = [max starts, min ends]; the first overlap that's long enough gives the answer."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 10⁴; times up to 10⁹; 1 ≤ duration ≤ 10⁶.",
  "LeetCode Premium problem."
 ],
 "example": "slots1 = [[10,50],[60,120],[140,210]]\nslots2 = [[0,15],[60,70]]\nduration = 8  → [60, 68]\nduration = 12 → []",
 "exampleNote": "[60, 70] is the only common slot over 5 long.",
 "approachCount": 2,
 "best": {
  "time": "O(m log m + n log n)",
  "space": "O(m + n)"
 },
 "prev": {
  "title": "Meeting Rooms II",
  "url": "/notes/dsa/intervals/meeting-rooms-ii/"
 },
 "next": {
  "title": "Meeting Rooms III",
  "url": "/notes/dsa/intervals/meeting-rooms-iii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every pair of slots" time="O(m · n)" space="O(1)" >}}
<p><b>Idea.</b> for every pair, compute the overlap; keep the earliest start among those at least duration long.</p>

<ol><li>lo = max starts, hi = min ends.</li><li>hi − lo ≥ duration → candidate lo.</li><li>Return the smallest candidate.</li></ol>

```swift
func minAvailableDuration(_ slots1: [[Int]], _ slots2: [[Int]],
                          _ duration: Int) -> [Int] {
    var best: Int?
    for a in slots1 {
        for b in slots2 {
            let lo = max(a[0], b[0]), hi = min(a[1], b[1])
            if hi - lo >= duration { best = min(best ?? lo, lo) }
        }
    }
    return best.map { [$0, $0 + duration] } ?? []
}
```

<p class="dsa-note">No sorting, so the earliest has to be tracked explicitly.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort both + two pointers" time="O(m log m + n log n)" space="O(m + n)" >}}
<p><b>Idea.</b> walk both sorted lists; overlaps appear in increasing order, so the first one that's long enough is the answer.</p>

<ol><li>Sort both by start.</li><li>Overlap long enough → return [lo, lo + duration].</li><li>Advance the slot that ends first.</li></ol>

```swift
func minAvailableDuration(_ slots1: [[Int]], _ slots2: [[Int]],
                          _ duration: Int) -> [Int] {
    let a = slots1.sorted { $0[0] < $1[0] }
    let b = slots2.sorted { $0[0] < $1[0] }
    var i = 0, j = 0
    while i < a.count && j < b.count {
        let lo = max(a[i][0], b[j][0]), hi = min(a[i][1], b[j][1])
        if hi - lo >= duration { return [lo, lo + duration] }
        if a[i][1] < b[j][1] { i += 1 } else { j += 1 }
    }
    return []
}
```

<p class="dsa-note">Can stop at the first hit.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example, duration = 8 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>a[i]</th><th>b[j]</th><th>Overlap</th><th>Long enough?</th><th>Advance</th></tr></thead><tbody><tr><td>[10, 50]</td><td>[0, 15]</td><td>[10, 15]</td><td>5, no</td><td>j</td></tr><tr><td>[10, 50]</td><td>[60, 70]</td><td>none</td><td>no</td><td>i</td></tr><tr class="hit"><td>[60, 120]</td><td>[60, 70]</td><td>[60, 70]</td><td>10, yes → [60, 68] ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(m · n)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + two pointers</td><td>O(m log m + n log n)</td><td>O(m + n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Earliest common free time of two people → <b>Interval List Intersections</b> + a length check.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No overlap long enough → [] · overlap exactly duration · unsorted input.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/interval-list-intersections/">#986 Interval List Intersections</a> · <a href="/notes/dsa/intervals/employee-free-time/">#759 Employee Free Time</a> · <a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort both; lo = max starts, hi = min ends; hi − lo ≥ d → [lo, lo + d]; advance earlier end.</p></div></div>
