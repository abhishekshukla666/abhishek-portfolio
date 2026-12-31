---
{
 "title": "Two Best Non-Overlapping Events",
 "lc": 2054,
 "difficulty": "Medium",
 "tags": [
  "Sorting",
  "Binary search",
  "Min-heap"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Greedy selection",
 "weight": 11,
 "technique": "Pair each event with the best event that ended before it",
 "description": "events[i] = [start, end, value], inclusive. Pick at most two non-overlapping events (the second must start at least one day after the first ends) to maximi",
 "problem": [
  "events[i] = [start, end, value], inclusive. Pick at most two non-overlapping events (the second must start at least one day after the first ends) to maximise total value.",
  "Fix the later event. The best partner is the most valuable event that ended before it starts. Sorting by start lets you keep that \"best ended so far\" value with a min-heap of ends, or look it up with a suffix maximum and binary search."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; 1 ≤ start ≤ end ≤ 10⁹; 1 ≤ value ≤ 10⁶."
 ],
 "example": "[[1,3,2],[4,5,2],[2,4,3]] → 4\n[[1,3,2],[4,5,2],[1,5,5]] → 5\n[[1,5,3],[1,5,1],[6,6,5]] → 8",
 "exampleNote": "Second: [1, 5, 5] alone beats any pair.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Partition Labels",
  "url": "/notes/dsa/intervals/partition-labels/"
 },
 "next": {
  "title": "Meeting Rooms II",
  "url": "/notes/dsa/intervals/meeting-rooms-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> best single event, or best pair where one ends before the other starts.</p>

<ol><li>best = max value.</li><li>For each pair: a.end &lt; b.start or b.end &lt; a.start → try the sum.</li></ol>

```swift
func maxTwoEvents(_ events: [[Int]]) -> Int {
    var best = events.map { $0[2] }.max()!
    for i in events.indices {
        for j in events.indices where j > i {
            let a = events[i], b = events[j]
            if a[1] < b[0] || b[1] < a[0] {
                best = max(best, a[2] + b[2])
            }
        }
    }
    return best
}
```

<p class="dsa-note">Too slow at 10⁵.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort by start + suffix max + binary search" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sorted by start, sufMax[i] = best value among events i…n − 1. For each event, binary-search the first event starting after it ends and add sufMax there.</p>

<ol><li>Sort by start; sufMax from the right (sufMax[n] = 0).</li><li>lo = first index with start &gt; e.end.</li><li>best = max(best, e.value + sufMax[lo]).</li></ol>

```swift
func maxTwoEvents(_ events: [[Int]]) -> Int {
    let ev = events.sorted { $0[0] < $1[0] }, n = ev.count
    var sufMax = [Int](repeating: 0, count: n + 1)
    for i in stride(from: n - 1, through: 0, by: -1) {
        sufMax[i] = max(sufMax[i + 1], ev[i][2])
    }
    var best = 0
    for e in ev {
        var lo = 0, hi = n  // first event starting after e ends
        while lo < hi {
            let mid = (lo + hi) / 2
            if ev[mid][0] <= e[1] { lo = mid + 1 } else { hi = mid }
        }
        best = max(best, e[2] + sufMax[lo])
    }
    return best
}
```

<p class="dsa-note">sufMax[n] = 0 covers taking a single event.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort by start + min-heap of (end, value)" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> walk events by start. Pop every earlier event that has ended, folding its value into bestEnded. Pair the current event with bestEnded, then push it.</p>

<ol><li>Pop (end, value) while end &lt; e.start; bestEnded = max.</li><li>best = max(best, bestEnded + e.value).</li><li>Push (e.end, e.value).</li></ol>

```swift
func maxTwoEvents(_ events: [[Int]]) -> Int {
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }  // (end, value)
    var bestEnded = 0, best = 0
    for e in events.sorted(by: { $0[0] < $1[0] }) {
        while let t = h.top, t.0 < e[0] {  // ended before e
            bestEnded = max(bestEnded, t.1); h.pop()
        }
        best = max(best, bestEnded + e[2])
        h.push((e[1], e[2]))
    }
    return best
}
```

<p class="dsa-note">The same sweep pattern as Maximum Number of Events.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 3, 2], [4, 5, 2], [2, 4, 3]] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>By start</th><th>Popped (ended)</th><th>bestEnded</th><th>best</th></tr></thead><tbody><tr><td>[1, 3, 2]</td><td></td><td>0</td><td>2</td></tr><tr><td>[2, 4, 3]</td><td></td><td>0</td><td>3</td></tr><tr class="hit"><td>[4, 5, 2]</td><td>(3, 2)</td><td>2</td><td>4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">[2, 4, 3] ends on day 4, so it overlaps [4, 5, 2]; only [1, 3, 2] can pair with it.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Suffix max + BS</td><td>O(n log n)</td><td>O(n)</td><td>Offline lookups</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Min-heap sweep</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Best pair of non-overlapping intervals → sweep by start, keep the <b>best value that has already ended</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Inclusive ends (end &lt; start is required) · a single event is best · equal starts.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1235 Maximum Profit in Job Scheduling · <a href="/notes/dsa/intervals/maximum-number-of-events-that-can-be-attended/">#1353 Maximum Number of Events That Can Be Attended</a> · <a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock/">#121 Best Time to Buy and Sell Stock</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by start; pop ended → bestEnded; best = max(bestEnded + value); push (end, value).</p></div></div>
