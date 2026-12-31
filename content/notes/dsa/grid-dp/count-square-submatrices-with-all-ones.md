---
{
 "title": "Count Square Submatrices with All Ones",
 "lc": 1277,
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
 "weight": 8,
 "technique": "A side-k corner contributes k squares",
 "description": "Return how many square submatrices of a 0/1 matrix contain only 1s.",
 "problem": [
  "Return how many square submatrices of a 0/1 matrix contain only 1s.",
  "If the largest all-1 square with bottom-right corner (r, c) has side k, then the squares of sides 1 … k ending there are all valid: exactly k of them. So the answer is the sum of the Maximal Square table."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 300; entries 0 or 1."
 ],
 "example": "[[0,1,1,1],[1,1,1,1],[0,1,1,1]] → 15\n[[1,0,1],[1,1,0],[1,1,0]] → 7",
 "exampleNote": "First: 10 of side 1, 4 of side 2, 1 of side 3.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Maximal Square",
  "url": "/notes/dsa/grid-dp/maximal-square/"
 },
 "next": {
  "title": "Paint House",
  "url": "/notes/dsa/grid-dp/paint-house/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count from every top-left corner" time="O(m · n · k²)" space="O(1)" >}}
<p><b>Idea.</b> for each 1, grow the square while the new border stays all 1s, counting each size.</p>

<ol><li>count += 1 for the 1 × 1 square.</li><li>Each successful growth adds one more.</li><li>Sum over all corners.</li></ol>

```swift
func countSquares(_ matrix: [[Int]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    var count = 0
    for r in 0..<m {
        for c in 0..<n where matrix[r][c] == 1 {
            var k = 1
            count += 1
            while r + k < m && c + k < n,
                  (0...k).allSatisfy({ matrix[r + k][c + $0] == 1
                                    && matrix[r + $0][c + k] == 1 }) {
                k += 1
                count += 1  // one more size from this corner
            }
        }
    }
    return count
}
```

<p class="dsa-note">Same growth loop as Maximal Square.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Side table, summed" time="O(m · n)" space="O(1) extra" >}}
<p><b>Idea.</b> reuse the matrix as the table: a 1 that isn't on the first row or column becomes 1 + min(up, left, diag). Add every value.</p>

<ol><li>Skip zeros and border cells (they stay 0/1).</li><li>Update in place.</li><li>Sum all cells.</li></ol>

```swift
func countSquares(_ matrix: [[Int]]) -> Int {
    var a = matrix, total = 0
    for r in a.indices {
        for c in a[r].indices {
            if a[r][c] == 1 && r > 0 && c > 0 {
                a[r][c] = 1 + min(a[r - 1][c], a[r][c - 1],
                                  a[r - 1][c - 1])
            }
            total += a[r][c]  // squares ending here
        }
    }
    return total
}
```

<p class="dsa-note">In-place works because each cell reads only already-final neighbours.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0,1,1,1],[1,1,1,1],[0,1,1,1]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>Sides after</th><th>Row sum</th></tr></thead><tbody><tr><td>0</td><td>0 1 1 1</td><td>3</td></tr><tr><td>1</td><td>1 1 2 2</td><td>6</td></tr><tr><td>2</td><td>0 1 2 3</td><td>6</td></tr><tr class="hit"><td></td><td></td><td>15 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Grow and count</td><td>O(mn·k²)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Side table sum</td><td>O(mn)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Count</b> all-1 squares → the Maximal Square table; each value k adds k squares.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All zeros → 0 · single row → number of 1s · full matrix.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/maximal-square/">#221 Maximal Square</a> · #1504 Count Submatrices With All Ones · #1139 Largest 1-Bordered Square</p></div><div class="tk hue-green"><span class="num">In one line</span><p>a = 1 + min(up, left, diag) on 1s; sum all a.</p></div></div>
