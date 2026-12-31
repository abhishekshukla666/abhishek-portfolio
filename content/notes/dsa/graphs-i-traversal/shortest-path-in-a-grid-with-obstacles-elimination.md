---
{
 "title": "Shortest Path in a Grid with Obstacles Elimination",
 "lc": 1293,
 "difficulty": "Hard",
 "tags": [
  "BFS on (cell, budget)",
  "Pruning"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 23,
 "technique": "State = position plus removals left",
 "description": "In an m × n grid of 0 (empty) and 1 (obstacle), you may remove at most k obstacles. Return the fewest steps from the top-left to the bottom-right, or −1.",
 "problem": [
  "In an m × n grid of 0 (empty) and 1 (obstacle), you may remove at most k obstacles. Return the fewest steps from the top-left to the bottom-right, or −1.",
  "Position alone isn't enough state: reaching a cell with more removals left is better. BFS over (r, c, removals left) is correct. Prune by remembering, per cell, the most removals anyone arrived with; a later arrival with no more is pointless."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 40; 1 ≤ k ≤ m · n; start and end are 0."
 ],
 "example": "[[0, 0, 0],\n [1, 1, 0],\n [0, 0, 0],\n [0, 1, 1],\n [0, 0, 0]], k = 1 → 6\n[[0,1,1],[1,1,1],[1,0,0]], k = 1 → -1",
 "exampleNote": "First: go round the right side and remove the obstacle at (3, 2).",
 "approachCount": 2,
 "best": {
  "time": "O(m · n · k) worst",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Bus Routes",
  "url": "/notes/dsa/graphs-i-traversal/bus-routes/"
 },
 "next": {
  "title": "Is Graph Bipartite?",
  "url": "/notes/dsa/graphs-i-traversal/is-graph-bipartite/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS over (r, c, removals left)" time="O(m · n · k)" space="O(m · n · k)" >}}
<p><b>Idea.</b> each state is a cell plus how many removals remain. Stepping onto an obstacle uses one. Visit each state once.</p>

<ol><li>Queue (0, 0, k).</li><li>Neighbour: left − grid value; ≥ 0 and state unseen → queue.</li><li>Reached the corner → steps.</li></ol>

```swift
func shortestPath(_ grid: [[Int]], _ k: Int) -> Int {
    let m = grid.count, n = grid[0].count
    func key(_ r: Int, _ c: Int, _ left: Int) -> Int {
        (r * n + c) * (k + 1) + left
    }
    var seen: Set = [key(0, 0, k)]
    var q = [(0, 0, k)], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {
            let (r, c, left) = q[head]; head += 1
            if r == m - 1 && c == n - 1 { return steps }
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                guard nr >= 0, nr < m, nc >= 0, nc < n else { continue }
                let nl = left - grid[nr][nc]  // an obstacle costs 1
                if nl >= 0, seen.insert(key(nr, nc, nl)).inserted {
                    q.append((nr, nc, nl))
                }
            }
        }
        steps += 1
    }
    return -1
}
```

<p class="dsa-note">Up to m · n · (k + 1) states.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Keep only the best budget per cell + shortcut" time="O(m · n · k) worst" space="O(m · n)" >}}
<p><b>Idea.</b> BFS reaches cells in step order, so a later arrival is only useful if it brings more removals left. best[r][c] stores the most seen. If k ≥ m + n − 3, a straight L-shaped path can blast through anything.</p>

<ol><li>k ≥ m + n − 3 → m + n − 2.</li><li>best[0][0] = k.</li><li>Neighbour nl &gt; best → update, queue.</li></ol>

```swift
func shortestPath(_ grid: [[Int]], _ k: Int) -> Int {
    let m = grid.count, n = grid[0].count
    if k >= m + n - 3 { return m + n - 2 }  // straight path works
    var best = [[Int]](repeating: [Int](repeating: -1, count: n),
                       count: m)  // most removals left on arrival
    best[0][0] = k
    var q = [(0, 0, k)], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {
            let (r, c, left) = q[head]; head += 1
            if r == m - 1 && c == n - 1 { return steps }
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                guard nr >= 0, nr < m, nc >= 0, nc < n else { continue }
                let nl = left - grid[nr][nc]
                if nl > best[nr][nc] {  // better than any earlier visit
                    best[nr][nc] = nl; q.append((nr, nc, nl))
                }
            }
        }
        steps += 1
    }
    return -1
}
```

<p class="dsa-note">The shortcut also handles huge k instantly.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the first example, k = 1 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>steps</th><th>Reaches</th><th>Removals left</th></tr></thead><tbody><tr><td>1, 2</td><td>(0, 1), (0, 2)</td><td>1</td></tr><tr><td>3, 4</td><td>(1, 2), (2, 2)</td><td>1</td></tr><tr><td>5</td><td>(3, 2) obstacle</td><td>0</td></tr><tr class="hit"><td>6</td><td>(4, 2) corner</td><td>0 → 6 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Going down the left side needs two removals ((1, 0) is blocked too), so it can't win.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS on states</td><td>O(mnk)</td><td>O(mnk)</td><td>Clear and safe</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Best budget + shortcut</td><td>O(mnk) worst</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest path with a <b>resource</b> (removals, fuel, keys) → BFS on (position, resource); prune dominated states.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × 1 grid → 0 · k large enough for a straight path · start next to the end.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/shortest-path-in-binary-matrix/">#1091 Shortest Path in Binary Matrix</a> · #864 Shortest Path to Get All Keys · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/minimum-obstacle-removal-to-reach-corner/">#2290 Minimum Obstacle Removal to Reach Corner</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>state (r, c, left); step onto 1 → left − 1; keep the max left per cell.</p></div></div>
