---
{
 "title": "Dungeon Game",
 "lc": 174,
 "difficulty": "Hard",
 "tags": [
  "Grid DP",
  "Backwards DP",
  "Binary search"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 11,
 "technique": "need(r, c) = max(1, min(need below, need right) − cell)",
 "description": "A knight starts top-left and moves only right or down to the princess at bottom-right. Cells add or remove health; health must stay ≥ 1 at all times. Retur",
 "problem": [
  "A knight starts top-left and moves only right or down to the princess at bottom-right. Cells add or remove health; health must stay ≥ 1 at all times. Return the minimum starting health.",
  "Going forward fails: the best path so far depends on both current health and the lowest point reached. Going backward works: need(r, c) is the health required on entering (r, c). It's the smaller requirement of the two next cells, minus this cell's effect, but never below 1."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 200; −1000 ≤ dungeon[i][j] ≤ 1000."
 ],
 "example": "[[-2,-3,3],[-5,-10,1],[10,30,-5]] → 7\n[[0]] → 1",
 "exampleNote": "First: right, right, down, down: 7 → 5 → 2 → 5 → 6 → 1.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Maximum Number of Points with Cost",
  "url": "/notes/dsa/grid-dp/maximum-number-of-points-with-cost/"
 },
 "next": {
  "title": "Longest Increasing Path in a Matrix",
  "url": "/notes/dsa/grid-dp/longest-increasing-path-in-a-matrix/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Binary search + forward check" time="O(m · n · log S)" space="O(m · n)" >}}
<p><b>Idea.</b> for a fixed starting health h, forward DP of the best health on arrival, dropping any cell where health falls to 0, says whether h works. Feasibility is monotone in h, so binary search it.</p>

<ol><li>ok(h): best[r][c] = max(from above, from left) + cell, if &gt; 0.</li><li>Search h in 1 … 1 + total damage.</li><li>Smallest feasible h.</li></ol>

```swift
func calculateMinimumHP(_ dungeon: [[Int]]) -> Int {
    let m = dungeon.count, n = dungeon[0].count
    func ok(_ h: Int) -> Bool {  // can start health h survive?
        let row = [Int](repeating: 0, count: n)
        var best = [[Int]](repeating: row, count: m)  // 0 = dead
        for r in 0..<m {
            for c in 0..<n {
                let prev = r == 0 && c == 0 ? h
                    : max(r > 0 ? best[r - 1][c] : 0,
                          c > 0 ? best[r][c - 1] : 0)
                if prev > 0 { best[r][c] = max(0, prev + dungeon[r][c]) }
            }
        }
        return best[m - 1][n - 1] > 0
    }
    var lo = 1
    var hi = 1 + dungeon.joined().reduce(0) { $0 + max(0, -$1) }
    while lo < hi {
        let mid = (lo + hi) / 2
        if ok(mid) { hi = mid } else { lo = mid + 1 }
    }
    return lo
}
```

<p class="dsa-note">Shows why a single forward pass isn't enough without fixing h.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Backwards from the princess" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> need has a padding row and column of +∞, except the two cells next to the princess set to 1 so the formula works at the corner.</p>

<ol><li>need[m][n − 1] = need[m − 1][n] = 1.</li><li>need[r][c] = max(1, min(down, right) − dungeon[r][c]).</li><li>Return need[0][0].</li></ol>

```swift
func calculateMinimumHP(_ dungeon: [[Int]]) -> Int {
    let m = dungeon.count, n = dungeon[0].count
    let row = [Int](repeating: Int.max, count: n + 1)
    var need = [[Int]](repeating: row, count: m + 1)
    need[m][n - 1] = 1  // just after the princess
    need[m - 1][n] = 1
    for r in stride(from: m - 1, through: 0, by: -1) {
        for c in stride(from: n - 1, through: 0, by: -1) {
            let next = min(need[r + 1][c], need[r][c + 1])
            need[r][c] = max(1, next - dungeon[r][c])
        }
    }
    return need[0][0]
}
```

<p class="dsa-note">Rolls to one row from the right as well.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[-2,-3,3],[-5,-10,1],[10,30,-5]] · approach 2 (need table)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>c0</th><th>c1</th><th>c2</th></tr></thead><tbody><tr><td>2</td><td>max(1, 6 − 10) = 1</td><td>max(1, 6 − 30) = 1</td><td>max(1, 1 + 5) = 6</td></tr><tr><td>1</td><td>6</td><td>11</td><td>5</td></tr><tr class="hit"><td>0</td><td>7 ✓</td><td>5</td><td>2</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Binary search</td><td>O(mn log S)</td><td>O(mn)</td><td>Forward thinking</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Backwards DP</td><td>O(mn)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Need a <b>minimum starting resource</b> that must stay positive → DP backwards from the goal.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All positive → 1 · single cell negative → 1 − value · princess cell negative.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/minimum-path-sum/">#64 Minimum Path Sum</a> · <a href="/notes/dsa/grid-dp/cherry-pickup/">#741 Cherry Pickup</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-probability/">#1514 Path with Maximum Probability</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>need = max(1, min(down, right) − cell), from bottom-right.</p></div></div>
