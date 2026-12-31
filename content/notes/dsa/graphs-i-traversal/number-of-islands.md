---
{
 "title": "Number of Islands",
 "lc": 200,
 "difficulty": "Medium",
 "tags": [
  "Grid DFS",
  "BFS",
  "Connected components"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Grid DFS",
 "weight": 2,
 "technique": "Count flood fills",
 "description": "grid has \"1\" (land) and \"0\" (water). Count the islands: groups of land connected horizontally or vertically.",
 "problem": [
  "grid has \"1\" (land) and \"0\" (water). Count the islands: groups of land connected horizontally or vertically.",
  "Scan every cell. Each time you find land that hasn't been visited, that's a new island; sink the whole island (turn it to water) so its other cells aren't counted again."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 300; cells are the Characters \"0\" and \"1\"."
 ],
 "example": "[\"11000\",\n \"11000\",\n \"00100\",\n \"00011\"] → 3",
 "exampleNote": "Diagonal neighbours don't connect.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(min(m, n)) queue"
 },
 "prev": {
  "title": "Flood Fill",
  "url": "/notes/dsa/graphs-i-traversal/flood-fill/"
 },
 "next": {
  "title": "Number of Enclaves",
  "url": "/notes/dsa/graphs-i-traversal/number-of-enclaves/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS: sink each island" time="O(m · n)" space="O(m · n) stack" >}}
<p><b>Idea.</b> on finding a "1", count it and recursively turn it and all connected land into "0".</p>

<ol><li>For each cell == "1": count += 1; sink(r, c).</li><li>sink: in bounds and "1" → set "0", recurse 4 ways.</li></ol>

```swift
func numIslands(_ grid: [[Character]]) -> Int {
    var g = grid, count = 0
    let m = g.count, n = g[0].count
    func sink(_ r: Int, _ c: Int) {
        guard r >= 0, r < m, c >= 0, c < n,
              g[r][c] == "1" else { return }
        g[r][c] = "0"
        sink(r + 1, c); sink(r - 1, c)
        sink(r, c + 1); sink(r, c - 1)
    }
    for r in 0..<m {
        for c in 0..<n where g[r][c] == "1" {
            count += 1  // a new island; sink all of it
            sink(r, c)
        }
    }
    return count
}
```

<p class="dsa-note">Modifies a copy of the grid instead of keeping a visited set.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS per island" time="O(m · n)" space="O(min(m, n)) queue" >}}
<p><b>Idea.</b> same counting, but each island is drained with a queue. Mark land as water when it's queued.</p>

<ol><li>Find unvisited "1": count += 1; mark; queue it.</li><li>Pop; queue every "1" neighbour, marking it.</li></ol>

```swift
func numIslands(_ grid: [[Character]]) -> Int {
    var g = grid, count = 0
    let m = g.count, n = g[0].count
    for sr in 0..<m {
        for sc in 0..<n where g[sr][sc] == "1" {
            count += 1
            g[sr][sc] = "0"
            var q = [(sr, sc)], head = 0
            while head < q.count {
                let (r, c) = q[head]; head += 1
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n,
                       g[nr][nc] == "1" {
                        g[nr][nc] = "0"; q.append((nr, nc))
                    }
                }
            }
        }
    }
    return count
}
```

<p class="dsa-note">The BFS frontier is at most about the grid's smaller side wide.</p><p class="dsa-why"><b>Third option:</b> union-find also counts components (start with one set per land cell, union neighbours, count roots). It's covered in Graphs II and shines when land is added over time (#305).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Scan hits</th><th>count</th><th>Sunk</th></tr></thead><tbody><tr><td>(0, 0)</td><td>1</td><td>(0,0) (0,1) (1,0) (1,1)</td></tr><tr><td>(2, 2)</td><td>2</td><td>(2,2)</td></tr><tr class="hit"><td>(3, 3)</td><td>3</td><td>(3,3) (3,4) ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS sink</td><td>O(mn)</td><td>O(mn) stack</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS</td><td>O(mn)</td><td>O(min(m, n))</td><td>Large grids</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count connected groups in a grid → scan, and <b>flood-fill each new group</b> once.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All water → 0 · all land → 1 · single row or column.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/number-of-distinct-islands/">#694 Number of Distinct Islands</a> · #695 Max Area of Island · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/number-of-islands-ii/">#305 Number of Islands II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>for each "1": count += 1, sink it (DFS/BFS turning land to water).</p></div></div>
