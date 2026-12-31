---
{
 "title": "Walls and Gates",
 "lc": 286,
 "difficulty": "Medium",
 "tags": [
  "Multi-source BFS",
  "Premium"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 15,
 "technique": "BFS from all gates; first arrival is the nearest gate",
 "description": "rooms holds −1 (wall), 0 (gate) or INF = 2³¹ − 1 (empty room). Fill each empty room in place with the distance to its nearest gate; leave INF where no gate",
 "problem": [
  "rooms holds −1 (wall), 0 (gate) or INF = 2³¹ − 1 (empty room). Fill each empty room in place with the distance to its nearest gate; leave INF where no gate is reachable.",
  "Exactly 01 Matrix with walls: start from all gates together, and a room's distance is set the first time the wave reaches it. Only INF cells are ever entered, which also skips walls and gates."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 250.",
  "LeetCode Premium problem."
 ],
 "example": "INF  -1   0  INF        3  -1   0   1\nINF INF INF  -1   →    2   2   1  -1\nINF  -1 INF  -1        1  -1   2  -1\n  0  -1 INF INF        0  -1   3   4",
 "exampleNote": "INF stands for 2147483647.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "01 Matrix",
  "url": "/notes/dsa/graphs-i-traversal/01-matrix/"
 },
 "next": {
  "title": "Shortest Path in Binary Matrix",
  "url": "/notes/dsa/graphs-i-traversal/shortest-path-in-binary-matrix/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS from each gate separately" time="O(k · m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> run a BFS from every gate and lower a room's value whenever this gate reaches it sooner. A room that isn't improved isn't expanded further.</p>

<ol><li>For each gate: BFS.</li><li>Neighbour value &gt; current + 1 → set it, queue it.</li></ol>

```swift
func wallsAndGates(_ rooms: inout [[Int]]) {
    let m = rooms.count, n = rooms[0].count
    for gr in 0..<m {
        for gc in 0..<n where rooms[gr][gc] == 0 {
            var q = [(gr, gc)], head = 0
            while head < q.count {
                let (r, c) = q[head]; head += 1
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n,
                       rooms[nr][nc] > rooms[r][c] + 1 {  // closer now
                        rooms[nr][nc] = rooms[r][c] + 1
                        q.append((nr, nc))
                    }
                }
            }
        }
    }
}
```

<p class="dsa-note">k gates means up to k full searches.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Multi-source BFS from all gates" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> queue every gate at distance 0. BFS fills each INF room once, in order of distance, so the first value written is the nearest gate's.</p>

<ol><li>Queue all cells equal to 0.</li><li>Pop; INF neighbour → current + 1, queue it.</li></ol>

```swift
func wallsAndGates(_ rooms: inout [[Int]]) {
    let m = rooms.count, n = rooms[0].count, inf = Int(Int32.max)
    var q: [(Int, Int)] = [], head = 0
    for r in 0..<m {
        for c in 0..<n where rooms[r][c] == 0 { q.append((r, c)) }
    }
    while head < q.count {
        let (r, c) = q[head]; head += 1
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, rooms[nr][nc] == inf {
                rooms[nr][nc] = rooms[r][c] + 1; q.append((nr, nc))
            }
        }
    }
}
```

<p class="dsa-note">Walls (−1) and gates (0) are never INF, so they're skipped for free.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>BFS level</th><th>Rooms filled</th></tr></thead><tbody><tr><td>0</td><td>gates (0, 2) and (3, 0)</td></tr><tr><td>1</td><td>(0, 3) (1, 2) (2, 0)</td></tr><tr><td>2</td><td>(1, 1) (2, 2) (1, 0)</td></tr><tr><td>3</td><td>(0, 0) (3, 2)</td></tr><tr class="hit"><td>4</td><td>(3, 3) ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS per gate</td><td>O(k · mn)</td><td>O(mn)</td><td>Few gates</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Multi-source BFS</td><td>O(mn)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Nearest-of-many-sources distance on a grid with obstacles → <b>multi-source BFS</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No gates (everything stays INF) · rooms walled off · gates next to each other.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/01-matrix/">#542 01 Matrix</a> · <a href="/notes/dsa/graphs-i-traversal/rotting-oranges/">#994 Rotting Oranges</a> · #317 Shortest Distance from All Buildings</p></div><div class="tk hue-green"><span class="num">In one line</span><p>queue all gates; INF neighbour → current + 1.</p></div></div>
