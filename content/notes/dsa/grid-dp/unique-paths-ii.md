---
{
 "title": "Unique Paths II",
 "lc": 63,
 "difficulty": "Medium",
 "tags": [
  "Grid DP",
  "Obstacles"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 3,
 "technique": "An obstacle cell has 0 paths",
 "description": "Same as Unique Paths, but some cells (value 1) are obstacles that can't be entered. Return the number of right/down paths from top-left to bottom-right.",
 "problem": [
  "Same as Unique Paths, but some cells (value 1) are obstacles that can't be entered. Return the number of right/down paths from top-left to bottom-right.",
  "The recurrence is unchanged except that any obstacle cell gets 0 paths. That also handles the first row and column: once an obstacle appears, everything after it in that row or column is unreachable."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 100; the answer ≤ 2 · 10⁹."
 ],
 "example": "[[0,0,0],[0,1,0],[0,0,0]] → 2\n[[0,1],[0,0]] → 1",
 "exampleNote": "First: around the centre obstacle, over or under.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Unique Paths",
  "url": "/notes/dsa/grid-dp/unique-paths/"
 },
 "next": {
  "title": "Minimum Path Sum",
  "url": "/notes/dsa/grid-dp/minimum-path-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> f(r, c) = 0 off the grid or on an obstacle, 1 at the start, otherwise up + left.</p>

<ol><li>Out of range or obstacle → 0.</li><li>(0, 0) → 1.</li><li>f(r − 1, c) + f(r, c − 1), cached.</li></ol>

```swift
func uniquePathsWithObstacles(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var memo: [Int: Int] = [:]
    func f(_ r: Int, _ c: Int) -> Int {
        if r < 0 || c < 0 || grid[r][c] == 1 { return 0 }
        if r == 0 && c == 0 { return 1 }
        if let v = memo[r * 100 + c] { return v }
        let v = f(r - 1, c) + f(r, c - 1)
        memo[r * 100 + c] = v
        return v
    }
    return f(m - 1, n - 1)
}
```

<p class="dsa-note">An obstacle at the start gives 0 automatically.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One row with resets" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> dp[c] holds paths into column c of the current row; an obstacle zeroes it.</p>

<ol><li>dp[0] = 1 before the first row.</li><li>Obstacle → dp[c] = 0; else dp[c] += dp[c − 1] (c &gt; 0).</li><li>Return dp[n − 1].</li></ol>

```swift
func uniquePathsWithObstacles(_ grid: [[Int]]) -> Int {
    let n = grid[0].count
    var dp = [Int](repeating: 0, count: n)
    dp[0] = 1
    for row in grid {
        for c in 0..<n {
            if row[c] == 1 { dp[c] = 0 }  // blocked
            else if c > 0 { dp[c] += dp[c - 1] }
        }
    }
    return dp[n - 1]
}
```

<p class="dsa-note">dp[0] stays 1 until an obstacle hits column 0.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0,0,0],[0,1,0],[0,0,0]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>Cells</th><th>dp after</th></tr></thead><tbody><tr><td>0</td><td>0 0 0</td><td>1 1 1</td></tr><tr><td>1</td><td>0 1 0</td><td>1 0 1</td></tr><tr class="hit"><td>2</td><td>0 0 0</td><td>1 1 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(mn)</td><td>O(mn)</td><td>From the recursion</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One row</td><td>O(mn)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Path counting with <b>blocked cells</b> → same table, blocked cells forced to 0.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Obstacle at start or end → 0 · single cell · a full blocking row.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/unique-paths/">#62 Unique Paths</a> · <a href="/notes/dsa/backtracking/unique-paths-iii/">#980 Unique Paths III</a> · <a href="/notes/dsa/grid-dp/minimum-path-sum/">#64 Minimum Path Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>obstacle → 0; else dp[c] += dp[c − 1].</p></div></div>
