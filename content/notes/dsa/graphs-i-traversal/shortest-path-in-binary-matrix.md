---
{
 "title": "Shortest Path in Binary Matrix",
 "lc": 1091,
 "difficulty": "Medium",
 "tags": [
  "BFS",
  "8 directions",
  "A*"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 16,
 "technique": "BFS over 8 neighbours; first arrival at the corner wins",
 "description": "In an n × n grid of 0s and 1s, return the length (number of cells) of the shortest clear path from the top-left to the bottom-right, moving in any of 8 dir",
 "problem": [
  "In an n × n grid of 0s and 1s, return the length (number of cells) of the shortest clear path from the top-left to the bottom-right, moving in any of 8 directions through 0s. Return −1 if none exists.",
  "Every move costs the same, so BFS finds the shortest path: the first time the corner is dequeued, its distance is final. A* adds a sense of direction by also counting the moves still needed, so it usually explores fewer cells."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; start and end must both be 0."
 ],
 "example": "[[0, 1], [1, 0]] → 2\n[[0, 0, 0],\n [1, 1, 0],\n [1, 1, 0]] → 4\n[[1, 0, 0], …] → -1",
 "exampleNote": "Path length counts cells, so a 1 × 1 grid of 0 gives 1.",
 "approachCount": 2,
 "best": {
  "time": "O(n² log n)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Walls and Gates",
  "url": "/notes/dsa/graphs-i-traversal/walls-and-gates/"
 },
 "next": {
  "title": "Open the Lock",
  "url": "/notes/dsa/graphs-i-traversal/open-the-lock/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS with a distance grid" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> dist[0][0] = 1. Pop cells in order; any of the 8 neighbours that is clear and unvisited gets dist + 1.</p>

<ol><li>Blocked start or end → −1.</li><li>Pop; reached the corner → return dist.</li><li>dr, dc in −1…1: clear and dist 0 → dist + 1, queue.</li></ol>

```swift
func shortestPathBinaryMatrix(_ grid: [[Int]]) -> Int {
    let n = grid.count
    guard grid[0][0] == 0, grid[n - 1][n - 1] == 0 else { return -1 }
    var dist = [[Int]](repeating: [Int](repeating: 0, count: n),
                       count: n)
    dist[0][0] = 1  // the length counts cells
    var q = [(0, 0)], head = 0
    while head < q.count {
        let (r, c) = q[head]; head += 1
        if r == n - 1 && c == n - 1 { return dist[r][c] }
        for dr in -1...1 {
            for dc in -1...1 {
                let nr = r + dr, nc = c + dc
                if nr >= 0, nr < n, nc >= 0, nc < n,
                   grid[nr][nc] == 0, dist[nr][nc] == 0 {
                    dist[nr][nc] = dist[r][c] + 1; q.append((nr, nc))
                }
            }
        }
    }
    return -1
}
```

<p class="dsa-note">(0, 0) offset skips itself because its dist is already set.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="A* with the Chebyshev distance" time="O(n² log n)" space="O(n²)" >}}
<p><b>Idea.</b> order the frontier by g + h, where g is the path so far and h = max(rows left, columns left) is the fewest moves still possible with diagonals. h never overestimates, so the first time the corner is popped its g is optimal.</p>

<ol><li>Heap of (g + h, g, r, c), smallest first.</li><li>Pop; stale (g &gt; best) → skip; corner → return g.</li><li>Neighbour improves best → push with g + 1.</li></ol>

```swift
func shortestPathBinaryMatrix(_ grid: [[Int]]) -> Int {
    let n = grid.count
    guard grid[0][0] == 0, grid[n - 1][n - 1] == 0 else { return -1 }
    func h(_ r: Int, _ c: Int) -> Int { max(n - 1 - r, n - 1 - c) }
    var best = [[Int]](repeating: [Int](repeating: .max, count: n),
                       count: n)
    var open = Heap<(Int, Int, Int, Int)> { $0 < $1 }  // f, g, r, c
    best[0][0] = 1
    open.push((1 + h(0, 0), 1, 0, 0))
    while let t = open.pop() {
        let (g, r, c) = (t.1, t.2, t.3)
        if r == n - 1 && c == n - 1 { return g }
        if g > best[r][c] { continue }  // a stale entry
        for dr in -1...1 {
            for dc in -1...1 {
                let nr = r + dr, nc = c + dc
                guard nr >= 0, nr < n, nc >= 0, nc < n,
                      grid[nr][nc] == 0, g + 1 < best[nr][nc]
                else { continue }
                best[nr][nc] = g + 1
                open.push((g + 1 + h(nr, nc), g + 1, nr, nc))
            }
        }
    }
    return -1
}
```

<p class="dsa-note">Same worst case as BFS, but heads toward the goal on open grids.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0, 0, 0], [1, 1, 0], [1, 1, 0]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (f, g, cell)</th><th>Pushed</th></tr></thead><tbody><tr><td>(3, 1, (0, 0))</td><td>(4, 2, (0, 1))</td></tr><tr><td>(4, 2, (0, 1))</td><td>(5, 3, (0, 2)), (4, 3, (1, 2))</td></tr><tr><td>(4, 3, (1, 2))</td><td>(4, 4, (2, 2))</td></tr><tr class="hit"><td>(4, 4, (2, 2))</td><td>corner → 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS</td><td>O(n²)</td><td>O(n²)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>A*</td><td>O(n² log n)</td><td>O(n²)</td><td>Large open grids</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fewest steps on an unweighted grid → <b>BFS</b>; add an admissible heuristic → <b>A*</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Blocked start or end → −1 · n = 1 → 1 · diagonal-only path.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/shortest-path-in-a-grid-with-obstacles-elimination/">#1293 Shortest Path in a Grid with Obstacles Elimination</a> · <a href="/notes/dsa/graphs-i-traversal/rotting-oranges/">#994 Rotting Oranges</a> · #1730 Shortest Path to Get Food</p></div><div class="tk hue-green"><span class="num">In one line</span><p>BFS over 8 directions; dist counts cells; first arrival at the corner.</p></div></div>
