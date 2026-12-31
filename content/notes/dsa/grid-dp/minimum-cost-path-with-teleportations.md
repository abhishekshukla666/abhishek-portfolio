---
{
 "title": "Minimum Cost Path with Teleportations",
 "lc": 3651,
 "difficulty": "Hard",
 "tags": [
  "Grid DP",
  "Layers",
  "Sorting by value"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 14,
 "technique": "Layer t = paths with t teleports; a teleport lands on any cell with value ≤ the source",
 "description": "Move right or down from (0, 0) to (m − 1, n − 1); each move costs the value of the cell entered. You may also teleport at most k times, for free, from any ",
 "problem": [
  "Move right or down from (0, 0) to (m − 1, n − 1); each move costs the value of the cell entered. You may also teleport at most k times, for free, from any cell to any cell whose value is ≤ the current cell's value. Return the minimum cost.",
  "Add the number of teleports to the state. Layer 0 is plain Minimum Path Sum. To build layer t, each cell first gets the cheapest layer-(t − 1) cost among all cells of value ≥ its own (a teleport into it), then ordinary right/down walking is applied on top. Sorting cells by value turns the teleport step into a running minimum."
 ],
 "constraints": [
  "2 ≤ m, n ≤ 80; 0 ≤ grid[i][j] ≤ 10⁴; 0 ≤ k ≤ 10."
 ],
 "example": "[[1,3,3],[2,5,4],[4,3,5]], k = 2 → 7\n[[1,2],[2,3],[3,4]], k = 1 → 9",
 "exampleNote": "First: down (2), right (5), then teleport from 5 to the corner (5 ≤ 5).",
 "approachCount": 2,
 "best": {
  "time": "O(k · mn + mn log mn)",
  "space": "O(mn)"
 },
 "prev": {
  "title": "Cherry Pickup",
  "url": "/notes/dsa/grid-dp/cherry-pickup/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dijkstra on (cell, teleports used)" time="O(k · (mn)² log)" space="O(k · mn)" >}}
<p><b>Idea.</b> states are (r, c, t). Walking edges cost the next cell; teleport edges cost 0 to every cell with a smaller or equal value and increase t.</p>

<ol><li>Push (0, 0, 0) with cost 0.</li><li>Pop the cheapest; relax right/down and all teleports.</li><li>First pop of the target is the answer.</li></ol>

```swift
func minCost(_ grid: [[Int]], _ k: Int) -> Int {
    let m = grid.count, n = grid[0].count
    let cells = (0..<m * n).map { ($0 / n, $0 % n) }
    var done = Set<Int>()
    var h = Heap<(Int, Int, Int, Int)> { $0.0 < $1.0 }  // (cost, r, c, t)
    h.push((0, 0, 0, 0))
    while let (d, r, c, t) = h.pop() {
        guard done.insert((r * n + c) * 11 + t).inserted else { continue }
        if r == m - 1 && c == n - 1 { return d }
        if r + 1 < m { h.push((d + grid[r + 1][c], r + 1, c, t)) }
        if c + 1 < n { h.push((d + grid[r][c + 1], r, c + 1, t)) }
        if t < k {
            for (x, y) in cells where grid[x][y] <= grid[r][c] {
                h.push((d, x, y, t + 1))  // free teleport
            }
        }
    }
    return -1
}
```

<p class="dsa-note">The all-cells teleport edges make it slow; it's the correctness reference.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Teleport layers with a running minimum" time="O(k · mn + mn log mn)" space="O(mn)" >}}
<p><b>Idea.</b> walk(start) is Minimum Path Sum seeded with start costs. Sort cells by value descending; groups of equal value share the minimum of the previous layer over all cells with value ≥ theirs. Seed the next walk with those values.</p>

<ol><li>dp = walk(only (0, 0) = 0).</li><li>k times: tele[cell] = running min over value ≥ cell's; dp = walk(tele).</li><li>Return dp[m − 1][n − 1].</li></ol>

```swift
func minCost(_ grid: [[Int]], _ k: Int) -> Int {
    let m = grid.count, n = grid[0].count, INF = Int.max / 2
    func walk(_ start: [[Int]]) -> [[Int]] {  // right/down moves
        var dp = start
        for r in 0..<m {
            for c in 0..<n {
                if r > 0 { dp[r][c] = min(dp[r][c], dp[r - 1][c] + grid[r][c]) }
                if c > 0 { dp[r][c] = min(dp[r][c], dp[r][c - 1] + grid[r][c]) }
            }
        }
        return dp
    }
    let row = [Int](repeating: INF, count: n)
    var start = [[Int]](repeating: row, count: m)
    start[0][0] = 0
    var dp = walk(start)
    let order = (0..<m * n).map { ($0 / n, $0 % n) }
        .sorted { grid[$0.0][$0.1] > grid[$1.0][$1.1] }  // value ↓
    for _ in 0..<k {
        var tele = start, best = INF, i = 0
        while i < order.count {
            let v = grid[order[i].0][order[i].1]
            var j = i
            while j < order.count && grid[order[j].0][order[j].1] == v {
                best = min(best, dp[order[j].0][order[j].1])
                j += 1
            }
            for (r, c) in order[i..<j] { tele[r][c] = best }  // same group
            i = j
        }
        dp = walk(tele)
    }
    return dp[m - 1][n - 1]
}
```

<p class="dsa-note">tele[cell] ≤ dp[cell], so extra teleports never hurt.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1,3,3],[2,5,4],[4,3,5]], k = 2 · approach 2 (rows shown left to right)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Layer</th><th>Row 0</th><th>Row 1</th><th>Row 2</th></tr></thead><tbody><tr><td>t = 0 (walk)</td><td>0 3 6</td><td>2 7 10</td><td>6 9 14</td></tr><tr><td>teleport</td><td>0 3 3</td><td>2 7 6</td><td>6 3 7</td></tr><tr class="hit"><td>t = 1 (walk)</td><td>0 3 3</td><td>2 7 6</td><td>6 3 7 ✓</td></tr><tr><td>t = 2</td><td>no change</td><td></td><td></td></tr></tbody></table></div>

<p class="dsa-note">The corner (value 5) takes the best cost among values ≥ 5: cell (1, 1) at 7.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Dijkstra</td><td>O(k(mn)² log)</td><td>O(k·mn)</td><td>Reference</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Layered DP</td><td>O(k·mn + sort)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Grid path with a <b>limited number of special jumps</b> → one DP layer per jump used; batch the jump step by sorting.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 → Minimum Path Sum (without the start cell) · equal values teleport both ways · start value counts as 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/minimum-path-sum/">#64 Minimum Path Sum</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/cheapest-flights-within-k-stops/">#787 Cheapest Flights Within K Stops</a> · <a href="/notes/dsa/graphs-i-traversal/shortest-path-in-a-grid-with-obstacles-elimination/">#1293 Shortest Path with Obstacles Elimination</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp = walk(start); k times: tele = running min by value ↓; dp = walk(tele).</p></div></div>
