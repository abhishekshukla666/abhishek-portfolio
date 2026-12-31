---
{
 "title": "Number of Distinct Islands",
 "lc": 694,
 "difficulty": "Medium",
 "tags": [
  "Grid DFS",
  "Hashing shapes",
  "Premium"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Grid DFS",
 "weight": 6,
 "technique": "Describe each island by a translation-free key",
 "description": "Count islands of 1s that have different shapes. Two islands are the same if one can be shifted (not rotated or reflected) onto the other.",
 "problem": [
  "Count islands of 1s that have different shapes. Two islands are the same if one can be shifted (not rotated or reflected) onto the other.",
  "Give every island a key that ignores where it sits. Either list its cells relative to its first scanned cell, or record the DFS path itself (directions plus \"back\" markers). Equal shapes produce equal keys; a set counts them."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 50.",
  "LeetCode Premium problem."
 ],
 "example": "[[1, 1, 0, 1, 1],\n [1, 0, 0, 0, 0],\n [0, 0, 0, 0, 1],\n [1, 1, 0, 1, 1]] → 3",
 "exampleNote": "The top-left and bottom-right L shapes are mirror images, so they differ.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Pacific Atlantic Water Flow",
  "url": "/notes/dsa/graphs-i-traversal/pacific-atlantic-water-flow/"
 },
 "next": {
  "title": "Making A Large Island",
  "url": "/notes/dsa/graphs-i-traversal/making-a-large-island/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Relative cell offsets as the key" time="O(m · n log(m · n))" space="O(m · n)" >}}
<p><b>Idea.</b> the first cell found by the row-major scan is the same corner for every copy of a shape. Store each cell's offset from it (encoded as one Int), sorted.</p>

<ol><li>DFS the island; offset = (r − sr, c − sc).</li><li>Encode dr · 2n + (dc + n); sort.</li><li>Insert the array into a Set; return its size.</li></ol>

```swift
func numDistinctIslands(_ grid: [[Int]]) -> Int {
    var g = grid, shapes = Set<[Int]>()
    let m = g.count, n = g[0].count
    for sr in 0..<m {
        for sc in 0..<n where g[sr][sc] == 1 {
            var cells: [Int] = [], stack = [(sr, sc)]
            g[sr][sc] = 0
            while let p = stack.popLast() {
                // offset from the island's first cell
                cells.append((p.0 - sr) * 2 * n + (p.1 - sc + n))
                for (dr, dc) in dirs {
                    let r = p.0 + dr, c = p.1 + dc
                    if r >= 0, r < m, c >= 0, c < n, g[r][c] == 1 {
                        g[r][c] = 0; stack.append((r, c))
                    }
                }
            }
            shapes.insert(cells.sorted())
        }
    }
    return shapes.count
}
```

<p class="dsa-note">dc can be negative, hence the + n shift.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="DFS path signature" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> record the move taken into each cell (d, u, r, l) and a "b" when leaving it. Same shape and same scan start → same string. The b markers stop different shapes from producing the same move sequence.</p>

<ol><li>dfs(r, c, move): append move, recurse in a fixed order, append "b".</li><li>Start each island with "s".</li><li>Count distinct strings.</li></ol>

```swift
func numDistinctIslands(_ grid: [[Int]]) -> Int {
    var g = grid, shapes = Set<String>(), path = ""
    let m = g.count, n = g[0].count
    func dfs(_ r: Int, _ c: Int, _ move: Character) {
        guard r >= 0, r < m, c >= 0, c < n,
              g[r][c] == 1 else { return }
        g[r][c] = 0
        path.append(move)
        dfs(r + 1, c, "d"); dfs(r - 1, c, "u")
        dfs(r, c + 1, "r"); dfs(r, c - 1, "l")
        path.append("b")  // backtrack: this branch is done
    }
    for r in 0..<m {
        for c in 0..<n where g[r][c] == 1 {
            path = ""; dfs(r, c, "s"); shapes.insert(path)
        }
    }
    return shapes.count
}
```

<p class="dsa-note">No sorting; the fixed direction order makes the walk deterministic.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Island start</th><th>Signature</th><th>New?</th></tr></thead><tbody><tr><td>(0, 0)</td><td class=mono>s d b r b b</td><td class=mono>yes</td></tr><tr><td>(0, 3)</td><td class=mono>s r b b</td><td class=mono>yes</td></tr><tr><td>(2, 4)</td><td class=mono>s d l b b b</td><td class=mono>yes</td></tr><tr class="hit"><td>(3, 0)</td><td class=mono>s r b b</td><td class=mono>no (same as (0, 3))</td></tr></tbody></table></div>

<p class="dsa-note">3 distinct shapes ✓</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sorted offsets</td><td>O(mn log mn)</td><td>O(mn)</td><td>Easy to extend</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Path signature</td><td>O(mn)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count <b>distinct shapes</b> → canonical key per component (offsets from a fixed anchor, or a DFS path string) in a set.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One cell islands all match · mirrored shapes differ · no land → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/number-of-islands/">#200 Number of Islands</a> · #711 Number of Distinct Islands II · <a href="/notes/dsa/hashing-and-frequency-counting/group-anagrams/">#49 Group Anagrams</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>key = DFS moves + "b" on return (or sorted offsets from the first cell); count distinct keys.</p></div></div>
