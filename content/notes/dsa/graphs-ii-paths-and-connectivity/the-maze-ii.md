---
{
 "title": "The Maze II",
 "lc": 505,
 "difficulty": "Medium",
 "tags": [
  "Dijkstra",
  "Rolling moves",
  "Premium"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 23,
 "technique": "A move rolls until a wall; its cost is the cells rolled",
 "description": "A ball rolls in a maze (0 = empty, 1 = wall) until it hits a wall, then can pick a new direction. Return the shortest distance (cells travelled) for it to ",
 "problem": [
  "A ball rolls in a maze (0 = empty, 1 = wall) until it hits a wall, then can pick a new direction. Return the shortest distance (cells travelled) for it to stop exactly at destination, or −1.",
  "Stopping points are nodes; a roll is an edge whose weight is the number of cells crossed. Rolls have different lengths, so plain BFS isn't enough: use Dijkstra, or keep re-queueing a stop whenever its distance improves."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 100; the border acts as a wall.",
  "LeetCode Premium problem."
 ],
 "example": "maze = [[0,0,1,0,0],\n        [0,0,0,0,0],\n        [0,0,0,1,0],\n        [1,1,0,1,1],\n        [0,0,0,0,0]]\nstart [0, 4], destination [4, 4] → 12",
 "exampleNote": "left, down, left, down, right, down, right.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n · log(m · n) · max(m, n))",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Path With Maximum Minimum Value",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-minimum-value/"
 },
 "next": {
  "title": "Find Minimum Time to Reach Last Room I",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/find-minimum-time-to-reach-last-room-i/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS that re-queues on improvement (SPFA)" time="O(m · n · max(m, n)) typical" space="O(m · n)" >}}
<p><b>Idea.</b> from each stop, roll in four directions. If the roll reaches a stop with a shorter total than recorded, update and queue it again.</p>

<ol><li>dist[start] = 0; queue start.</li><li>Pop; roll 4 ways counting steps.</li><li>Shorter → update dist, queue the stop.</li></ol>

```swift
func shortestDistance(_ maze: [[Int]], _ start: [Int],
                      _ destination: [Int]) -> Int {
    let m = maze.count, n = maze[0].count
    var dist = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    dist[start[0]][start[1]] = 0
    var q = [(start[0], start[1])], head = 0
    while head < q.count {
        let (r, c) = q[head]; head += 1
        for (dr, dc) in dirs {
            let (a, b, k) = roll(maze, r, c, dr, dc)
            if dist[r][c] + k < dist[a][b] {  // shorter: try again
                dist[a][b] = dist[r][c] + k; q.append((a, b))
            }
        }
    }
    let d = dist[destination[0]][destination[1]]
    return d == .max ? -1 : d
}

func roll(_ maze: [[Int]], _ r: Int, _ c: Int,
          _ dr: Int, _ dc: Int) -> (Int, Int, Int) {
    var r = r, c = c, steps = 0
    while r + dr >= 0, r + dr < maze.count, c + dc >= 0,
          c + dc < maze[0].count, maze[r + dr][c + dc] == 0 {
        r += dr; c += dc; steps += 1
    }
    return (r, c, steps)  // stopping cell and cells rolled
}
```

<p class="dsa-note">A stop can be processed several times.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dijkstra over stopping points" time="O(m · n · log(m · n) · max(m, n))" space="O(m · n)" >}}
<p><b>Idea.</b> pop the stop with the smallest distance; its distance is final. The destination's first pop is the answer.</p>

<ol><li>Heap (0, start).</li><li>Pop; destination → return; stale → skip.</li><li>Roll 4 ways; push improvements.</li></ol>

```swift
func shortestDistance(_ maze: [[Int]], _ start: [Int],
                      _ destination: [Int]) -> Int {
    let m = maze.count, n = maze[0].count
    var dist = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (dist, r, c)
    dist[start[0]][start[1]] = 0
    h.push((0, start[0], start[1]))
    while let t = h.pop() {
        let (d, r, c) = t
        if [r, c] == destination { return d }
        if d > dist[r][c] { continue }
        for (dr, dc) in dirs {
            let (a, b, k) = roll(maze, r, c, dr, dc)
            if d + k < dist[a][b] {
                dist[a][b] = d + k; h.push((d + k, a, b))
            }
        }
    }
    return -1
}
```

<p class="dsa-note">Each roll costs up to max(m, n) steps to simulate.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2 (one shortest route)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Roll</th><th>From → to</th><th>Cells</th><th>Total</th></tr></thead><tbody><tr><td>left</td><td>(0,4) → (0,3)</td><td>1</td><td>1</td></tr><tr><td>down</td><td>(0,3) → (1,3)</td><td>1</td><td>2</td></tr><tr><td>left</td><td>(1,3) → (1,0)</td><td>3</td><td>5</td></tr><tr><td>down</td><td>(1,0) → (2,0)</td><td>1</td><td>6</td></tr><tr class="hit"><td>right, down, right</td><td>(2,0) → (2,2) → (4,2) → (4,4)</td><td>2 + 2 + 2</td><td>12 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>SPFA re-queue</td><td>varies</td><td>O(mn)</td><td>Simple code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dijkstra</td><td>O(mn log mn · L)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Moves of <b>different lengths</b> → weighted graph → Dijkstra (BFS only works when every move costs the same).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Ball can pass the destination without stopping · start equals a dead end · unreachable → −1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#490 The Maze · #499 The Maze III · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/network-delay-time/">#743 Network Delay Time</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>roll until a wall (count cells); Dijkstra over stopping cells.</p></div></div>
