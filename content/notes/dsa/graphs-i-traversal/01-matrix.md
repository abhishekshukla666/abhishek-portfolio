---
{
 "title": "01 Matrix",
 "lc": 542,
 "difficulty": "Medium",
 "tags": [
  "Multi-source BFS",
  "DP"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 14,
 "technique": "BFS outward from all zeros",
 "description": "For each cell of a 0/1 matrix, return the distance (in up/down/left/right steps) to the nearest 0.",
 "problem": [
  "For each cell of a 0/1 matrix, return the distance (in up/down/left/right steps) to the nearest 0.",
  "Searching from each 1 repeats work. Turn it around: all 0s are distance 0, so start a BFS from every 0 at once; the first time the wave reaches a cell is its distance. Alternatively, two DP sweeps (top-left, then bottom-right) cover every direction a shortest path can come from."
 ],
 "constraints": [
  "1 ≤ m · n ≤ 10⁴; at least one 0."
 ],
 "example": "[[0, 0, 0],\n [0, 1, 0],\n [1, 1, 1]]\n→ [[0, 0, 0],\n   [0, 1, 0],\n   [1, 2, 1]]",
 "exampleNote": "The middle of the bottom row is two steps from any 0.",
 "approachCount": 3,
 "best": {
  "time": "O(m · n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Rotting Oranges",
  "url": "/notes/dsa/graphs-i-traversal/rotting-oranges/"
 },
 "next": {
  "title": "Walls and Gates",
  "url": "/notes/dsa/graphs-i-traversal/walls-and-gates/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS from every 1" time="O((m · n)²)" space="O(m · n)" >}}
<p><b>Idea.</b> for each 1, BFS outward until the first 0 appears.</p>

<ol><li>Per 1: BFS with its own seen set.</li><li>First 0 found → distance; stop that search.</li></ol>

```swift
func updateMatrix(_ mat: [[Int]]) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    var d = mat
    for sr in 0..<m {
        for sc in 0..<n where mat[sr][sc] == 1 {
            var seen: Set = [sr * n + sc], q = [(sr, sc, 0)], head = 0
            search: while head < q.count {
                let (r, c, dist) = q[head]; head += 1
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    guard nr >= 0, nr < m, nc >= 0, nc < n,
                          seen.insert(nr * n + nc).inserted
                    else { continue }
                    if mat[nr][nc] == 0 { d[sr][sc] = dist + 1; break search }
                    q.append((nr, nc, dist + 1))
                }
            }
        }
    }
    return d
}
```

<p class="dsa-note">A labelled break exits both loops.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Multi-source BFS from the zeros" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> every 0 starts in the queue with distance 0; each other cell is −1 (unreached). The first visit sets its distance to the parent's + 1.</p>

<ol><li>d = 0 for zeros, −1 otherwise; queue the zeros.</li><li>Pop; unreached neighbour → d + 1, queue it.</li></ol>

```swift
func updateMatrix(_ mat: [[Int]]) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    var d = mat.map { $0.map { $0 == 0 ? 0 : -1 } }  // -1 = unreached
    var q: [(Int, Int)] = [], head = 0
    for r in 0..<m {
        for c in 0..<n where mat[r][c] == 0 { q.append((r, c)) }
    }
    while head < q.count {
        let (r, c) = q[head]; head += 1
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, d[nr][nc] == -1 {
                d[nr][nc] = d[r][c] + 1; q.append((nr, nc))
            }
        }
    }
    return d
}
```

<p class="dsa-note">Each cell is queued once.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two DP sweeps" time="O(m · n)" space="O(1) extra" >}}
<p><b>Idea.</b> a shortest path to the nearest 0 comes in from some mix of directions. Sweep top-left → bottom-right using up and left neighbours, then bottom-right → top-left using down and right.</p>

<ol><li>d = 0 for zeros, m + n (∞) otherwise.</li><li>Pass 1: d = min(d, up + 1, left + 1).</li><li>Pass 2: d = min(d, down + 1, right + 1).</li></ol>

```swift
func updateMatrix(_ mat: [[Int]]) -> [[Int]] {
    let m = mat.count, n = mat[0].count, inf = m + n
    var d = mat.map { $0.map { $0 == 0 ? 0 : inf } }
    for r in 0..<m {
        for c in 0..<n where d[r][c] > 0 {  // from up and left
            if r > 0 { d[r][c] = min(d[r][c], d[r - 1][c] + 1) }
            if c > 0 { d[r][c] = min(d[r][c], d[r][c - 1] + 1) }
        }
    }
    for r in stride(from: m - 1, through: 0, by: -1) {
        for c in stride(from: n - 1, through: 0, by: -1)
        where d[r][c] > 0 {  // from down and right
            if r < m - 1 { d[r][c] = min(d[r][c], d[r + 1][c] + 1) }
            if c < n - 1 { d[r][c] = min(d[r][c], d[r][c + 1] + 1) }
        }
    }
    return d
}
```

<p class="dsa-note">No queue at all; two linear passes.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 3 (∞ = 5)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Cell</th><th>Pass 1 (up, left)</th><th>Pass 2 (down, right)</th></tr></thead><tbody><tr><td>(1, 1)</td><td>up 0 + 1 = 1</td><td>1</td></tr><tr><td>(2, 0)</td><td>up 0 + 1 = 1</td><td>1</td></tr><tr><td>(2, 1)</td><td>min(up 1, left 1) + 1 = 2</td><td>2</td></tr><tr class="hit"><td>(2, 2)</td><td>up 0 + 1 = 1</td><td>1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS from each 1</td><td>O((mn)²)</td><td>O(mn)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Multi-source BFS</td><td>O(mn)</td><td>O(mn)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two DP sweeps</td><td>O(mn)</td><td>O(1)</td><td>No queue</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Distance to the nearest X" for every cell → <b>BFS from all X at once</b> (or two directional DP sweeps).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All zeros · a single 0 in a corner · one row.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/rotting-oranges/">#994 Rotting Oranges</a> · <a href="/notes/dsa/graphs-i-traversal/walls-and-gates/">#286 Walls and Gates</a> · #1162 As Far from Land as Possible</p></div><div class="tk hue-green"><span class="num">In one line</span><p>queue all 0s; first visit = distance; or DP min over up/left, then down/right.</p></div></div>
