---
{
 "title": "Process Tasks Using Servers",
 "lc": 1882,
 "difficulty": "Medium",
 "tags": [
  "Two heaps",
  "Simulation"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Greedy + heap scheduling",
 "weight": 17,
 "technique": "Free servers by (weight, index); busy servers by (free time, weight, index)",
 "description": "Task j arrives at second j and takes tasks[j] seconds. Tasks are assigned in order to the free server with the smallest weight (ties → smaller index). If n",
 "problem": [
  "Task j arrives at second j and takes tasks[j] seconds. Tasks are assigned in order to the free server with the smallest weight (ties → smaller index). If none is free, the task waits for the first server to free up. Return the server each task runs on.",
  "Two pools: free servers ordered by (weight, index), and busy servers ordered by when they free up. Before assigning, move every server whose time has come back into the free pool."
 ],
 "constraints": [
  "1 ≤ n, m ≤ 2 · 10⁵; weights and times up to 2 · 10⁵."
 ],
 "example": "servers = [3, 3, 2]\ntasks = [1, 2, 3, 2, 1, 2]\n→ [2, 2, 0, 2, 1, 2]",
 "exampleNote": "Task 5 waits until second 5, when all three are free again.",
 "approachCount": 2,
 "best": {
  "time": "O((n + m) log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Single-Threaded CPU",
  "url": "/notes/dsa/heaps-and-priority-queues/single-threaded-cpu/"
 },
 "next": {
  "title": "Minimum Cost to Connect Sticks",
  "url": "/notes/dsa/heaps-and-priority-queues/minimum-cost-to-connect-sticks/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan the servers for each task" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> keep freeAt per server. For each task the clock is max(j, previous assignment time); if all servers are busy, jump to the earliest freeAt. Then scan for the best free server.</p>

<ol><li>time = max(time, j).</li><li>All busy → time = min(freeAt).</li><li>Best free (weight, index) → freeAt = time + len.</li></ol>

```swift
func assignTasks(_ servers: [Int], _ tasks: [Int]) -> [Int] {
    var freeAt = [Int](repeating: 0, count: servers.count)
    var ans: [Int] = [], time = 0
    for (j, len) in tasks.enumerated() {
        time = max(time, j)
        if freeAt.allSatisfy({ $0 > time }) {
            time = freeAt.min()!  // wait for the first finisher
        }
        var pick = -1
        for s in servers.indices where freeAt[s] <= time {
            if pick < 0 || (servers[s], s) < (servers[pick], pick) {
                pick = s
            }
        }
        freeAt[pick] = time + len; ans.append(pick)
    }
    return ans
}
```

<p class="dsa-note">Tasks are assigned in order, so the clock never goes backwards.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two heaps: free and busy" time="O((n + m) log n)" space="O(n)" >}}
<p><b>Idea.</b> free orders by (weight, index); busy orders by (free time, weight, index). For each task: set the clock, release every busy server finished by then, take the best free one.</p>

<ol><li>time = max(time, j); free empty → time = busy.top's free time.</li><li>Release busy servers with free time ≤ time.</li><li>Pop free (w, i); push busy (time + len, w, i).</li></ol>

```swift
func assignTasks(_ servers: [Int], _ tasks: [Int]) -> [Int] {
    var free = Heap<(Int, Int)> { $0 < $1 }       // (weight, i)
    var busy = Heap<(Int, Int, Int)> { $0 < $1 }  // (at, w, i)
    for (i, w) in servers.enumerated() { free.push((w, i)) }
    var ans: [Int] = [], time = 0
    for (j, len) in tasks.enumerated() {
        time = max(time, j)
        if free.isEmpty { time = busy.top!.0 }  // wait
        while let b = busy.top, b.0 <= time {
            busy.pop(); free.push((b.1, b.2))
        }
        let (w, i) = free.pop()!
        busy.push((time + len, w, i)); ans.append(i)
    }
    return ans
}
```

<p class="dsa-note">Each assignment and release costs O(log n).</p><p class="dsa-why"><b>Swift note:</b> tuples of Comparable values support <code>&lt;</code> up to six elements, comparing left to right, so <code>{ $0 &lt; $1 }</code> gives the (weight, index) tie-break for free.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Task j</th><th>time</th><th>Released</th><th>Picked (w, i)</th><th>Busy until</th></tr></thead><tbody><tr><td>0</td><td>0</td><td></td><td>(2, 2)</td><td>1</td></tr><tr><td>1</td><td>1</td><td>server 2</td><td>(2, 2)</td><td>3</td></tr><tr><td>2</td><td>2</td><td></td><td>(3, 0)</td><td>5</td></tr><tr><td>3</td><td>3</td><td>server 2</td><td>(2, 2)</td><td>5</td></tr><tr><td>4</td><td>4</td><td></td><td>(3, 1)</td><td>5</td></tr><tr class="hit"><td>5</td><td>5 (wait)</td><td>2, 0, 1</td><td>(2, 2)</td><td>7 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan servers</td><td>O(m · n)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two heaps</td><td>O((n + m) log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Resources become busy until time t and are picked by a priority → <b>free heap + busy heap</b> keyed by release time.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All servers busy (clock jumps) · equal weights · many servers freeing at the same time.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/meeting-rooms-iii/">#2402 Meeting Rooms III</a> · <a href="/notes/dsa/heaps-and-priority-queues/single-threaded-cpu/">#1834 Single-Threaded CPU</a> · <a href="/notes/dsa/intervals/meeting-rooms-ii/">#253 Meeting Rooms II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>time = max(time, j); free empty → jump; release busy ≤ time; pop free; push busy (time + len, w, i).</p></div></div>
