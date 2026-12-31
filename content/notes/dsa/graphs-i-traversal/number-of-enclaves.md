---
{
 "title": "Number of Enclaves",
 "lc": 1020,
 "difficulty": "Medium",
 "tags": [
  "Grid DFS",
  "Border flood"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Grid DFS",
 "weight": 3,
 "technique": "Remove land reachable from the edge; count the rest",
 "description": "grid has 0 (sea) and 1 (land). Count the land cells from which you can't walk off the grid's edge, moving only across land.",
 "problem": [
  "grid has 0 (sea) and 1 (land). Count the land cells from which you can't walk off the grid's edge, moving only across land.",
  "A land cell escapes exactly when its island touches the border. Either check each island for a border cell, or, simpler, flood away every island that touches the border and count whatever land is left."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 500."
 ],
 "example": "[[0, 0, 0, 0],\n [1, 0, 1, 0],\n [0, 1, 1, 0],\n [0, 0, 0, 0]] → 3",
 "exampleNote": "The 1 at (1, 0) is on the edge; the other three are enclosed.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n) stack"
 },
 "prev": {
  "title": "Number of Islands",
  "url": "/notes/dsa/graphs-i-traversal/number-of-islands/"
 },
 "next": {
  "title": "Surrounded Regions",
  "url": "/notes/dsa/graphs-i-traversal/surrounded-regions/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS each island; keep it if it never touches the edge" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> drain each island with a queue and note whether any of its cells lies on the border. Enclosed islands add their size.</p>

<ol><li>New land → BFS, marking cells as sea.</li><li>edge = any cell in row 0 / m − 1 or column 0 / n − 1.</li><li>!edge → total += island size (the queue length).</li></ol>

```swift
func numEnclaves(_ grid: [[Int]]) -> Int {
    var g = grid, total = 0
    let m = g.count, n = g[0].count
    for sr in 0..<m {
        for sc in 0..<n where g[sr][sc] == 1 {
            g[sr][sc] = 0
            var q = [(sr, sc)], head = 0, edge = false
            while head < q.count {
                let (r, c) = q[head]; head += 1
                if r == 0 || c == 0 || r == m - 1 || c == n - 1 {
                    edge = true
                }
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n,
                       g[nr][nc] == 1 {
                        g[nr][nc] = 0; q.append((nr, nc))
                    }
                }
            }
            if !edge { total += q.count }  // fully enclosed
        }
    }
    return total
}
```

<p class="dsa-note">The queue itself holds the island's cells, so its length is the size.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Flood from the border, then count" time="O(m · n)" space="O(m · n) stack" >}}
<p><b>Idea.</b> sink every island reachable from a border cell. Whatever land survives is enclosed.</p>

<ol><li>sink(r, c) for every cell on the four edges.</li><li>Sum the remaining 1s.</li></ol>

```swift
func numEnclaves(_ grid: [[Int]]) -> Int {
    var g = grid
    let m = g.count, n = g[0].count
    func sink(_ r: Int, _ c: Int) {
        guard r >= 0, r < m, c >= 0, c < n,
              g[r][c] == 1 else { return }
        g[r][c] = 0
        sink(r + 1, c); sink(r - 1, c)
        sink(r, c + 1); sink(r, c - 1)
    }
    for r in 0..<m { sink(r, 0); sink(r, n - 1) }  // left, right
    for c in 0..<n { sink(0, c); sink(m - 1, c) }  // top, bottom
    return g.reduce(0) { $0 + $1.reduce(0, +) }  // land left
}
```

<p class="dsa-note">The same "start from the border" trick solves Surrounded Regions.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Grid after</th><th>Land left</th></tr></thead><tbody><tr><td>start</td><td class=mono>0000 / 1010 / 0110 / 0000</td><td class=mono>4</td></tr><tr class="hit"><td>sink from the edges</td><td class=mono>0000 / 0010 / 0110 / 0000</td><td class=mono>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Only (1, 0) touches the edge; the island of three never does.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS + edge flag</td><td>O(mn)</td><td>O(mn)</td><td>One pass</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Border flood</td><td>O(mn)</td><td>O(mn) stack</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Can't reach the boundary" → flood from the <b>boundary inward</b>, then look at what's untouched.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1-row or 1-column grid → 0 · no land · land everywhere.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/surrounded-regions/">#130 Surrounded Regions</a> · #1254 Number of Closed Islands · <a href="/notes/dsa/graphs-i-traversal/pacific-atlantic-water-flow/">#417 Pacific Atlantic Water Flow</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sink everything reachable from the edges; count remaining 1s.</p></div></div>
