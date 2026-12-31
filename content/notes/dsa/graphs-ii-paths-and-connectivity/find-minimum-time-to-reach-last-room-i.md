---
{
 "title": "Find Minimum Time to Reach Last Room I",
 "lc": 3341,
 "difficulty": "Medium",
 "tags": [
  "Dijkstra",
  "Waiting time"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 24,
 "technique": "Arrival = max(now, opening time) + 1",
 "description": "moveTime[i][j] is the earliest time you may start moving into room (i, j). You start at (0, 0) at time 0, and each move to an adjacent room takes 1 second.",
 "problem": [
  "moveTime[i][j] is the earliest time you may start moving into room (i, j). You start at (0, 0) at time 0, and each move to an adjacent room takes 1 second. Return the minimum time to reach the bottom-right room.",
  "Waiting is allowed, so stepping from a room reached at time t into a neighbour arrives at max(t, moveTime) + 1. Arrival times only grow along a path, so Dijkstra on arrival time works."
 ],
 "constraints": [
  "2 ≤ n, m ≤ 50; 0 ≤ moveTime ≤ 10⁹."
 ],
 "example": "[[0, 4], [4, 4]] → 6\n[[0, 0, 0], [0, 0, 0]] → 3\n[[0, 1], [1, 2]] → 3",
 "exampleNote": "First: wait until 4, step to (1, 0) at 5, then (1, 1) at 6.",
 "approachCount": 2,
 "best": {
  "time": "O(nm log nm)",
  "space": "O(nm)"
 },
 "prev": {
  "title": "The Maze II",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/the-maze-ii/"
 },
 "next": {
  "title": "Minimum Cost to Convert String I",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-cost-to-convert-string-i/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Relax every move until nothing improves" time="O((n · m)²)" space="O(n · m)" >}}
<p><b>Idea.</b> sweep the grid repeatedly, lowering each neighbour's arrival time through max(t, moveTime) + 1, until a sweep changes nothing.</p>

<ol><li>time[0][0] = 0, others ∞.</li><li>Sweep all cells and neighbours.</li><li>Repeat until stable.</li></ol>

```swift
func minTimeToReach(_ moveTime: [[Int]]) -> Int {
    let n = moveTime.count, m = moveTime[0].count
    var time = [[Int]](repeating: [Int](repeating: .max, count: m),
                       count: n)
    time[0][0] = 0
    var changed = true
    while changed {
        changed = false
        for r in 0..<n {
            for c in 0..<m where time[r][c] != .max {
                for (dr, dc) in dirs {
                    let a = r + dr, b = c + dc
                    guard a >= 0, a < n, b >= 0, b < m else { continue }
                    let arrive = max(time[r][c], moveTime[a][b]) + 1
                    if arrive < time[a][b] { time[a][b] = arrive; changed = true }
                }
            }
        }
    }
    return time[n - 1][m - 1]
}
```

<p class="dsa-note">Bellman-Ford on a grid; each sweep is cheap but many may be needed.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dijkstra on arrival time" time="O(nm log nm)" space="O(nm)" >}}
<p><b>Idea.</b> pop the earliest arrival; push neighbours at max(t, moveTime) + 1 when that's an improvement. The target's first pop is optimal.</p>

<ol><li>Heap (0, 0, 0).</li><li>Pop (t, r, c); target → t; stale → skip.</li><li>arrive = max(t, moveTime[a][b]) + 1.</li></ol>

```swift
func minTimeToReach(_ moveTime: [[Int]]) -> Int {
    let n = moveTime.count, m = moveTime[0].count
    var time = [[Int]](repeating: [Int](repeating: .max, count: m),
                       count: n)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (time, r, c)
    time[0][0] = 0; h.push((0, 0, 0))
    while let e = h.pop() {
        let (t, r, c) = e
        if r == n - 1 && c == m - 1 { return t }
        if t > time[r][c] { continue }
        for (dr, dc) in dirs {
            let a = r + dr, b = c + dc
            guard a >= 0, a < n, b >= 0, b < m else { continue }
            let arrive = max(t, moveTime[a][b]) + 1  // wait, then move
            if arrive < time[a][b] {
                time[a][b] = arrive; h.push((arrive, a, b))
            }
        }
    }
    return -1
}
```

<p class="dsa-note">A cheap wait now never makes later rooms open sooner, so earliest-first is safe.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0, 4], [4, 4]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (t, room)</th><th>Neighbour arrivals</th></tr></thead><tbody><tr><td>(0, (0,0))</td><td>(0,1): max(0, 4) + 1 = 5 · (1,0): 5</td></tr><tr><td>(5, (0,1))</td><td>(1,1): max(5, 4) + 1 = 6</td></tr><tr><td>(5, (1,0))</td><td>(1,1): 6, no better</td></tr><tr class="hit"><td>(6, (1,1))</td><td>target → 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Relax until stable</td><td>O((nm)²)</td><td>O(nm)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dijkstra</td><td>O(nm log nm)</td><td>O(nm)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Edges usable only after a time → Dijkstra with <b>arrival = max(now, open) + cost</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Large opening times (Int is 64-bit) · all zero → plain distance · start time fixed at 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#3342 Find Minimum Time to Reach Last Room II · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/swim-in-rising-water/">#778 Swim in Rising Water</a> · #2577 Minimum Time to Visit a Cell In a Grid</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Dijkstra; next = max(t, moveTime[next]) + 1.</p></div></div>
