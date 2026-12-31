---
{
 "title": "Maximum Number of Events That Can Be Attended",
 "lc": 1353,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Min-heap",
  "Sorting"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Greedy selection",
 "weight": 9,
 "technique": "Each day, attend the open event that ends soonest",
 "description": "events[i] = [startDay, endDay]. You can attend one event per day, on any day within its range. Return the maximum number of events you can attend.",
 "problem": [
  "events[i] = [startDay, endDay]. You can attend one event per day, on any day within its range. Return the maximum number of events you can attend.",
  "On any given day, the open event that closes soonest is the most urgent: the others will still be there tomorrow. Unlock events by start day into a min-heap of end days, and drop those that have expired."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 1 ≤ start ≤ end ≤ 10⁵."
 ],
 "example": "[[1, 2], [2, 3], [3, 4]] → 3\n[[1, 2], [2, 3], [3, 4], [1, 2]] → 4",
 "exampleNote": "Second: days 1, 2 for the two [1, 2] events, then 3, 4.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Minimum Number of Arrows to Burst Balloons",
  "url": "/notes/dsa/intervals/minimum-number-of-arrows-to-burst-balloons/"
 },
 "next": {
  "title": "Partition Labels",
  "url": "/notes/dsa/intervals/partition-labels/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Day by day, scan for the earliest end" time="O(D · n)" space="O(n)" >}}
<p><b>Idea.</b> for each day, among unattended events that are open today, attend the one ending first.</p>

<ol><li>day = 1 … last end day.</li><li>Pick an open, unused event with the smallest end.</li><li>Attend it.</li></ol>

```swift
func maxEvents(_ events: [[Int]]) -> Int {
    var used = [Bool](repeating: false, count: events.count)
    var count = 0
    for day in 1...events.map({ $0[1] }).max()! {
        var pick = -1
        for (i, e) in events.enumerated()
        where !used[i] && e[0] <= day && day <= e[1] {
            if pick < 0 || e[1] < events[pick][1] { pick = i }
        }
        if pick >= 0 { used[pick] = true; count += 1 }
    }
    return count
}
```

<p class="dsa-note">D = number of days; too slow at 10⁵ × 10⁵.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort by start + min-heap of end days" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> walk the days. Push the ends of events starting today, pop ends already passed, then attend the one with the smallest end. If nothing is open, jump straight to the next start.</p>

<ol><li>Heap empty → day = next start.</li><li>Push ends of events with start ≤ day.</li><li>Pop ends &lt; day (expired).</li><li>Pop one → count += 1; day += 1.</li></ol>

```swift
func maxEvents(_ events: [[Int]]) -> Int {
    let ev = events.sorted { $0[0] < $1[0] }
    var h = Heap<Int>(by: <)  // end days of open events
    var i = 0, day = 0, count = 0
    while i < ev.count || !h.isEmpty {
        if h.isEmpty { day = max(day, ev[i][0]) }  // skip idle days
        while i < ev.count && ev[i][0] <= day {
            h.push(ev[i][1]); i += 1
        }
        while let e = h.top, e < day { h.pop() }  // expired
        if h.pop() != nil { count += 1 }  // attend the most urgent
        day += 1
    }
    return count
}
```

<p class="dsa-note">Skipping empty days keeps it O(n log n) instead of O(D log n).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 2], [2, 3], [3, 4], [1, 2]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>day</th><th>Pushed ends</th><th>Heap</th><th>Attend (end)</th><th>count</th></tr></thead><tbody><tr><td>1</td><td>2, 2</td><td>2 2</td><td>2</td><td>1</td></tr><tr><td>2</td><td>3</td><td>2 3</td><td>2</td><td>2</td></tr><tr><td>3</td><td>4</td><td>3 4</td><td>3</td><td>3</td></tr><tr class="hit"><td>4</td><td></td><td>4</td><td>4</td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Day-by-day scan</td><td>O(D · n)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + min-heap</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>One slot per time unit, each job has a window → <b>sweep time</b>, min-heap of deadlines, serve the earliest deadline.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Many events on the same day · long events · gaps between events.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#630 Course Schedule III · <a href="/notes/dsa/heaps-and-priority-queues/single-threaded-cpu/">#1834 Single-Threaded CPU</a> · <a href="/notes/dsa/intervals/two-best-non-overlapping-events/">#2054 Two Best Non-Overlapping Events</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by start; per day push starting ends, pop expired, pop one to attend.</p></div></div>
