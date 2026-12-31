---
{
 "title": "Maximal Square",
 "lc": 221,
 "difficulty": "Medium",
 "tags": [
  "Grid DP",
  "Squares"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 7,
 "technique": "side(r, c) = 1 + min(up, left, up-left)",
 "description": "Given a binary matrix of \"0\"s and \"1\"s, return the area of the largest square containing only 1s.",
 "problem": [
  "Given a binary matrix of \"0\"s and \"1\"s, return the area of the largest square containing only 1s.",
  "Let dp[r][c] be the side of the largest all-1 square whose bottom-right corner is (r, c). It can only be as big as the smallest of the squares ending above, to the left and diagonally, plus one. Any 0 in those three would cut it."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 300; entries are \"0\" or \"1\"."
 ],
 "example": "[[1,0,1,0,0],[1,0,1,1,1],\n [1,1,1,1,1],[1,0,0,1,0]] → 4\n[[0,1],[1,0]] → 1",
 "exampleNote": "First: a 2 × 2 block in rows 1–2, columns 3–4.",
 "approachCount": 3,
 "best": {
  "time": "O(m · n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Minimum Falling Path Sum",
  "url": "/notes/dsa/grid-dp/minimum-falling-path-sum/"
 },
 "next": {
  "title": "Count Square Submatrices with All Ones",
  "url": "/notes/dsa/grid-dp/count-square-submatrices-with-all-ones/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow a square from each corner" time="O(m · n · k²)" space="O(1)" >}}
<p><b>Idea.</b> from each top-left 1, try sides 1, 2, … while the new bottom row and right column are all 1s.</p>

<ol><li>For each cell with a 1.</li><li>Grow k while the next row/column stays inside and all 1.</li><li>Track the largest k.</li></ol>

```swift
func maximalSquare(_ matrix: [[Character]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    var best = 0
    for r in 0..<m {
        for c in 0..<n where matrix[r][c] == "1" {
            var k = 1
            while r + k < m && c + k < n,
                  (0...k).allSatisfy({ matrix[r + k][c + $0] == "1"
                                    && matrix[r + $0][c + k] == "1" }) {
                k += 1  // new border is all 1s
            }
            best = max(best, k)
        }
    }
    return best * best
}
```

<p class="dsa-note">Checking only the new border keeps each step O(k).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="2-D table of sides" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> dp has an extra zero row and column so the three neighbours always exist.</p>

<ol><li>matrix[r − 1][c − 1] == 1 → dp[r][c] = 1 + min(three).</li><li>Track the largest side.</li><li>Return side².</li></ol>

```swift
func maximalSquare(_ matrix: [[Character]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    let row = [Int](repeating: 0, count: n + 1)
    var dp = [[Int]](repeating: row, count: m + 1), best = 0
    for r in 1...m {
        for c in 1...n where matrix[r - 1][c - 1] == "1" {
            dp[r][c] = 1 + min(dp[r - 1][c], dp[r][c - 1],
                               dp[r - 1][c - 1])
            best = max(best, dp[r][c])
        }
    }
    return best * best
}
```

<p class="dsa-note">The same table counts squares in #1277.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One row + diagonal" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> the same three neighbours: up = old dp[c], left = new dp[c − 1], diagonal saved before overwriting.</p>

<ol><li>diag = 0 at each row start.</li><li>dp[c] = 1 + min(up, left, diag) on a 1, else 0.</li><li>diag = up.</li></ol>

```swift
func maximalSquare(_ matrix: [[Character]]) -> Int {
    let n = matrix[0].count
    var dp = [Int](repeating: 0, count: n + 1), best = 0
    for line in matrix {
        var diag = 0
        for c in 1...n {
            let up = dp[c]
            dp[c] = line[c - 1] == "1" ? 1 + min(up, dp[c - 1], diag) : 0
            best = max(best, dp[c])
            diag = up
        }
    }
    return best * best
}
```

<p class="dsa-note">Zeros must be written explicitly here (the row is reused).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the 4 × 5 example · approach 2 (dp sides)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>c0</th><th>c1</th><th>c2</th><th>c3</th><th>c4</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>0</td><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>0</td><td>1</td><td>1</td><td>1</td></tr><tr class="hit"><td>2</td><td>1</td><td>1</td><td>1</td><td>2</td><td>2</td></tr><tr><td>3</td><td>1</td><td>0</td><td>0</td><td>1</td><td>0</td></tr></tbody></table></div>

<p class="dsa-note">Largest side 2 → area 4 ✓.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Grow squares</td><td>O(mn·k²)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>2-D table</td><td>O(mn)</td><td>O(mn)</td><td>Easy to trace</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One row</td><td>O(mn)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Largest <b>all-1 square</b> → side at bottom-right = 1 + min(up, left, diagonal).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No 1s → 0 · single cell · a full grid.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/count-square-submatrices-with-all-ones/">#1277 Count Square Submatrices with All Ones</a> · <a href="/notes/dsa/stacks/maximal-rectangle/">#85 Maximal Rectangle</a> · <a href="/notes/dsa/grid-dp/minimum-path-sum/">#64 Minimum Path Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp = 1 + min(up, left, diag) on a 1; area = best².</p></div></div>
