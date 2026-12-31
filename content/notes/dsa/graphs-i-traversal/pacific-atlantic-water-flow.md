---
{
 "title": "Pacific Atlantic Water Flow",
 "lc": 417,
 "difficulty": "Medium",
 "tags": [
  "Grid DFS",
  "Reverse flood"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Grid DFS",
 "weight": 5,
 "technique": "Flood uphill from each ocean; intersect",
 "description": "heights is an island map. The Pacific touches the top and left edges, the Atlantic the bottom and right. Water flows to a neighbour of equal or lower heigh",
 "problem": [
  "heights is an island map. The Pacific touches the top and left edges, the Atlantic the bottom and right. Water flows to a neighbour of equal or lower height. Return every cell from which water can reach both oceans.",
  "Checking each cell separately repeats the same searches. Reverse the flow: start at each ocean's shore and climb to neighbours of equal or greater height. Those are the cells that drain into that ocean. The answer is where both floods meet."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 200; 0 ≤ heights ≤ 10⁵."
 ],
 "example": "[[1, 2, 3],\n [8, 9, 4],\n [7, 6, 5]]\n→ every cell except (0, 0), (0, 1)",
 "exampleNote": "(0, 0) and (0, 1) are low cells that can't reach the Atlantic side.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Surrounded Regions",
  "url": "/notes/dsa/graphs-i-traversal/surrounded-regions/"
 },
 "next": {
  "title": "Number of Distinct Islands",
  "url": "/notes/dsa/graphs-i-traversal/number-of-distinct-islands/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Search downhill from every cell" time="O((m · n)²)" space="O(m · n)" >}}
<p><b>Idea.</b> from each cell, DFS to neighbours of height ≤ current and record whether you ever reach a Pacific or an Atlantic edge.</p>

<ol><li>Stack from (sr, sc); seen set.</li><li>Row 0 or column 0 → Pacific; last row or column → Atlantic.</li><li>Both → add the cell.</li></ol>

```swift
func pacificAtlantic(_ heights: [[Int]]) -> [[Int]] {
    let m = heights.count, n = heights[0].count
    var out: [[Int]] = []
    for sr in 0..<m {
        for sc in 0..<n {
            var seen: Set = [sr * n + sc], stack = [(sr, sc)]
            var pac = false, atl = false
            while let p = stack.popLast() {
                let (r, c) = p
                if r == 0 || c == 0 { pac = true }
                if r == m - 1 || c == n - 1 { atl = true }
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    guard nr >= 0, nr < m, nc >= 0, nc < n,
                          heights[nr][nc] <= heights[r][c],
                          seen.insert(nr * n + nc).inserted
                    else { continue }
                    stack.append((nr, nc))
                }
            }
            if pac && atl { out.append([sr, sc]) }
        }
    }
    return out
}
```

<p class="dsa-note">Each search can visit the whole grid.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Reverse flood from both oceans" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> from all Pacific shore cells, move to neighbours that are at least as high (water could flow back down). Do the same from the Atlantic shore. Cells marked by both floods are the answer.</p>

<ol><li>flood(starts) → reachable grid, climbing to ≥ heights.</li><li>Pacific starts: row 0 and column 0; Atlantic: last row and column.</li><li>Return cells true in both.</li></ol>

```swift
func pacificAtlantic(_ heights: [[Int]]) -> [[Int]] {
    let m = heights.count, n = heights[0].count
    func flood(_ starts: [(Int, Int)]) -> [[Bool]] {
        var seen = [[Bool]](repeating: [Bool](repeating: false,
                                              count: n), count: m)
        for (r, c) in starts { seen[r][c] = true }
        var stack = starts
        while let p = stack.popLast() {
            for (dr, dc) in dirs {
                let r = p.0 + dr, c = p.1 + dc
                guard r >= 0, r < m, c >= 0, c < n, !seen[r][c],
                      heights[r][c] >= heights[p.0][p.1]  // uphill
                else { continue }
                seen[r][c] = true; stack.append((r, c))
            }
        }
        return seen
    }
    let pac = flood((0..<m).map { ($0, 0) } + (0..<n).map { (0, $0) })
    let atl = flood((0..<m).map { ($0, n - 1) }
                    + (0..<n).map { (m - 1, $0) })
    var out: [[Int]] = []
    for r in 0..<m {
        for c in 0..<n where pac[r][c] && atl[r][c] {
            out.append([r, c])
        }
    }
    return out
}
```

<p class="dsa-note">Each flood visits every cell at most once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2 (P = Pacific, A = Atlantic)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>Pacific reach</th><th>Atlantic reach</th><th>Both</th></tr></thead><tbody><tr><td>0</td><td class=mono>P P P</td><td class=mono>· · A</td><td class=mono>(0, 2)</td></tr><tr><td>1</td><td class=mono>P P P</td><td class=mono>A A A</td><td class=mono>all three</td></tr><tr class="hit"><td>2</td><td class=mono>P P P</td><td class=mono>A A A</td><td class=mono>all three ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Search from each cell</td><td>O((mn)²)</td><td>O(mn)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Reverse flood</td><td>O(mn)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Which cells can reach target X?" → start at <b>X and search backwards</b> (reverse the edge direction).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × 1 grid → that cell · all equal heights → every cell · strictly increasing rows.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/number-of-enclaves/">#1020 Number of Enclaves</a> · <a href="/notes/dsa/graphs-i-traversal/surrounded-regions/">#130 Surrounded Regions</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/swim-in-rising-water/">#778 Swim in Rising Water</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>flood uphill (≥) from each ocean's shore; answer = cells in both floods.</p></div></div>
