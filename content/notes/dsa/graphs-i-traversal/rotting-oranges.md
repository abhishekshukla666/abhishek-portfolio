---
{
 "title": "Rotting Oranges",
 "lc": 994,
 "difficulty": "Medium",
 "tags": [
  "Multi-source BFS",
  "Grid"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 13,
 "technique": "Start BFS from every rotten orange at once",
 "description": "0 is empty, 1 a fresh orange, 2 a rotten one. Each minute, fresh oranges next to a rotten one rot. Return the minutes until none are fresh, or −1 if some n",
 "problem": [
  "0 is empty, 1 a fresh orange, 2 a rotten one. Each minute, fresh oranges next to a rotten one rot. Return the minutes until none are fresh, or −1 if some never rot.",
  "Rot spreads like a wave from all rotten oranges at the same time. Put all of them in the queue at minute 0; each BFS level is one minute. Count fresh oranges so you know at the end whether any were never reached."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 10."
 ],
 "example": "[[2, 1, 1],\n [1, 1, 0],\n [0, 1, 1]] → 4\n[[2, 1, 1],\n [0, 1, 1],\n [1, 0, 1]] → -1\n[[0, 2]] → 0",
 "exampleNote": "Second: the bottom-left orange is cut off.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Longest Path With Different Adjacent Characters",
  "url": "/notes/dsa/graphs-i-traversal/longest-path-with-different-adjacent-characters/"
 },
 "next": {
  "title": "01 Matrix",
  "url": "/notes/dsa/graphs-i-traversal/01-matrix/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Simulate minute by minute" time="O((m · n)²)" space="O(m · n)" >}}
<p><b>Idea.</b> each minute, scan the grid and rot every fresh orange that has a rotten neighbour (writing into a copy so this minute's rot doesn't spread twice). Stop when nothing changes.</p>

<ol><li>next = copy; fresh next to rotten → 2 in next.</li><li>Nothing changed → stop; else minutes += 1.</li><li>Any 1 left → −1.</li></ol>

```swift
func orangesRotting(_ grid: [[Int]]) -> Int {
    var g = grid, minutes = 0
    let m = g.count, n = g[0].count
    while true {
        var next = g, changed = false
        for r in 0..<m {
            for c in 0..<n where g[r][c] == 1 {
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n, g[nr][nc] == 2 {
                        next[r][c] = 2; changed = true; break
                    }
                }
            }
        }
        if !changed { break }
        g = next; minutes += 1
    }
    return g.joined().contains(1) ? -1 : minutes
}
```

<p class="dsa-note">Up to m · n minutes, each a full scan.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Multi-source BFS" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> queue every rotten orange; count fresh ones. Process the queue one level at a time; each level rots the fresh neighbours and is one minute.</p>

<ol><li>Queue all 2s; fresh = number of 1s.</li><li>While queue and fresh &gt; 0: process one level, minutes += 1.</li><li>fresh == 0 ? minutes : −1.</li></ol>

```swift
func orangesRotting(_ grid: [[Int]]) -> Int {
    var g = grid, q: [(Int, Int)] = [], fresh = 0
    let m = g.count, n = g[0].count
    for r in 0..<m {
        for c in 0..<n {
            if g[r][c] == 2 { q.append((r, c)) }
            if g[r][c] == 1 { fresh += 1 }
        }
    }
    var head = 0, minutes = 0
    while head < q.count && fresh > 0 {
        let end = q.count  // this level = this minute
        while head < end {
            let (r, c) = q[head]; head += 1
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                if nr >= 0, nr < m, nc >= 0, nc < n, g[nr][nc] == 1 {
                    g[nr][nc] = 2; fresh -= 1; q.append((nr, nc))
                }
            }
        }
        minutes += 1
    }
    return fresh == 0 ? minutes : -1
}
```

<p class="dsa-note">Stopping when fresh hits 0 avoids counting a last empty minute.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the first example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Minute</th><th>Newly rotten</th><th>fresh left</th></tr></thead><tbody><tr><td>0</td><td>(0, 0) is the source</td><td>6</td></tr><tr><td>1</td><td>(0, 1) (1, 0)</td><td>4</td></tr><tr><td>2</td><td>(0, 2) (1, 1)</td><td>2</td></tr><tr><td>3</td><td>(2, 1)</td><td>1</td></tr><tr class="hit"><td>4</td><td>(2, 2)</td><td>0 → 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Simulate</td><td>O((mn)²)</td><td>O(mn)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Multi-source BFS</td><td>O(mn)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Something spreads from <b>many starting points at once</b>, one step per tick → multi-source BFS, one level per tick.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No fresh oranges → 0 · fresh but no rotten → −1 · unreachable pockets.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/01-matrix/">#542 01 Matrix</a> · <a href="/notes/dsa/graphs-i-traversal/walls-and-gates/">#286 Walls and Gates</a> · #1162 As Far from Land as Possible</p></div><div class="tk hue-green"><span class="num">In one line</span><p>queue all 2s, count 1s; BFS level = minute; fresh == 0 ? minutes : −1.</p></div></div>
