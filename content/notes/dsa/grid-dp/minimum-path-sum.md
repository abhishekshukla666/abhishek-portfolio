---
{
 "title": "Minimum Path Sum",
 "lc": 64,
 "difficulty": "Medium",
 "tags": [
  "Grid DP",
  "Minimum cost"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 4,
 "technique": "cost(r, c) = grid[r][c] + min(above, left)",
 "description": "Moving only right or down, find a path from top-left to bottom-right that minimises the sum of the numbers on it (both ends included).",
 "problem": [
  "Moving only right or down, find a path from top-left to bottom-right that minimises the sum of the numbers on it (both ends included).",
  "The cheapest way into a cell comes from the cheaper of its two possible predecessors, plus the cell's own value. The first row and column have only one predecessor each."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 200; 0 ≤ grid[i][j] ≤ 200."
 ],
 "example": "[[1,3,1],[1,5,1],[4,2,1]] → 7\n[[1,2,3],[4,5,6]] → 12",
 "exampleNote": "First: 1 → 3 → 1 → 1 → 1.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Unique Paths II",
  "url": "/notes/dsa/grid-dp/unique-paths-ii/"
 },
 "next": {
  "title": "Triangle",
  "url": "/notes/dsa/grid-dp/triangle/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> f(r, c) = cheapest sum ending at (r, c).</p>

<ol><li>f(0, 0) = grid[0][0].</li><li>min of the existing predecessors + grid[r][c].</li><li>Cache.</li></ol>

```swift
func minPathSum(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var memo: [Int: Int] = [:]
    func f(_ r: Int, _ c: Int) -> Int {
        if r == 0 && c == 0 { return grid[0][0] }
        if let v = memo[r * 200 + c] { return v }
        var best = Int.max
        if r > 0 { best = min(best, f(r - 1, c)) }
        if c > 0 { best = min(best, f(r, c - 1)) }
        memo[r * 200 + c] = best + grid[r][c]
        return best + grid[r][c]
    }
    return f(m - 1, n - 1)
}
```

<p class="dsa-note">Depth up to m + n.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One row" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> dp[c] = cheapest sum into column c of the current row. Start with dp[0] = 0 and the rest +∞ so the first row only flows left to right.</p>

<ol><li>dp[0] += row[0].</li><li>dp[c] = min(dp[c], dp[c − 1]) + row[c].</li><li>Return dp[n − 1].</li></ol>

```swift
func minPathSum(_ grid: [[Int]]) -> Int {
    let n = grid[0].count
    var dp = [Int](repeating: Int.max / 2, count: n)
    dp[0] = 0  // nothing above the first row
    for row in grid {
        dp[0] += row[0]
        for c in 1..<n { dp[c] = min(dp[c], dp[c - 1]) + row[c] }
    }
    return dp[n - 1]
}
```

<p class="dsa-note">Overwriting the grid in place also works if allowed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1,3,1],[1,5,1],[4,2,1]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>Values</th><th>dp after</th></tr></thead><tbody><tr><td>0</td><td>1 3 1</td><td>1 4 5</td></tr><tr><td>1</td><td>1 5 1</td><td>2 7 6</td></tr><tr class="hit"><td>2</td><td>4 2 1</td><td>6 8 7 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(mn)</td><td>O(mn)</td><td>From the recursion</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One row</td><td>O(mn)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Cheapest <b>right/down</b> path → own value + min(above, left).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single row or column → plain sum · zeros · n = 1 (the inner loop is empty).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/unique-paths/">#62 Unique Paths</a> · <a href="/notes/dsa/grid-dp/triangle/">#120 Triangle</a> · <a href="/notes/dsa/grid-dp/dungeon-game/">#174 Dungeon Game</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[c] = min(dp[c], dp[c − 1]) + row[c].</p></div></div>
