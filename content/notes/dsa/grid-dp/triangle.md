---
{
 "title": "Triangle",
 "lc": 120,
 "difficulty": "Medium",
 "tags": [
  "Grid DP",
  "Bottom-up"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 5,
 "technique": "From the bottom: dp[j] = t[i][j] + min(dp[j], dp[j + 1])",
 "description": "Return the minimum path sum from the top of a triangle to the bottom, where from index j you move to index j or j + 1 on the next row.",
 "problem": [
  "Return the minimum path sum from the top of a triangle to the bottom, where from index j you move to index j or j + 1 on the next row.",
  "Top-down, the edges of each row have only one parent and need special cases. Bottom-up is cleaner: start with the last row and fold each row into the one above, each entry taking the cheaper of its two children. The top cell is the answer."
 ],
 "constraints": [
  "1 ≤ rows ≤ 200; −10⁴ ≤ values ≤ 10⁴. Follow-up: O(n) extra space."
 ],
 "example": "[[2],[3,4],[6,5,7],[4,1,8,3]] → 11\n[[-10]] → -10",
 "exampleNote": "2 → 3 → 5 → 1.",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Minimum Path Sum",
  "url": "/notes/dsa/grid-dp/minimum-path-sum/"
 },
 "next": {
  "title": "Minimum Falling Path Sum",
  "url": "/notes/dsa/grid-dp/minimum-falling-path-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Top-down rows" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> dp[j] for row i = t[i][j] + min of the parents j − 1 and j that exist. The answer is the minimum of the last row.</p>

<ol><li>dp = [t[0][0]].</li><li>New row: edges use their single parent.</li><li>Return min(dp).</li></ol>

```swift
func minimumTotal(_ triangle: [[Int]]) -> Int {
    var dp = [triangle[0][0]]
    for i in stride(from: 1, to: triangle.count, by: 1) {
        var next = [Int](repeating: 0, count: i + 1)
        for j in 0...i {
            let left = j > 0 ? dp[j - 1] : Int.max  // parents
            let right = j < i ? dp[j] : Int.max
            next[j] = triangle[i][j] + min(left, right)
        }
        dp = next
    }
    return dp.min()!
}
```

<p class="dsa-note">Works, but needs edge handling and a final min.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bottom-up in one array" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> dp starts as the last row. For each row above, dp[j] = t[i][j] + min(dp[j], dp[j + 1]); dp[j + 1] isn't overwritten yet when it's read.</p>

<ol><li>dp = last row.</li><li>Rows from second-to-last up to 0.</li><li>Return dp[0].</li></ol>

```swift
func minimumTotal(_ triangle: [[Int]]) -> Int {
    var dp = triangle.last!
    for i in stride(from: triangle.count - 2, through: 0, by: -1) {
        for j in 0...i {
            dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])  // children
        }
    }
    return dp[0]
}
```

<p class="dsa-note">No edge cases and no final min.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[2],[3,4],[6,5,7],[4,1,8,3]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row i</th><th>Values</th><th>dp after</th></tr></thead><tbody><tr><td>start</td><td>4 1 8 3</td><td>4 1 8 3</td></tr><tr><td>2</td><td>6 5 7</td><td>7 6 10</td></tr><tr><td>1</td><td>3 4</td><td>9 10</td></tr><tr class="hit"><td>0</td><td>2</td><td>11 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Top-down</td><td>O(n²)</td><td>O(n)</td><td>Natural direction</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bottom-up</td><td>O(n²)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Paths in a <b>triangle</b> (or any shape that narrows) → go bottom-up so every cell has two children.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One row · negative values · wide last row.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/minimum-path-sum/">#64 Minimum Path Sum</a> · <a href="/notes/dsa/grid-dp/minimum-falling-path-sum/">#931 Minimum Falling Path Sum</a> · <a href="/notes/dsa/grid-dp/pascals-triangle/">#118 Pascal's Triangle</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp = last row; dp[j] = t[i][j] + min(dp[j], dp[j + 1]) upward.</p></div></div>
