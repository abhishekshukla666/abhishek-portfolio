---
{
 "title": "Meeting Rooms III",
 "lc": 2402,
 "difficulty": "Hard",
 "tags": [
  "Two heaps",
  "Simulation"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Rooms and resources",
 "weight": 14,
 "technique": "Free rooms by index; busy rooms by (end, index)",
 "description": "n rooms numbered 0…n − 1; meetings [start, end) with distinct starts. Each meeting takes the lowest-numbered free room. If none is free, it waits for the e",
 "problem": [
  "n rooms numbered 0…n − 1; meetings [start, end) with distinct starts. Each meeting takes the lowest-numbered free room. If none is free, it waits for the earliest room to free up (ties → lower number) and keeps its original duration. Return the room that held the most meetings (ties → lower number).",
  "The same two-pool simulation as Process Tasks Using Servers: a min-heap of free room numbers and a min-heap of (free time, room) for busy rooms. A delayed meeting just starts at the busy room's free time."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; 1 ≤ meetings ≤ 10⁵; times up to 5 · 10⁵ (delays can push ends far past that)."
 ],
 "example": "n = 2\n[[0,10],[1,5],[2,7],[3,4]] → 0\nn = 3\n[[1,20],[2,10],[3,5],[4,9],[6,8]]\n→ 1",
 "exampleNote": "First: rooms 0 and 1 each hold two meetings; 0 wins the tie.",
 "approachCount": 2,
 "best": {
  "time": "O(m log m + m log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Meeting Scheduler",
  "url": "/notes/dsa/intervals/meeting-scheduler/"
 },
 "next": {
  "title": "Employee Free Time",
  "url": "/notes/dsa/intervals/employee-free-time/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Arrays: scan the rooms per meeting" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> freeAt[r] is when room r frees. Take the lowest room free at the start time; if none, the room with the smallest (freeAt, index). The meeting ends at max(freeAt, start) + duration.</p>

<ol><li>Sort by start.</li><li>room = first r with freeAt[r] ≤ start, else min (freeAt, r).</li><li>freeAt[room] = max(freeAt, start) + len; used[room] += 1.</li></ol>

```swift
func mostBooked(_ n: Int, _ meetings: [[Int]]) -> Int {
    var freeAt = [Int](repeating: 0, count: n), used = freeAt
    for m in meetings.sorted(by: { $0[0] < $1[0] }) {
        let start = m[0], len = m[1] - m[0]
        let room = (0..<n).first { freeAt[$0] <= start }
            ?? (0..<n).min { (freeAt[$0], $0) < (freeAt[$1], $1) }!
        freeAt[room] = max(freeAt[room], start) + len
        used[room] += 1
    }
    return (0..<n).max { (used[$0], -$0) < (used[$1], -$1) }!
}
```

<p class="dsa-note">n ≤ 100, so this is actually fast enough here.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two heaps" time="O(m log m + m log n)" space="O(n)" >}}
<p><b>Idea.</b> release busy rooms that ended by the start. A free room → it starts now. Otherwise pop the busy room that frees first and start when it frees.</p>

<ol><li>Release busy with end ≤ start into free.</li><li>free.pop() → end = start + len.</li><li>Else (t, r) = busy.pop(); end = t + len.</li><li>Push (end, room); used[room] += 1.</li></ol>

```swift
func mostBooked(_ n: Int, _ meetings: [[Int]]) -> Int {
    var free = Heap<Int>(by: <)                // room numbers
    var busy = Heap<(Int, Int)> { $0 < $1 }   // (end, room)
    for r in 0..<n { free.push(r) }
    var used = [Int](repeating: 0, count: n)
    for m in meetings.sorted(by: { $0[0] < $1[0] }) {
        let start = m[0], len = m[1] - m[0]
        while let b = busy.top, b.0 <= start {
            busy.pop(); free.push(b.1)
        }
        let room: Int, end: Int
        if let r = free.pop() { room = r; end = start + len }
        else {  // delayed until the first room frees
            let b = busy.pop()!; room = b.1; end = b.0 + len
        }
        busy.push((end, room)); used[room] += 1
    }
    return (0..<n).max { (used[$0], -$0) < (used[$1], -$1) }!
}
```

<p class="dsa-note">Ends can grow beyond 32 bits after many delays; Swift's Int is 64-bit.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 2, [[0, 10], [1, 5], [2, 7], [3, 4]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Meeting</th><th>Free</th><th>Busy (end, room)</th><th>Room</th><th>Ends</th></tr></thead><tbody><tr><td>[0, 10]</td><td>0 1</td><td></td><td>0</td><td>10</td></tr><tr><td>[1, 5]</td><td>1</td><td>(10, 0)</td><td>1</td><td>5</td></tr><tr><td>[2, 7]</td><td>none</td><td>(5, 1) (10, 0)</td><td>1 (wait)</td><td>5 + 5 = 10</td></tr><tr class="hit"><td>[3, 4]</td><td>none</td><td>(10, 0) (10, 1)</td><td>0 (wait)</td><td>10 + 1 = 11</td></tr></tbody></table></div>

<p class="dsa-note">used = [2, 2] → room 0.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan rooms</td><td>O(m · n)</td><td>O(n)</td><td>Fine for n ≤ 100</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two heaps</td><td>O(m log m)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Resources with "lowest free id, else wait for the first to finish" → <b>free heap by id + busy heap by end time</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One room (everything queues) · several rooms freeing at once · delays chaining far into the future.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/process-tasks-using-servers/">#1882 Process Tasks Using Servers</a> · <a href="/notes/dsa/intervals/meeting-rooms-ii/">#253 Meeting Rooms II</a> · <a href="/notes/dsa/heaps-and-priority-queues/single-threaded-cpu/">#1834 Single-Threaded CPU</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>release busy ≤ start; free → start now, else pop busy and start at its end; push (end, room).</p></div></div>
