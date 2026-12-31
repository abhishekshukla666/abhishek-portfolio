---
{
 "title": "Minimum Obstacle Removal to Reach Corner",
 "lc": 2290,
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
 "weight": 29,
 "technique": "Entering an obstacle costs 1, an empty cell 0",
 "description": "grid has 0 (empty) and 1 (obstacle). Moving into an obstacle requires removing it. Return the minimum number of obstacles to remove to go from the top-left",
 "problem": [
  "grid has 0 (empty) and 1 (obstacle). Moving into an obstacle requires removing it. Return the minimum number of obstacles to remove to go from the top-left to the bottom-right.",
  "Edge weights are only 0 or 1. Dijkstra works, but there's a faster special case: 0-1 BFS. Keep one queue per cost level: moving into an empty cell stays on the current level, into an obstacle goes to the next."
 ],
 "constraints": [
  "1 ≤ m, n; m · n ≤ 10⁵; the corners are empty."
 ],
 "example": "[[0, 1, 1],\n [1, 1, 0],\n [1, 1, 0]] → 2\n[[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]]\n→ 0",
 "exampleNote": "Second: a winding path avoids every obstacle.",
 "approachCount": 2,
 "best": {
  "time": "O(mn)",
  "space": "O(mn)"
 },
 "prev": {
  "title": "Minimum Weighted Subgraph With the Required Paths",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-weighted-subgraph-with-the-required-paths/"
 },
 "next": {
  "title": "Minimum Cost to Make at Least One Valid Path in a Grid",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dijkstra" time="O(mn log mn)" space="O(mn)" >}}
<p><b>Idea.</b> cost to enter a cell = its value. Pop the cheapest; the corner's first pop is optimal.</p>

<ol><li>Heap (0, 0, 0).</li><li>Pop; corner → k; stale → skip.</li><li>k + grid value improves → push.</li></ol>

```swift
func minimumObstacles(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }
    best[0][0] = 0; h.push((0, 0, 0))
    while let t = h.pop() {
        let (k, r, c) = t
        if r == m - 1 && c == n - 1 { return k }
        if k > best[r][c] { continue }
        for (dr, dc) in dirs {
            let a = r + dr, b = c + dc
            guard a >= 0, a < m, b >= 0, b < n,
                  k + grid[a][b] < best[a][b] else { continue }
            best[a][b] = k + grid[a][b]
            h.push((best[a][b], a, b))
        }
    }
    return -1
}
```

<p class="dsa-note">Correct, but the heap is overkill for 0/1 weights.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="0-1 BFS with one queue per level" time="O(mn)" space="O(mn)" >}}
<p><b>Idea.</b> cur holds cells reached with cost k. Moving into an empty cell keeps cost k, so it goes on cur (processed in this same pass); an obstacle costs k + 1 and goes on next. Skip entries whose best cost has since improved.</p>

<ol><li>cur = [(0, 0)], k = 0.</li><li>Pop from cur; corner → k.</li><li>Weight 0 → cur, weight 1 → next.</li><li>cur = next; k += 1.</li></ol>

```swift
func minimumObstacles(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: m)
    best[0][0] = 0
    var cur = [(0, 0)], k = 0  // cells reached with cost k
    while !cur.isEmpty {
        var next: [(Int, Int)] = [], i = 0
        while i < cur.count {  // cur can grow while we scan it
            let (r, c) = cur[i]; i += 1
            if best[r][c] != k { continue }  // improved since queued
            if r == m - 1 && c == n - 1 { return k }
            for (dr, dc) in dirs {
                let a = r + dr, b = c + dc
                guard a >= 0, a < m, b >= 0, b < n,
                      k + grid[a][b] < best[a][b] else { continue }
                best[a][b] = k + grid[a][b]
                if grid[a][b] == 0 { cur.append((a, b)) }
                else { next.append((a, b)) }
            }
        }
        cur = next; k += 1
    }
    return -1
}
```

<p class="dsa-note">Same effect as a deque (0-weights to the front) without needing one.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0, 1, 1], [1, 1, 0], [1, 1, 0]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Level k</th><th>Cells at cost k</th><th>Next level gets</th></tr></thead><tbody><tr><td>0</td><td>(0,0)</td><td>(0,1) (1,0)</td></tr><tr><td>1</td><td>(0,1) (1,0)</td><td>(0,2) (1,1) (2,0)</td></tr><tr class="hit"><td>2</td><td>(0,2) → (1,2) → (2,2) free</td><td>corner at cost 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Dijkstra</td><td>O(mn log mn)</td><td>O(mn)</td><td>General weights</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>0-1 BFS</td><td>O(mn)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Weights are only <b>0 or 1</b> → 0-1 BFS (deque, or one queue per cost level).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No obstacles → 0 · 1 × 1 grid · every path blocked by many obstacles.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/">#1368 Minimum Cost to Make at Least One Valid Path</a> · <a href="/notes/dsa/graphs-i-traversal/shortest-path-in-a-grid-with-obstacles-elimination/">#1293 Shortest Path in a Grid with Obstacles Elimination</a> · #2577 Minimum Time to Visit a Cell</p></div><div class="tk hue-green"><span class="num">In one line</span><p>0-weight → same level queue, 1-weight → next level; skip stale entries.</p></div></div>
