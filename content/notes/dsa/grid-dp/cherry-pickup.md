---
{
 "title": "Cherry Pickup",
 "lc": 741,
 "difficulty": "Hard",
 "tags": [
  "Grid DP",
  "Two walkers"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 13,
 "technique": "Round trip = two walkers moving together; state (step, r1, r2)",
 "description": "An n × n grid has 1 (cherry), 0 (empty) or −1 (thorn). Walk from top-left to bottom-right moving right/down, then back moving left/up, collecting cherries ",
 "problem": [
  "An n × n grid has 1 (cherry), 0 (empty) or −1 (thorn). Walk from top-left to bottom-right moving right/down, then back moving left/up, collecting cherries (each picked once). Return the most cherries, or 0 if no valid path.",
  "Taking the best first path greedily and then the best second one can fail. Instead, send two walkers from the top-left at the same time. After k steps both are on the anti-diagonal r + c = k, so (k, r1, r2) is the whole state; if they share a cell, count its cherry once."
 ],
 "constraints": [
  "1 ≤ n ≤ 50; grid[0][0] and grid[n − 1][n − 1] are not −1."
 ],
 "example": "[[0,1,-1],[1,0,-1],[1,1,1]] → 5\n[[1,1,-1],[1,-1,1],[-1,1,1]] → 0",
 "exampleNote": "First: down-down-right-right picks 4, the way back picks the 1 at (0, 1).",
 "approachCount": 2,
 "best": {
  "time": "O(n³)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Longest Increasing Path in a Matrix",
  "url": "/notes/dsa/grid-dp/longest-increasing-path-in-a-matrix/"
 },
 "next": {
  "title": "Minimum Cost Path with Teleportations",
  "url": "/notes/dsa/grid-dp/minimum-cost-path-with-teleportations/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memo on (r1, c1, r2)" time="O(n³)" space="O(n³)" >}}
<p><b>Idea.</b> c2 = r1 + c1 − r2 because both walkers took the same number of steps. Each step both move down or right: four combinations.</p>

<ol><li>Off grid or thorn → −∞.</li><li>Both at the end → its value.</li><li>Cherries here (once if same cell) + best of 4 moves.</li></ol>

```swift
func cherryPickup(_ grid: [[Int]]) -> Int {
    let n = grid.count, NEG = Int.min / 4
    var memo: [Int: Int] = [:]
    func f(_ r1: Int, _ c1: Int, _ r2: Int) -> Int {
        let c2 = r1 + c1 - r2  // same number of steps
        if r1 >= n || c1 >= n || r2 >= n || c2 >= n { return NEG }
        if grid[r1][c1] < 0 || grid[r2][c2] < 0 { return NEG }
        if r1 == n - 1 && c1 == n - 1 { return grid[r1][c1] }
        let key = (r1 * 50 + c1) * 50 + r2
        if let v = memo[key] { return v }
        let here = grid[r1][c1] + (r1 == r2 ? 0 : grid[r2][c2])
        let v = here + max(f(r1 + 1, c1, r2 + 1), f(r1 + 1, c1, r2),
                           f(r1, c1 + 1, r2 + 1), f(r1, c1 + 1, r2))
        memo[key] = v
        return v
    }
    return max(0, f(0, 0, 0))
}
```

<p class="dsa-note">max(0, …) turns "no path" into 0.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bottom-up by step, rolling (r1, r2)" time="O(n³)" space="O(n²)" >}}
<p><b>Idea.</b> dp[r1][r2] after k steps; the next layer reads the four previous combinations. Keeping r1 ≤ r2 halves the work since the walkers are interchangeable.</p>

<ol><li>dp[0][0] = grid[0][0].</li><li>For k = 1 … 2n − 2: valid r1 ≤ r2 on the diagonal.</li><li>best of 4 previous + cherries; answer max(0, dp[n − 1][n − 1]).</li></ol>

```swift
func cherryPickup(_ grid: [[Int]]) -> Int {
    let n = grid.count, NEG = Int.min / 4
    let row = [Int](repeating: NEG, count: n)
    var dp = [[Int]](repeating: row, count: n)
    dp[0][0] = grid[0][0]
    for k in stride(from: 1, through: 2 * n - 2, by: 1) {
        var next = [[Int]](repeating: row, count: n)
        for r1 in max(0, k - n + 1)...min(n - 1, k) {
            for r2 in r1...min(n - 1, k) {
                let c1 = k - r1, c2 = k - r2
                if grid[r1][c1] < 0 || grid[r2][c2] < 0 { continue }
                var best = dp[r1][r2]  // both moved right
                if r1 > 0 { best = max(best, dp[r1 - 1][r2]) }
                if r2 > 0 { best = max(best, dp[r1][r2 - 1]) }
                if r1 > 0 && r2 > 0 { best = max(best, dp[r1 - 1][r2 - 1]) }
                if best == NEG { continue }
                next[r1][r2] = best + grid[r1][c1]
                    + (r1 == r2 ? 0 : grid[r2][c2])  // shared cell once
            }
        }
        dp = next
    }
    return max(0, dp[n - 1][n - 1])
}
```

<p class="dsa-note">Only one layer of history is needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0,1,-1],[1,0,-1],[1,1,1]] · approach 2 (non-empty states (r1, r2) → cherries)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step k</th><th>States</th></tr></thead><tbody><tr><td>0</td><td>(0, 0) → 0</td></tr><tr><td>1</td><td>(0, 0) → 1 · (0, 1) → 2 · (1, 1) → 1</td></tr><tr><td>2</td><td>(1, 1) → 2 · (1, 2) → 3 · (2, 2) → 2</td></tr><tr><td>3</td><td>(2, 2) → 4</td></tr><tr class="hit"><td>4</td><td>(2, 2) → 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo (r1, c1, r2)</td><td>O(n³)</td><td>O(n³)</td><td>From the recursion</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Rolling by step</td><td>O(n³)</td><td>O(n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A <b>round trip</b> or two paths sharing rewards → two walkers in lockstep, state (step, r1, r2).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No path → 0 · walkers on the same cell count it once · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1463 Cherry Pickup II · <a href="/notes/dsa/grid-dp/minimum-path-sum/">#64 Minimum Path Sum</a> · <a href="/notes/dsa/grid-dp/dungeon-game/">#174 Dungeon Game</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>two walkers, r + c = k; best of 4 previous + cherries (once if same cell).</p></div></div>
