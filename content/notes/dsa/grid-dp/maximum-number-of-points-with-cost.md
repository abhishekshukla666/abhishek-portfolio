---
{
 "title": "Maximum Number of Points with Cost",
 "lc": 1937,
 "difficulty": "Medium",
 "tags": [
  "Grid DP",
  "Prefix max sweeps"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 10,
 "technique": "max over k of dp[k] − |k − c| via left and right sweeps",
 "description": "Pick one cell per row of an m × n points matrix. You gain the cell values, but lose |c₁ − c₂| for the columns picked in each pair of adjacent rows. Return ",
 "problem": [
  "Pick one cell per row of an m × n points matrix. You gain the cell values, but lose |c₁ − c₂| for the columns picked in each pair of adjacent rows. Return the maximum score.",
  "dp[c] = best score with the current row's pick at column c = points[r][c] + max over k of (prev[k] − |k − c|). Done naively that's O(n²) per row. Split the max by side: from the left it's max(prev[k] + k) − c, from the right max(prev[k] − k) + c, both running maxima, so two sweeps give O(n) per row."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 10⁵; m · n ≤ 10⁵; 0 ≤ points ≤ 10⁵."
 ],
 "example": "[[1,2,3],[1,5,1],[3,1,1]] → 9\n[[1,5],[2,3],[4,2]] → 11",
 "exampleNote": "First: 3 + 5 + 3 − 1 − 1.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Paint House",
  "url": "/notes/dsa/grid-dp/paint-house/"
 },
 "next": {
  "title": "Dungeon Game",
  "url": "/notes/dsa/grid-dp/dungeon-game/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every previous column" time="O(m · n²)" space="O(n)" >}}
<p><b>Idea.</b> straight from the definition: for each column, scan the whole previous row.</p>

<ol><li>dp = first row.</li><li>next[c] = row[c] + max over k (dp[k] − |k − c|).</li><li>Return max(dp).</li></ol>

```swift
func maxPoints(_ points: [[Int]]) -> Int {
    let n = points[0].count
    var dp = points[0]
    for row in points.dropFirst() {
        dp = (0..<n).map { c in
            row[c] + (0..<n).map { dp[$0] - abs($0 - c) }.max()!
        }
    }
    return dp.max()!
}
```

<p class="dsa-note">Too slow when n is large.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Left and right running maxima" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> left[c] = best of prev[k] − (c − k) for k ≤ c: each step right costs 1, so left[c] = max(left[c − 1] − 1, prev[c]). right[] is the mirror. Then dp[c] = row[c] + max(left[c], right[c]).</p>

<ol><li>Sweep left to right for left[].</li><li>Sweep right to left for right[].</li><li>Combine with the row's points.</li></ol>

```swift
func maxPoints(_ points: [[Int]]) -> Int {
    let n = points[0].count
    var dp = points[0]
    for row in points.dropFirst() {
        var left = dp, right = dp
        for c in stride(from: 1, to: n, by: 1) {
            left[c] = max(left[c - 1] - 1, dp[c])  // from the left
        }
        for c in stride(from: n - 2, through: 0, by: -1) {
            right[c] = max(right[c + 1] - 1, dp[c])  // from the right
        }
        dp = (0..<n).map { row[$0] + max(left[$0], right[$0]) }
    }
    return dp.max()!
}
```

<p class="dsa-note">The "−1 per step" trick removes the absolute value.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1,2,3],[1,5,1],[3,1,1]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>left</th><th>right</th><th>dp after</th></tr></thead><tbody><tr><td>0</td><td></td><td></td><td>1 2 3</td></tr><tr><td>1</td><td>1 2 3</td><td>1 2 3</td><td>2 7 4</td></tr><tr class="hit"><td>2</td><td>2 7 6</td><td>6 7 4</td><td>9 8 7 → 9 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(mn²)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two sweeps</td><td>O(mn)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Row-to-row DP with a <b>distance penalty</b> |k − c| → split into left and right running maxima.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One row → its max · one column → column sum · large n with small m.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/minimum-falling-path-sum/">#931 Minimum Falling Path Sum</a> · <a href="/notes/dsa/kadanes-algorithm/best-sightseeing-pair/">#1014 Best Sightseeing Pair</a> · #2304 Minimum Path Cost in a Grid</p></div><div class="tk hue-green"><span class="num">In one line</span><p>left[c] = max(left[c − 1] − 1, prev[c]); right mirrored; dp = row + max.</p></div></div>
