---
{
 "title": "Meeting Rooms II",
 "lc": 253,
 "difficulty": "Medium",
 "tags": [
  "Min-heap",
  "Sweep line",
  "Premium"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Rooms and resources",
 "weight": 12,
 "technique": "Rooms needed = most meetings running at once",
 "description": "Given meeting times [start, end), return the minimum number of conference rooms required. A room freed at 10 can host a meeting starting at 10.",
 "problem": [
  "Given meeting times [start, end), return the minimum number of conference rooms required. A room freed at 10 can host a meeting starting at 10.",
  "The answer is the peak number of overlapping meetings. Process meetings by start time; a room can be reused if the meeting that ends soonest has already ended. A min-heap of end times tracks exactly that."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; 0 ≤ start &lt; end ≤ 10⁶.",
  "LeetCode Premium problem."
 ],
 "example": "[[0, 30], [5, 10], [15, 20]] → 2\n[[7, 10], [2, 4]] → 1",
 "exampleNote": "[15, 20] reuses the room [5, 10] freed.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Two Best Non-Overlapping Events",
  "url": "/notes/dsa/intervals/two-best-non-overlapping-events/"
 },
 "next": {
  "title": "Meeting Scheduler",
  "url": "/notes/dsa/intervals/meeting-scheduler/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count overlaps at every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> the peak overlap happens at some meeting's start. For each start s, count meetings with start ≤ s &lt; end.</p>

<ol><li>For each meeting's start s: count running meetings.</li><li>Return the maximum.</li></ol>

```swift
func minMeetingRooms(_ intervals: [[Int]]) -> Int {
    intervals.map { m in
        intervals.filter { $0[0] <= m[0] && m[0] < $0[1] }.count
    }.max()!
}
```

<p class="dsa-note">A direct translation of "peak overlap".</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort by start + min-heap of end times" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> the heap holds one end time per room in use. If the earliest end ≤ the new start, that room is free: pop it. Push the new end. The heap's size is the room count.</p>

<ol><li>Sort by start.</li><li>top ≤ start → pop (reuse).</li><li>Push end; answer = heap count.</li></ol>

```swift
func minMeetingRooms(_ intervals: [[Int]]) -> Int {
    var ends = Heap<Int>(by: <)  // one end time per room in use
    for m in intervals.sorted(by: { $0[0] < $1[0] }) {
        if let e = ends.top, e <= m[0] { ends.pop() }  // reuse room
        ends.push(m[1])
    }
    return ends.count
}
```

<p class="dsa-note">Also tells you which room frees next, useful for Meeting Rooms III.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Starts and ends sorted separately" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> walk the sorted starts; e points at the earliest end not yet used. A start at or after ends[e] reuses that room (e += 1); otherwise it needs a new room.</p>

<ol><li>Sort starts; sort ends.</li><li>s ≥ ends[e] → e += 1.</li><li>Else rooms += 1.</li></ol>

```swift
func minMeetingRooms(_ intervals: [[Int]]) -> Int {
    let starts = intervals.map { $0[0] }.sorted()
    let ends = intervals.map { $0[1] }.sorted()
    var rooms = 0, e = 0
    for s in starts {
        if s >= ends[e] { e += 1 }  // a room freed up
        else { rooms += 1 }
    }
    return rooms
}
```

<p class="dsa-note">The sweep line in its simplest form; no heap.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0, 30], [5, 10], [15, 20]] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Start</th><th>ends[e]</th><th>Freed?</th><th>rooms</th></tr></thead><tbody><tr><td>0</td><td>10</td><td>no</td><td>1</td></tr><tr><td>5</td><td>10</td><td>no</td><td>2</td></tr><tr class="hit"><td>15</td><td>10</td><td>yes, e = 1</td><td>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">ends sorted: 10, 20, 30.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count at each start</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Min-heap of ends</td><td>O(n log n)</td><td>O(n)</td><td>Know which room frees</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two sorted arrays</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"How many at once?" over intervals → <b>min-heap of end times</b> or a <b>sweep</b> over sorted starts and ends.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Touching meetings reuse a room · all identical · one meeting.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/meeting-rooms/">#252 Meeting Rooms</a> · <a href="/notes/dsa/intervals/meeting-rooms-iii/">#2402 Meeting Rooms III</a> · <a href="/notes/dsa/prefix-sum/car-pooling/">#1094 Car Pooling</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort starts, sort ends; s ≥ ends[e] → e += 1 else rooms += 1.</p></div></div>
