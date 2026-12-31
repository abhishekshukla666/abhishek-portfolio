---
{
 "title": "Employee Free Time",
 "lc": 759,
 "difficulty": "Hard",
 "tags": [
  "K-way merge",
  "Merge intervals",
  "Premium"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Rooms and resources",
 "weight": 15,
 "technique": "Merge everyone's busy time; the gaps are free",
 "description": "Each employee has a sorted list of non-overlapping working intervals. Return the finite intervals of positive length when everyone is free, sorted.",
 "problem": [
  "Each employee has a sorted list of non-overlapping working intervals. Return the finite intervals of positive length when everyone is free, sorted.",
  "Free time for all = gaps in the union of all busy time. Process every interval by start (sorted all together, or k-way merged with a heap) and track the furthest end; any start beyond that end leaves a gap."
 ],
 "constraints": [
  "1 ≤ employees, intervals ≤ 50; 0 ≤ start &lt; end ≤ 10⁸.",
  "LeetCode Premium; intervals are <code>Interval</code> objects with start and end."
 ],
 "example": "[[[1,2],[5,6]], [[1,3]], [[4,10]]]\n→ [[3, 4]]\n[[[1,3],[6,7]], [[2,4]],\n [[2,5],[9,12]]] → [[5,6],[7,9]]",
 "exampleNote": "Before the first start and after the last end don't count.",
 "approachCount": 2,
 "best": {
  "time": "O(N log k)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Meeting Rooms III",
  "url": "/notes/dsa/intervals/meeting-rooms-iii/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Flatten, sort, find the gaps" time="O(N log N)" space="O(N)" >}}
<p><b>Idea.</b> put every interval in one list sorted by start. Walk it with end = furthest end so far; a start past end is a gap [end, start].</p>

<ol><li>Flatten and sort by start.</li><li>start &gt; end → gap [end, start].</li><li>end = max(end, iv.end).</li></ol>

```swift
func employeeFreeTime(_ schedule: [[Interval]]) -> [Interval] {
    let all = schedule.flatMap { $0 }.sorted { $0.start < $1.start }
    var out: [Interval] = [], end = all[0].end
    for iv in all.dropFirst() {
        if iv.start > end { out.append(Interval(end, iv.start)) }
        end = max(end, iv.end)
    }
    return out
}
```

<p class="dsa-note">N = total intervals. Ignores that each list is already sorted.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="K-way merge by start with a heap" time="O(N log k)" space="O(k)" >}}
<p><b>Idea.</b> the lists are sorted, so a heap of each employee's next interval yields all intervals in start order without a full sort.</p>

<ol><li>Push (start, employee, 0) for each employee.</li><li>Pop; gap if start &gt; end; end = max.</li><li>Push that employee's next interval.</li></ol>

```swift
func employeeFreeTime(_ schedule: [[Interval]]) -> [Interval] {
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (start, e, i)
    for (e, list) in schedule.enumerated() {
        h.push((list[0].start, e, 0))
    }
    var out: [Interval] = [], end: Int?
    while let (_, e, i) = h.pop() {
        let iv = schedule[e][i]
        if let end, iv.start > end { out.append(Interval(end, iv.start)) }
        end = max(end ?? iv.end, iv.end)
        if i + 1 < schedule[e].count {
            h.push((schedule[e][i + 1].start, e, i + 1))
        }
    }
    return out
}
```

<p class="dsa-note">k = number of employees.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the second example · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>By start</th><th>end before</th><th>Gap?</th><th>end after</th></tr></thead><tbody><tr><td>[1, 3]</td><td></td><td></td><td>3</td></tr><tr><td>[2, 4]</td><td>3</td><td>no</td><td>4</td></tr><tr><td>[2, 5]</td><td>4</td><td>no</td><td>5</td></tr><tr><td>[6, 7]</td><td>5</td><td>[5, 6]</td><td>7</td></tr><tr class="hit"><td>[9, 12]</td><td>7</td><td>[7, 9] ✓</td><td>12</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Flatten + sort</td><td>O(N log N)</td><td>O(N)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Heap k-way merge</td><td>O(N log k)</td><td>O(k)</td><td>Uses sorted lists</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Common free time of many people → <b>merge all busy intervals</b> (sort or k-way heap) and report the gaps.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No gaps → [] · touching intervals leave no gap · one employee.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a> · <a href="/notes/dsa/heaps-and-priority-queues/merge-k-sorted-lists/">#23 Merge k Sorted Lists</a> · <a href="/notes/dsa/intervals/meeting-scheduler/">#1229 Meeting Scheduler</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>intervals by start; start &gt; end → gap [end, start]; end = max(end, iv.end).</p></div></div>
