---
{
 "title": "Intervals",
 "layout": "dsa-chapter",
 "chapterNum": "20",
 "hue": "green",
 "lead": "Interval problems almost always start with a sort: <b>by start</b> to merge, insert or sweep, <b>by end</b> to pick the most non-overlapping ones. Two intervals [a, b] and [c, d] overlap when <code>a &lt; d &amp;&amp; c &lt; b</code> (use ≤ when touching counts), and their intersection is <code>[max(a, c), min(b, d)]</code>. \"How many at once\" questions need a <b>min-heap of end times</b> or a sweep over sorted starts and ends. <code>Heap&lt;T&gt;</code> is the struct from chapter 19.",
 "subtopics": [
  {
   "name": "Interval basics",
   "id": "interval-basics",
   "count": 2
  },
  {
   "name": "Merge and intersect",
   "id": "merge-and-intersect",
   "count": 4
  },
  {
   "name": "Greedy selection",
   "id": "greedy-selection",
   "count": 5
  },
  {
   "name": "Rooms and resources",
   "id": "rooms-and-resources",
   "count": 4
  }
 ],
 "count": 15,
 "description": "Interval problems almost always start with a sort: by start to merge, insert or sweep, by end to pick the most non-overlapping ones. Two intervals [a, b] a",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Interval basics" id="interval-basics" ids="summary-ranges,meeting-rooms" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a sorted list to compress, or "does anything overlap?".</p></div><div><span class="t-label">Core move</span><p>sort by start (if needed) and compare each interval only with the one before it.</p></div></div>

```swift {title="Template"}
let s = iv.sorted { $0[0] < $1[0] }
for i in s.indices.dropFirst()
where s[i][0] < s[i - 1][1] {
    // s[i] overlaps the one before it
}
```
{{< /pattern >}}

{{< pattern n="2" name="Merge and intersect" id="merge-and-intersect" ids="merge-intervals,insert-interval,remove-covered-intervals,interval-list-intersections" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>combine overlapping intervals, insert one, or intersect two lists.</p></div><div><span class="t-label">Core move</span><p>sort by start and extend the last block while start ≤ its end; for two sorted lists, two pointers advancing the earlier end.</p></div></div>

```swift {title="Template"}
var out: [[Int]] = []
for iv in a.sorted(by: { $0[0] < $1[0] }) {
    if let last = out.last,
       iv[0] <= last[1] {
        out[out.count - 1][1] =
            max(last[1], iv[1])
    } else {
        out.append(iv)
    }
}
```
{{< /pattern >}}

{{< pattern n="3" name="Greedy selection" id="greedy-selection" ids="non-overlapping-intervals,minimum-number-of-arrows-to-burst-balloons,maximum-number-of-events-that-can-be-attended,partition-labels,two-best-non-overlapping-events" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>keep the most intervals, remove the fewest, or stab them all with the fewest points.</p></div><div><span class="t-label">Core move</span><p>sort by end; take an interval when it starts after the last one you took ended.</p></div></div>

```swift {title="Template"}
var kept = 0, end = Int.min
for iv in a.sorted(by: { $0[1] < $1[1] })
where iv[0] >= end {
    kept += 1
    end = iv[1]  // earliest finish
}
```
{{< /pattern >}}

{{< pattern n="4" name="Rooms and resources" id="rooms-and-resources" ids="meeting-rooms-ii,meeting-scheduler,meeting-rooms-iii,employee-free-time" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>how many run at once, which room gets the next meeting, or when everyone is free.</p></div><div><span class="t-label">Core move</span><p>sort by start; a min-heap of end times tells you which room frees first (or sweep sorted starts against sorted ends).</p></div></div>

```swift {title="Template"}
var ends = Heap<Int>(by: <)
for m in a.sorted(by: { $0[0] < $1[0] }) {
    if let e = ends.top, e <= m[0] {
        ends.pop()  // reuse that room
    }
    ends.push(m[1])
}
// ends.count = rooms needed
```
{{< /pattern >}}
