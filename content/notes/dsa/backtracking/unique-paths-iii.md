---
{
 "title": "Unique Paths III",
 "lc": 980,
 "difficulty": "Hard",
 "tags": [
  "Backtracking",
  "Grid DFS",
  "Bitmask DP"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Hard backtracking",
 "weight": 18,
 "technique": "Count cells left; finish only at 0",
 "description": "A grid has a start (1), an end (2), empty squares (0) and obstacles (−1). Count the 4-directional walks from start to end that visit every non-obstacle squ",
 "problem": [
  "A grid has a start (1), an end (2), empty squares (0) and obstacles (−1). Count the 4-directional walks from start to end that visit every non-obstacle square exactly once.",
  "Backtracking with a counter of squares still to visit: reaching the end only counts when that counter is 0."
 ],
 "constraints": [
  "1 ≤ m · n ≤ 20."
 ],
 "example": "[[1,0,0,0],\n [0,0,0,0],\n [0,0,2,-1]] → 2\n[[0,1],[2,0]] → 0",
 "exampleNote": "The second grid can't cover all 4 squares and end at 2.",
 "approachCount": 2,
 "best": {
  "time": "O(2^(m·n) · m·n)",
  "space": "O(2^(m·n))"
 },
 "prev": {
  "title": "Remove Invalid Parentheses",
  "url": "/notes/dsa/backtracking/remove-invalid-parentheses/"
 },
 "next": {
  "title": "Special Binary String",
  "url": "/notes/dsa/backtracking/special-binary-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS, mark in place, count what's left" time="O(3^(m·n))" space="O(m·n)" >}}
<p><b>Idea.</b> left = squares (start + empty) not yet visited. Step on a square → left − 1, mark it −1, recurse in 4 directions, restore.</p>

<ol><li>Count empties + start; find start.</li><li>Out of bounds or −1 → 0.</li><li>End → left == 0 ? 1 : 0.</li><li>Mark, sum 4 directions, unmark.</li></ol>

```swift
func uniquePathsIII(_ grid: [[Int]]) -> Int {
    var g = grid
    let m = g.count, n = g[0].count
    var left = 1, sr = 0, sc = 0  // the start square counts
    for r in 0..<m { for c in 0..<n {
        if g[r][c] == 0 { left += 1 }
        else if g[r][c] == 1 { sr = r; sc = c }
    } }
    func dfs(_ r: Int, _ c: Int, _ left: Int) -> Int {
        guard r >= 0, r < m, c >= 0, c < n, g[r][c] >= 0
        else { return 0 }
        if g[r][c] == 2 { return left == 0 ? 1 : 0 }
        g[r][c] = -1  // visited
        let paths = dfs(r + 1, c, left - 1) + dfs(r - 1, c, left - 1)
                  + dfs(r, c + 1, left - 1) + dfs(r, c - 1, left - 1)
        g[r][c] = 0
        return paths
    }
    return dfs(sr, sc, left)
}
```

<p class="dsa-note">Fast in practice because the grid is tiny.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Memoised (cell, visited mask)" time="O(2^(m·n) · m·n)" space="O(2^(m·n))" >}}
<p><b>Idea.</b> the number of ways to finish depends only on where you are and which squares are visited, so memoise on (cell, mask).</p>

<ol><li>target = mask of all non-obstacle squares.</li><li>count(cell, mask): at end → mask == target.</li><li>Sum over unvisited neighbours; memoise.</li></ol>

```swift
func uniquePathsIII(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var target = 0, start = 0, end = 0
    for r in 0..<m { for c in 0..<n {
        let i = r * n + c
        if grid[r][c] != -1 { target |= 1 << i }
        if grid[r][c] == 1 { start = i }
        if grid[r][c] == 2 { end = i }
    } }
    var memo: [Int: Int] = [:]  // key: mask << 5 | cell
    func count(_ cell: Int, _ mask: Int) -> Int {
        if cell == end { return mask == target ? 1 : 0 }
        let key = mask << 5 | cell
        if let v = memo[key] { return v }
        var total = 0
        let r = cell / n, c = cell % n
        for (dr, dc) in [(1, 0), (-1, 0), (0, 1), (0, -1)] {
            let nr = r + dr, nc = c + dc, next = nr * n + nc
            guard nr >= 0, nr < m, nc >= 0, nc < n,
                  grid[nr][nc] != -1, mask & (1 << next) == 0
            else { continue }
            total += count(next, mask | 1 << next)
        }
        memo[key] = total
        return total
    }
    return count(start, 1 << start)
}
```

<p class="dsa-note">Bounded by 2²⁰ · 20 states; the plain DFS is usually faster here.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[[1, 0], [0, 2]]</code> · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Path</th><th>left</th><th>Result</th></tr></thead><tbody><tr><td>start (0,0)</td><td>3</td><td></td></tr><tr><td>→ (0,1) → (1,1)</td><td>end with left 1</td><td>0 (skipped (1,0))</td></tr><tr><td>→ (0,1) → … (1,0)?</td><td>not adjacent from (1,1) side</td><td></td></tr><tr class="hit"><td>Every route misses a square</td><td></td><td>→ 0 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS + counter</td><td>O(3^(mn))</td><td>O(mn)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Mask memo</td><td>O(2^(mn) · mn)</td><td>O(2^(mn))</td><td>Bounded worst case</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count paths that <b>cover every cell exactly once</b> → backtracking with a remaining counter (or mask DP).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Start next to end · obstacles cutting the grid · 1 × n line.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/word-search/">#79 Word Search</a> · <a href="/notes/dsa/grid-dp/unique-paths/">#62 Unique Paths</a> · <a href="/notes/dsa/advanced-dp/shortest-path-visiting-all-nodes/">#847 Shortest Path Visiting All Nodes</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>left = empties + start; dfs marks −1, passes left − 1; at end count iff left == 0.</p></div></div>
