---
{
 "title": "Single-Threaded CPU",
 "lc": 1834,
 "difficulty": "Medium",
 "tags": [
  "Sort + min-heap",
  "Simulation"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Greedy + heap scheduling",
 "weight": 16,
 "technique": "Sort by arrival; among arrived tasks take (shortest, lowest index)",
 "description": "tasks[i] = [enqueueTime, processingTime]. A single CPU, when idle, picks the available task with the shortest processing time (ties → smaller index) and ru",
 "problem": [
  "tasks[i] = [enqueueTime, processingTime]. A single CPU, when idle, picks the available task with the shortest processing time (ties → smaller index) and runs it to completion. If none is available, it waits. Return the order the tasks run in.",
  "Two orders interact: arrival time decides what's available, and processing time decides what runs. Sort by arrival and walk a pointer; keep what has arrived in a min-heap keyed by (processing time, index)."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; times up to 10⁹, so the clock can reach 10¹⁴ (fits Int)."
 ],
 "example": "[[1, 2], [2, 4], [3, 2], [4, 1]]\n→ [0, 2, 3, 1]\n[[7, 10], [7, 12], [7, 5],\n [7, 4], [7, 2]] → [4, 3, 2, 0, 1]",
 "exampleNote": "In the second, all arrive together, so shortest first.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Longest Happy String",
  "url": "/notes/dsa/heaps-and-priority-queues/longest-happy-string/"
 },
 "next": {
  "title": "Process Tasks Using Servers",
  "url": "/notes/dsa/heaps-and-priority-queues/process-tasks-using-servers/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan every task at each decision" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> each time the CPU is free, look through all tasks for the best available one; if none, jump the clock to the next arrival.</p>

<ol><li>best = unrun task with enqueue ≤ time, smallest (processing, index).</li><li>None → time = earliest unrun arrival.</li><li>Run it: time += processing.</li></ol>

```swift
func getOrder(_ tasks: [[Int]]) -> [Int] {
    var done = [Bool](repeating: false, count: tasks.count)
    var time = 0, order: [Int] = []
    while order.count < tasks.count {
        var pick = -1
        for i in tasks.indices where !done[i] && tasks[i][0] <= time {
            if pick < 0 || (tasks[i][1], i) < (tasks[pick][1], pick) {
                pick = i
            }
        }
        if pick < 0 {  // idle: jump to the next arrival
            time = tasks.indices.filter { !done[$0] }
                .map { tasks[$0][0] }.min()!
            continue
        }
        done[pick] = true; order.append(pick)
        time += tasks[pick][1]
    }
    return order
}
```

<p class="dsa-note">Tuples compare left to right, which handles the tie-break.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort by arrival + min-heap of (processing, index)" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> if nothing is waiting, jump the clock to the next arrival. Push everything that has arrived by now, pop the best, advance the clock by its processing time.</p>

<ol><li>byStart = indices sorted by enqueue time.</li><li>Heap empty and next arrival later → time = that arrival.</li><li>Push arrivals ≤ time; pop (len, i); time += len.</li></ol>

```swift
func getOrder(_ tasks: [[Int]]) -> [Int] {
    let byStart = tasks.indices.sorted { tasks[$0][0] < tasks[$1][0] }
    var h = Heap<(Int, Int)> { $0 < $1 }  // (processing, index)
    var time = 0, j = 0, order: [Int] = []
    while order.count < tasks.count {
        if h.isEmpty && time < tasks[byStart[j]][0] {
            time = tasks[byStart[j]][0]  // idle until next arrival
        }
        while j < byStart.count && tasks[byStart[j]][0] <= time {
            h.push((tasks[byStart[j]][1], byStart[j])); j += 1
        }
        let (len, i) = h.pop()!
        order.append(i); time += len
    }
    return order
}
```

<p class="dsa-note">Each task is pushed and popped once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 2], [2, 4], [3, 2], [4, 1]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>time</th><th>Pushed</th><th>Heap (len, i)</th><th>Run</th><th>time after</th></tr></thead><tbody><tr><td>0 → 1</td><td>(2, 0)</td><td>(2, 0)</td><td>0</td><td>3</td></tr><tr><td>3</td><td>(4, 1) (2, 2)</td><td>(2, 2) (4, 1)</td><td>2</td><td>5</td></tr><tr><td>5</td><td>(1, 3)</td><td>(1, 3) (4, 1)</td><td>3</td><td>6</td></tr><tr class="hit"><td>6</td><td></td><td>(4, 1)</td><td>1</td><td>10 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan each time</td><td>O(n²)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + heap</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Jobs arrive over time and a scheduler picks the best <b>available</b> one → sort by arrival, pointer + <b>min-heap</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Gaps where the CPU idles · equal processing times (index decides) · all arrive at once.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/process-tasks-using-servers/">#1882 Process Tasks Using Servers</a> · <a href="/notes/dsa/intervals/meeting-rooms-iii/">#2402 Meeting Rooms III</a> · <a href="/notes/dsa/intervals/maximum-number-of-events-that-can-be-attended/">#1353 Maximum Number of Events That Can Be Attended</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>idle → jump to next arrival; push arrived (len, i); pop; time += len.</p></div></div>
