---
{
 "title": "Task Scheduler",
 "lc": 621,
 "difficulty": "Medium",
 "tags": [
  "Max-heap",
  "Cooldown queue",
  "Math"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Greedy + heap scheduling",
 "weight": 13,
 "technique": "Run the most remaining task; the busiest letter sets the frame",
 "description": "Each task takes one unit of time. The same letter must wait at least n units between two runs; the CPU may idle. Return the fewest units needed to finish a",
 "problem": [
  "Each task takes one unit of time. The same letter must wait at least n units between two runs; the CPU may idle. Return the fewest units needed to finish all tasks.",
  "The most frequent letter is the bottleneck: its runs need n gaps between them. Either simulate (always run the task with the most copies left, park it in a cooldown queue), or count the frame it forces directly."
 ],
 "constraints": [
  "1 ≤ tasks.length ≤ 10⁴; uppercase letters; 0 ≤ n ≤ 100."
 ],
 "example": "[A, A, A, B, B, B], n = 2 → 8\n[A, A, A, B, B, B], n = 0 → 6\n[A × 6, B…G once], n = 2 → 16",
 "exampleNote": "First: A B idle A B idle A B.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(26)"
 },
 "prev": {
  "title": "Smallest Range Covering Elements from K Lists",
  "url": "/notes/dsa/heaps-and-priority-queues/smallest-range-covering-elements-from-k-lists/"
 },
 "next": {
  "title": "Reorganize String",
  "url": "/notes/dsa/heaps-and-priority-queues/reorganize-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Simulate with a max-heap and a cooldown queue" time="O(T log 26)" space="O(26)" >}}
<p><b>Idea.</b> each tick, run the task with the most copies left. If copies remain, it waits in a queue until tick + n, then rejoins the heap. Idle ticks happen when the heap is empty.</p>

<ol><li>time += 1; pop the largest count, if any.</li><li>Count &gt; 1 → queue (count − 1, time + n).</li><li>Queue front ready at this time → back into the heap.</li><li>Loop while either holds tasks.</li></ol>

```swift
func leastInterval(_ tasks: [Character], _ n: Int) -> Int {
    var count: [Character: Int] = [:]
    for t in tasks { count[t, default: 0] += 1 }
    var ready = Heap<Int>(by: >)  // copies left, per letter
    for c in count.values { ready.push(c) }
    var cooling: [(left: Int, at: Int)] = [], head = 0
    var time = 0
    while !ready.isEmpty || head < cooling.count {
        time += 1
        if let c = ready.pop(), c > 1 {
            cooling.append((c - 1, time + n))
        }
        if head < cooling.count && cooling[head].at == time {
            ready.push(cooling[head].left); head += 1
        }
    }
    return time
}
```

<p class="dsa-note">T is the answer itself, at most tasks × (n + 1).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Count the frame the busiest task forces" time="O(n)" space="O(26)" >}}
<p><b>Idea.</b> with top = highest count, there are top − 1 full blocks of n + 1 slots, plus a last row holding every letter that also has count top. If other tasks overflow the idle slots, no idling is needed and the answer is just tasks.count.</p>

<ol><li>top = max count; ties = letters with that count.</li><li>frame = (top − 1) · (n + 1) + ties.</li><li>Return max(tasks.count, frame).</li></ol>

```swift
func leastInterval(_ tasks: [Character], _ n: Int) -> Int {
    var count: [Character: Int] = [:]
    for t in tasks { count[t, default: 0] += 1 }
    let top = count.values.max()!
    let ties = count.values.filter { $0 == top }.count
    return max(tasks.count, (top - 1) * (n + 1) + ties)
}
```

<p class="dsa-note">O(tasks) to count; the formula itself is O(1).</p><p class="dsa-why"><b>Why max:</b> A _ _ A _ _ A needs (3 − 1) · 3 + 1 = 7 slots. Other letters fill the gaps; if there are more tasks than slots, extra columns are added and nothing idles, so the time is the task count.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[A, A, A, B, B, B], n = 2 · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>time</th><th>Runs</th><th>Cooling (left, at)</th><th>Ready after</th></tr></thead><tbody><tr><td>1</td><td>A (3)</td><td>(2, 3)</td><td>3</td></tr><tr><td>2</td><td>B (3)</td><td>(2, 3) (2, 4)</td><td></td></tr><tr><td>3</td><td>idle</td><td>(2, 4)</td><td>2</td></tr><tr><td>4</td><td>A (2)</td><td>(1, 6)</td><td>2</td></tr><tr><td>5</td><td>B (2)</td><td>(1, 6) (1, 7)</td><td></td></tr><tr><td>6</td><td>idle</td><td>(1, 7)</td><td>1</td></tr><tr class="hit"><td>7, 8</td><td>A, B</td><td></td><td>done → 8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Heap + queue</td><td>O(T log 26)</td><td>O(26)</td><td>Shows the schedule</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Frame formula</td><td>O(tasks)</td><td>O(26)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Same item needs a gap of n → the <b>most frequent</b> item dictates the frame; simulate with heap + cooldown queue.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 0 → tasks.count · several letters tie for top · more letters than gaps.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/reorganize-string/">#767 Reorganize String</a> · #358 Rearrange String k Distance Apart · <a href="/notes/dsa/heaps-and-priority-queues/longest-happy-string/">#1405 Longest Happy String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>max(tasks.count, (top − 1) · (n + 1) + ties).</p></div></div>
