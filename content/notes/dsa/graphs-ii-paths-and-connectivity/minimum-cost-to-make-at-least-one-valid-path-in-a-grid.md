---
{
 "title": "Minimum Cost to Make at Least One Valid Path in a Grid",
 "lc": 1368,
 "difficulty": "Hard",
 "tags": [
  "0-1 BFS",
  "Dijkstra"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "0-1 BFS",
 "weight": 30,
 "technique": "Follow the arrow for free; any other direction costs 1",
 "description": "Each cell has an arrow: 1 right, 2 left, 3 down, 4 up. You may change a cell's arrow for cost 1 (once per cell). Return the minimum cost for a path that fo",
 "problem": [
  "Each cell has an arrow: 1 right, 2 left, 3 down, 4 up. You may change a cell's arrow for cost 1 (once per cell). Return the minimum cost for a path that follows arrows from the top-left to the bottom-right.",
  "Moving in the arrow's direction is free; moving any other way means changing that arrow, cost 1. Changing an arrow twice never helps, so this is a shortest path with weights 0 and 1, which is exactly what 0-1 BFS handles."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 100."
 ],
 "example": "[[1,1,1,1],\n [2,2,2,2],\n [1,1,1,1],\n [2,2,2,2]] → 3\n[[1,1,3],[3,2,2],[1,1,4]] → 0",
 "exampleNote": "First: change three arrows to go down at the ends of rows.",
 "approachCount": 2,
 "best": {
  "time": "O(mn)",
  "space": "O(mn)"
 },
 "prev": {
  "title": "Minimum Obstacle Removal to Reach Corner",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-obstacle-removal-to-reach-corner/"
 },
 "next": {
  "title": "Min Cost to Connect All Points",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/min-cost-to-connect-all-points/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dijkstra" time="O(mn log mn)" space="O(mn)" >}}
<p><b>Idea.</b> from each cell, the arrow's direction costs 0 and the other three cost 1.</p>

<ol><li>move = [(0, 1), (0, −1), (1, 0), (−1, 0)] for arrows 1 … 4.</li><li>w = arrow == direction ? 0 : 1.</li><li>Standard Dijkstra to the corner.</li></ol>

```swift
func minCost(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    let move = [(0, 1), (0, -1), (1, 0), (-1, 0)]  // arrows 1…4
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }
    best[0][0] = 0; h.push((0, 0, 0))
    while let t = h.pop() {
        let (k, r, c) = t
        if r == m - 1 && c == n - 1 { return k }
        if k > best[r][c] { continue }
        for (d, (dr, dc)) in move.enumerated() {
            let a = r + dr, b = c + dc
            let w = grid[r][c] == d + 1 ? 0 : 1  // follow or change
            guard a >= 0, a < m, b >= 0, b < n,
                  k + w < best[a][b] else { continue }
            best[a][b] = k + w; h.push((k + w, a, b))
        }
    }
    return -1
}
```

<p class="dsa-note">Index d of move matches arrow d + 1.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="0-1 BFS with one queue per level" time="O(mn)" space="O(mn)" >}}
<p><b>Idea.</b> the same graph, processed level by level: free moves extend the current level, paid moves go to the next.</p>

<ol><li>cur = [(0, 0)], k = 0.</li><li>w 0 → cur; w 1 → next.</li><li>Skip stale; corner → k.</li></ol>

```swift
func minCost(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    let move = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    best[0][0] = 0
    var cur = [(0, 0)], k = 0
    while !cur.isEmpty {
        var next: [(Int, Int)] = [], i = 0
        while i < cur.count {
            let (r, c) = cur[i]; i += 1
            if best[r][c] != k { continue }
            if r == m - 1 && c == n - 1 { return k }
            for (d, (dr, dc)) in move.enumerated() {
                let a = r + dr, b = c + dc
                let w = grid[r][c] == d + 1 ? 0 : 1
                guard a >= 0, a < m, b >= 0, b < n,
                      k + w < best[a][b] else { continue }
                best[a][b] = k + w
                if w == 0 { cur.append((a, b)) } else { next.append((a, b)) }
            }
        }
        cur = next; k += 1
    }
    return -1
}
```

<p class="dsa-note">Identical structure to Minimum Obstacle Removal.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the first example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Level k</th><th>Reached free at this cost</th></tr></thead><tbody><tr><td>0</td><td>row 0: (0,0) → (0,3)</td></tr><tr><td>1</td><td>row 1 via (0,3) down: (1,3) → (1,0)</td></tr><tr><td>2</td><td>row 2 via (1,0) down: (2,0) → (2,3)</td></tr><tr class="hit"><td>3</td><td>(3,3) via (2,3) down → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Dijkstra</td><td>O(mn log mn)</td><td>O(mn)</td><td>General</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>0-1 BFS</td><td>O(mn)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Follow for free, deviate for a fee" → 0/1 edge weights → <b>0-1 BFS</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Arrows already lead to the end → 0 · 1 × 1 grid → 0 · arrows pointing off the grid.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/minimum-obstacle-removal-to-reach-corner/">#2290 Minimum Obstacle Removal to Reach Corner</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/minimum-cost-path-with-edge-reversals/">#3650 Minimum Cost Path with Edge Reversals</a> · <a href="/notes/dsa/graphs-i-traversal/shortest-path-in-a-grid-with-obstacles-elimination/">#1293 Shortest Path in a Grid with Obstacles Elimination</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>w = arrow matches ? 0 : 1; level queues: 0 → cur, 1 → next.</p></div></div>
