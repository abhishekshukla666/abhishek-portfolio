---
{
 "title": "Minimum Falling Path Sum",
 "lc": 931,
 "difficulty": "Medium",
 "tags": [
  "Grid DP",
  "Rolling rows"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 6,
 "technique": "dp[c] = a[r][c] + min of three cells above",
 "description": "In an n × n matrix, a falling path starts in any cell of the first row and moves to the row below, at the same column or one column left or right. Return t",
 "problem": [
  "In an n × n matrix, a falling path starts in any cell of the first row and moves to the row below, at the same column or one column left or right. Return the minimum sum of a falling path.",
  "Each cell is reached from up to three cells in the row above. Keep the best sums for the previous row and build the next one; the answer is the minimum of the last row."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; −100 ≤ values ≤ 100."
 ],
 "example": "[[2,1,3],[6,5,4],[7,8,9]] → 13\n[[-19,57],[-40,-5]] → -59",
 "exampleNote": "First: 1 → 5 → 7 or 1 → 4 → 8.",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Triangle",
  "url": "/notes/dsa/grid-dp/triangle/"
 },
 "next": {
  "title": "Maximal Square",
  "url": "/notes/dsa/grid-dp/maximal-square/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion downward" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> f(r, c) = cheapest fall starting at (r, c) = a[r][c] + min of the three cells below.</p>

<ol><li>Off the grid → +∞.</li><li>Last row → its value.</li><li>Answer = min over starting columns.</li></ol>

```swift
func minFallingPathSum(_ matrix: [[Int]]) -> Int {
    let n = matrix.count
    var memo: [Int: Int] = [:]
    func f(_ r: Int, _ c: Int) -> Int {
        if c < 0 || c >= n { return Int.max / 2 }
        if r == n - 1 { return matrix[r][c] }
        if let v = memo[r * n + c] { return v }
        let v = matrix[r][c]
            + min(f(r + 1, c - 1), f(r + 1, c), f(r + 1, c + 1))
        memo[r * n + c] = v
        return v
    }
    return (0..<n).map { f(0, $0) }.min()!
}
```

<p class="dsa-note">Each state is computed once.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Roll the previous row" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> dp = first row. Each new row: value + min of the clamped window dp[c − 1 … c + 1].</p>

<ol><li>Window = max(0, c − 1) … min(n − 1, c + 1).</li><li>Build the new row from the old.</li><li>Return min(dp).</li></ol>

```swift
func minFallingPathSum(_ matrix: [[Int]]) -> Int {
    let n = matrix.count
    var dp = matrix[0]
    for r in 1..<n {
        dp = (0..<n).map { c in
            matrix[r][c] + dp[max(0, c - 1)...min(n - 1, c + 1)].min()!
        }
    }
    return dp.min()!
}
```

<p class="dsa-note">A new array per row avoids reading updated values.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[2,1,3],[6,5,4],[7,8,9]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>Values</th><th>dp after</th></tr></thead><tbody><tr><td>0</td><td>2 1 3</td><td>2 1 3</td></tr><tr><td>1</td><td>6 5 4</td><td>7 6 5</td></tr><tr class="hit"><td>2</td><td>7 8 9</td><td>13 13 14 → 13 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(n²)</td><td>O(n²)</td><td>From the recursion</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Rolling row</td><td>O(n²)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Move down choosing among <b>nearby columns</b> → row-to-row DP over a small window.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · negative values · edge columns have two parents.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/triangle/">#120 Triangle</a> · #1289 Minimum Falling Path Sum II · <a href="/notes/dsa/grid-dp/maximum-number-of-points-with-cost/">#1937 Maximum Number of Points with Cost</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[c] = a[r][c] + min(dp[c − 1 … c + 1]); answer min(dp).</p></div></div>
