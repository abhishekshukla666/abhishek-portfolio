---
{
 "title": "Number of Islands II",
 "lc": 305,
 "difficulty": "Hard",
 "tags": [
  "Union-find",
  "Online connectivity",
  "Premium"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Union find",
 "weight": 16,
 "technique": "Each new land cell: +1 island, −1 per merge",
 "description": "An m × n grid starts as water. positions[i] turns a cell into land. After each addition, return the number of islands.",
 "problem": [
  "An m × n grid starts as water. positions[i] turns a cell into land. After each addition, return the number of islands.",
  "Recounting from scratch after every addition repeats work. Union-find handles growth: a new land cell is a new island (+1), and each union with a neighbouring island that succeeds merges two islands (−1). Adding the same cell twice changes nothing."
 ],
 "constraints": [
  "1 ≤ m, n, positions ≤ 10⁴; m · n ≤ 10⁴.",
  "LeetCode Premium problem."
 ],
 "example": "m = 3, n = 3\npositions = [[0,0],[0,1],[1,2],[2,1]]\n→ [1, 1, 2, 3]",
 "exampleNote": "(0, 1) joins (0, 0); the other two stay separate.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n + k α)",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Evaluate Division",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/evaluate-division/"
 },
 "next": {
  "title": "Minimize Malware Spread",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimize-malware-spread/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recount the islands after every addition" time="O(k · m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> set the cell to land, then count islands with a flood fill over the whole grid.</p>

<ol><li>Mark land.</li><li>Count components with DFS over the grid.</li><li>Append the count.</li></ol>

```swift
func numIslands2(_ m: Int, _ n: Int,
                 _ positions: [[Int]]) -> [Int] {
    var land = [[Bool]](repeating: [Bool](repeating: false, count: n),
                        count: m)
    return positions.map { p in
        land[p[0]][p[1]] = true
        var seen = land.map { $0.map { !$0 } }  // water counts as seen
        var count = 0
        for r in 0..<m {
            for c in 0..<n where !seen[r][c] {
                count += 1
                var stack = [(r, c)]
                seen[r][c] = true
                while let (a, b) = stack.popLast().map({ ($0.0, $0.1) }) {
                    for (dr, dc) in dirs {
                        let x = a + dr, y = b + dc
                        if x >= 0, x < m, y >= 0, y < n, !seen[x][y] {
                            seen[x][y] = true; stack.append((x, y))
                        }
                    }
                }
            }
        }
        return count
    }
}
```

<p class="dsa-note">k additions × a full scan each.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Union-find, online" time="O(m · n + k α)" space="O(m · n)" >}}
<p><b>Idea.</b> index cells r · n + c. On a new land cell, count += 1; for each land neighbour, if union succeeds, count −= 1.</p>

<ol><li>Already land → repeat the count.</li><li>Mark land; count += 1.</li><li>union with land neighbours; each success → count −= 1.</li></ol>

```swift
func numIslands2(_ m: Int, _ n: Int,
                 _ positions: [[Int]]) -> [Int] {
    var dsu = DSU(m * n)
    var land = [Bool](repeating: false, count: m * n), count = 0
    return positions.map { p in
        let i = p[0] * n + p[1]
        if !land[i] {
            land[i] = true; count += 1  // a new island
            for (dr, dc) in dirs {
                let r = p[0] + dr, c = p[1] + dc
                if r >= 0, r < m, c >= 0, c < n, land[r * n + c],
                   dsu.union(i, r * n + c) {
                    count -= 1  // two islands merged
                }
            }
        }
        return count
    }
}
```

<p class="dsa-note">DSU from Number of Provinces (its own count isn't used here).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Add</th><th>Land neighbours</th><th>count</th></tr></thead><tbody><tr><td>(0, 0)</td><td>none</td><td>1</td></tr><tr><td>(0, 1)</td><td>(0, 0) → merge</td><td>1</td></tr><tr><td>(1, 2)</td><td>none</td><td>2</td></tr><tr class="hit"><td>(2, 1)</td><td>none</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recount each time</td><td>O(k · mn)</td><td>O(mn)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Union-find</td><td>O(mn + k α)</td><td>O(mn)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Connectivity that <b>changes as things are added</b> → union-find, +1 per item, −1 per successful union.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Same position twice · cells joining several islands at once · 1 × 1 grid.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/number-of-islands/">#200 Number of Islands</a> · <a href="/notes/dsa/graphs-i-traversal/making-a-large-island/">#827 Making A Large Island</a> · #1970 Last Day Where You Can Still Cross</p></div><div class="tk hue-green"><span class="num">In one line</span><p>new land: count += 1; each successful union with a land neighbour: count −= 1.</p></div></div>
