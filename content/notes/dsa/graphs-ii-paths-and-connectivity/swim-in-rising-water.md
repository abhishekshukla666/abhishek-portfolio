---
{
 "title": "Swim in Rising Water",
 "lc": 778,
 "difficulty": "Hard",
 "tags": [
  "Minimax path",
  "Dijkstra",
  "Binary search"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 27,
 "technique": "Time needed = the highest cell on the path",
 "description": "grid[i][j] is an elevation (a permutation of 0 … n² − 1). At time t you can swim between adjacent cells whose elevations are both ≤ t. Return the least tim",
 "problem": [
  "grid[i][j] is an elevation (a permutation of 0 … n² − 1). At time t you can swim between adjacent cells whose elevations are both ≤ t. Return the least time to get from the top-left to the bottom-right.",
  "You can cross a path at time t exactly when its highest cell is ≤ t. So minimise the path's maximum. Binary-search t with a reachability check, or expand from the start always through the lowest available cell."
 ],
 "constraints": [
  "1 ≤ n ≤ 50; values are distinct."
 ],
 "example": "[[0, 2], [1, 3]] → 3\n5 × 5 spiral with a gap → 16",
 "exampleNote": "The corner itself has elevation 3, so you must wait for it.",
 "approachCount": 2,
 "best": {
  "time": "O(n² log n)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Minimum Cost Path with Edge Reversals",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-cost-path-with-edge-reversals/"
 },
 "next": {
  "title": "Minimum Weighted Subgraph With the Required Paths",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-weighted-subgraph-with-the-required-paths/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Binary search on time + DFS" time="O(n² log n²)" space="O(n²)" >}}
<p><b>Idea.</b> ok(t): can you reach the corner using only cells ≤ t? It's monotonic in t, so binary-search the smallest working t.</p>

<ol><li>lo = 0, hi = n² − 1.</li><li>ok(t): start ≤ t, DFS over cells ≤ t.</li><li>ok → hi = mid else lo = mid + 1.</li></ol>

```swift
func swimInWater(_ grid: [[Int]]) -> Int {
    let n = grid.count
    func ok(_ t: Int) -> Bool {
        guard grid[0][0] <= t else { return false }
        var seen: Set = [0], stack = [(0, 0)]
        while let p = stack.popLast() {
            if p == (n - 1, n - 1) { return true }
            for (dr, dc) in dirs {
                let r = p.0 + dr, c = p.1 + dc
                if r >= 0, r < n, c >= 0, c < n, grid[r][c] <= t,
                   seen.insert(r * n + c).inserted {
                    stack.append((r, c))
                }
            }
        }
        return false
    }
    var lo = 0, hi = n * n - 1
    while lo < hi {
        let mid = (lo + hi) / 2
        if ok(mid) { hi = mid } else { lo = mid + 1 }
    }
    return lo
}
```

<p class="dsa-note">The start cell itself must be ≤ t.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dijkstra on the running maximum" time="O(n² log n)" space="O(n²)" >}}
<p><b>Idea.</b> the heap holds border cells keyed by the highest elevation on the way there. Popping the lowest first means the corner's first pop gives the minimum possible maximum.</p>

<ol><li>Push (grid[0][0], 0, 0); mark seen.</li><li>Pop (t, r, c); corner → t.</li><li>Push unseen neighbours with max(t, elevation).</li></ol>

```swift
func swimInWater(_ grid: [[Int]]) -> Int {
    let n = grid.count
    var seen = [[Bool]](repeating: [Bool](repeating: false, count: n),
                        count: n)
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (max so far, r, c)
    h.push((grid[0][0], 0, 0)); seen[0][0] = true
    while let e = h.pop() {
        let (t, r, c) = e
        if r == n - 1 && c == n - 1 { return t }
        for (dr, dc) in dirs {
            let a = r + dr, b = c + dc
            if a >= 0, a < n, b >= 0, b < n, !seen[a][b] {
                seen[a][b] = true
                h.push((max(t, grid[a][b]), a, b))
            }
        }
    }
    return -1
}
```

<p class="dsa-note">Marking on push is enough because keys never decrease along a path.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0, 2], [1, 3]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (t, cell)</th><th>Pushed</th></tr></thead><tbody><tr><td>(0, (0,0))</td><td>(1, (1,0)), (2, (0,1))</td></tr><tr><td>(1, (1,0))</td><td>(3, (1,1))</td></tr><tr><td>(2, (0,1))</td><td>(1,1) already seen</td></tr><tr class="hit"><td>(3, (1,1))</td><td>corner → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Binary search + DFS</td><td>O(n² log n²)</td><td>O(n²)</td><td>Monotonic check</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dijkstra (max)</td><td>O(n² log n)</td><td>O(n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Earliest time a path opens" = minimise the <b>maximum on the path</b> → minimax Dijkstra or binary search.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → grid[0][0] · corner is the highest cell · start is high.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-minimum-effort/">#1631 Path With Minimum Effort</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-minimum-value/">#1102 Path With Maximum Minimum Value</a> · #1970 Last Day Where You Can Still Cross</p></div><div class="tk hue-green"><span class="num">In one line</span><p>min-heap of max elevation so far; first pop of the corner.</p></div></div>
