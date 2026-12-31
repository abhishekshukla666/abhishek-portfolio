---
{
 "title": "Path With Maximum Minimum Value",
 "lc": 1102,
 "difficulty": "Medium",
 "tags": [
  "Maximin path",
  "Max-heap",
  "Union-find",
  "Premium"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 22,
 "technique": "Always extend through the largest available cell",
 "description": "A path's score is the smallest value on it. Return the maximum score of any path from the top-left to the bottom-right moving in four directions.",
 "problem": [
  "A path's score is the smallest value on it. Return the maximum score of any path from the top-left to the bottom-right moving in four directions.",
  "The mirror image of Path With Minimum Effort: maximise the minimum. Grow the reached region by always taking the largest cell on its border (max-heap); the smallest value taken by the time the corner is reached is the answer. Or switch cells on from largest to smallest until the corners connect."
 ],
 "constraints": [
  "1 ≤ rows, cols ≤ 100; 0 ≤ values ≤ 10⁹.",
  "LeetCode Premium problem."
 ],
 "example": "[[5, 4, 5],\n [1, 2, 6],\n [7, 4, 6]] → 4",
 "exampleNote": "5 → 4 → 5 → 6 → 6 has minimum 4.",
 "approachCount": 2,
 "best": {
  "time": "O(mn log mn)",
  "space": "O(mn)"
 },
 "prev": {
  "title": "Path With Minimum Effort",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/path-with-minimum-effort/"
 },
 "next": {
  "title": "The Maze II",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/the-maze-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Max-heap (Dijkstra with min)" time="O(mn log mn)" space="O(mn)" >}}
<p><b>Idea.</b> the heap holds border cells with the best score of a path reaching them: min(score so far, cell). Pop the highest each time; each cell is final when first popped, so marking on push is enough.</p>

<ol><li>Push (grid[0][0], 0, 0); mark seen.</li><li>Pop the max; corner → return its score.</li><li>Push unseen neighbours with min(score, value).</li></ol>

```swift
func maximumMinimumPath(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var seen = [[Bool]](repeating: [Bool](repeating: false, count: n),
                        count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 > $1.0 }  // (score, r, c)
    h.push((grid[0][0], 0, 0)); seen[0][0] = true
    while let t = h.pop() {
        let (s, r, c) = t
        if r == m - 1 && c == n - 1 { return s }
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, !seen[nr][nc] {
                seen[nr][nc] = true
                h.push((min(s, grid[nr][nc]), nr, nc))
            }
        }
    }
    return -1
}
```

<p class="dsa-note">Scores only go down along a path, which is why the greedy order works.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Union-find, cells from largest to smallest" time="O(mn log mn)" space="O(mn)" >}}
<p><b>Idea.</b> turn cells on in decreasing value, uniting each with lit neighbours. The value being turned on when the two corners first join is the best possible minimum.</p>

<ol><li>Sort cells by value descending.</li><li>Light a cell; union with lit neighbours.</li><li>Both corners lit and joined → its value.</li></ol>

```swift
func maximumMinimumPath(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    let cells = (0..<m * n).sorted { grid[$0 / n][$0 % n] > grid[$1 / n][$1 % n] }
    var dsu = DSU(m * n), lit = [Bool](repeating: false, count: m * n)
    for i in cells {
        lit[i] = true
        let r = i / n, c = i % n
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, lit[nr * n + nc] {
                dsu.union(i, nr * n + nc)
            }
        }
        if lit[0] && lit[m * n - 1] && dsu.find(0) == dsu.find(m * n - 1) {
            return grid[r][c]
        }
    }
    return -1
}
```

<p class="dsa-note">The same idea as Swim in Rising Water, run in reverse.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (score, cell)</th><th>Pushed</th></tr></thead><tbody><tr><td>(5, (0,0))</td><td>(4, (0,1)), (1, (1,0))</td></tr><tr><td>(4, (0,1))</td><td>(4, (0,2)), (2, (1,1))</td></tr><tr><td>(4, (0,2))</td><td>(4, (1,2))</td></tr><tr><td>(4, (1,2))</td><td>(4, (2,2))</td></tr><tr class="hit"><td>(4, (2,2))</td><td>corner → 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Max-heap</td><td>O(mn log mn)</td><td>O(mn)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>DSU, high to low</td><td>O(mn log mn)</td><td>O(mn)</td><td>Offline variant</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Maximise the <b>smallest</b> value on a path (maximin) → max-heap expansion, or union-find from the top down.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × 1 grid → that value · start or end is the smallest cell · all equal.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-minimum-effort/">#1631 Path With Minimum Effort</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/swim-in-rising-water/">#778 Swim in Rising Water</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-probability/">#1514 Path with Maximum Probability</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>max-heap of (min so far, cell); first pop of the corner.</p></div></div>
