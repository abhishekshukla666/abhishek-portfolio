---
{
 "title": "Path With Minimum Effort",
 "lc": 1631,
 "difficulty": "Medium",
 "tags": [
  "Minimax path",
  "Dijkstra",
  "Binary search",
  "Union-find"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 21,
 "technique": "Path cost = the largest single step",
 "description": "heights is a grid. A path's effort is the largest absolute height difference between consecutive cells. Return the minimum effort from the top-left to the ",
 "problem": [
  "heights is a grid. A path's effort is the largest absolute height difference between consecutive cells. Return the minimum effort from the top-left to the bottom-right.",
  "The cost of a path is its worst step, not a sum. Three views: binary-search a limit and check reachability; Dijkstra where a path's value is the max so far; or add edges from smallest to largest until the corners connect."
 ],
 "constraints": [
  "1 ≤ rows, cols ≤ 100; 1 ≤ heights ≤ 10⁶."
 ],
 "example": "[[1, 2, 2],\n [3, 8, 2],\n [5, 3, 5]] → 2",
 "exampleNote": "1 → 3 → 5 → 3 → 5 never steps more than 2.",
 "approachCount": 3,
 "best": {
  "time": "O(mn log mn)",
  "space": "O(mn)"
 },
 "prev": {
  "title": "Path with Maximum Probability",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-probability/"
 },
 "next": {
  "title": "Path With Maximum Minimum Value",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-minimum-value/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Binary search on the effort + BFS" time="O(mn log H)" space="O(mn)" >}}
<p><b>Idea.</b> if effort L works, any larger L works. Check a limit by searching using only steps ≤ L; binary-search the smallest L that reaches the corner.</p>

<ol><li>lo = 0, hi = 10⁶.</li><li>ok(L): DFS through steps ≤ L.</li><li>ok → hi = mid; else lo = mid + 1.</li></ol>

```swift
func minimumEffortPath(_ heights: [[Int]]) -> Int {
    let m = heights.count, n = heights[0].count
    func ok(_ limit: Int) -> Bool {
        var seen: Set = [0], stack = [(0, 0)]
        while let p = stack.popLast() {
            if p == (m - 1, n - 1) { return true }
            for (dr, dc) in dirs {
                let r = p.0 + dr, c = p.1 + dc
                if r >= 0, r < m, c >= 0, c < n,
                   abs(heights[r][c] - heights[p.0][p.1]) <= limit,
                   seen.insert(r * n + c).inserted {
                    stack.append((r, c))
                }
            }
        }
        return false
    }
    var lo = 0, hi = 1_000_000
    while lo < hi {
        let mid = (lo + hi) / 2
        if ok(mid) { hi = mid } else { lo = mid + 1 }
    }
    return lo
}
```

<p class="dsa-note">H = range of heights.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Dijkstra on the max step" time="O(mn log mn)" space="O(mn)" >}}
<p><b>Idea.</b> effort to a neighbour = max(effort here, this step). Pop the smallest effort first; the corner's first pop is optimal.</p>

<ol><li>effort[0][0] = 0; heap (0, 0, 0).</li><li>Pop; corner → return; stale → skip.</li><li>ne = max(e, step) improves → push.</li></ol>

```swift
func minimumEffortPath(_ heights: [[Int]]) -> Int {
    let m = heights.count, n = heights[0].count
    var effort = [[Int]](repeating: [Int](repeating: .max, count: n),
                         count: m)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (effort, r, c)
    effort[0][0] = 0; h.push((0, 0, 0))
    while let t = h.pop() {
        let (e, r, c) = t
        if r == m - 1 && c == n - 1 { return e }
        if e > effort[r][c] { continue }
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            guard nr >= 0, nr < m, nc >= 0, nc < n else { continue }
            let ne = max(e, abs(heights[nr][nc] - heights[r][c]))
            if ne < effort[nr][nc] {
                effort[nr][nc] = ne; h.push((ne, nr, nc))
            }
        }
    }
    return 0
}
```

<p class="dsa-note">Same pattern as Dijkstra, with max in place of +.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Union-find over edges sorted by step" time="O(mn log mn)" space="O(mn)" >}}
<p><b>Idea.</b> list every neighbour pair with its height difference, sort, and union them from smallest up. The difference at which the corners first join is the answer (Kruskal's idea).</p>

<ol><li>Edges right and down with weight |Δh|.</li><li>Sort ascending; union.</li><li>Corners connected → current weight.</li></ol>

```swift
func minimumEffortPath(_ heights: [[Int]]) -> Int {
    let m = heights.count, n = heights[0].count
    var edges: [(Int, Int, Int)] = []  // (diff, cell, cell)
    for r in 0..<m {
        for c in 0..<n {
            let i = r * n + c, h = heights[r][c]
            if r + 1 < m { edges.append((abs(h - heights[r + 1][c]), i, i + n)) }
            if c + 1 < n { edges.append((abs(h - heights[r][c + 1]), i, i + 1)) }
        }
    }
    var dsu = DSU(m * n)
    for (w, a, b) in edges.sorted(by: { $0.0 < $1.0 }) {
        dsu.union(a, b)
        if dsu.find(0) == dsu.find(m * n - 1) { return w }
    }
    return 0  // a single cell
}
```

<p class="dsa-note">1 × 1 grid → 0 before any edge.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2 (pops in order)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (effort, cell)</th><th>Note</th></tr></thead><tbody><tr><td>(0, (0,0))</td><td>start</td></tr><tr><td>(1, (0,1)), (1, (0,2)), (1, (1,2))</td><td>the flat right side</td></tr><tr><td>(2, (1,0)), (2, (2,0)), (2, (2,1))</td><td>down the left</td></tr><tr class="hit"><td>(2, (2,2))</td><td>corner → 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Binary search + BFS</td><td>O(mn log H)</td><td>O(mn)</td><td>Easy to reason</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Dijkstra (max)</td><td>O(mn log mn)</td><td>O(mn)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sorted edges + DSU</td><td>O(mn log mn)</td><td>O(mn)</td><td>Kruskal view</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Path cost = <b>worst single edge</b> (minimax) → Dijkstra with max, Kruskal-style union-find, or binary search + reachability.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × 1 grid → 0 · all equal heights → 0 · one row.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/swim-in-rising-water/">#778 Swim in Rising Water</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-minimum-value/">#1102 Path With Maximum Minimum Value</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/min-cost-to-connect-all-points/">#1584 Min Cost to Connect All Points</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Dijkstra: ne = max(e, |Δh|); pop smallest; corner's first pop.</p></div></div>
