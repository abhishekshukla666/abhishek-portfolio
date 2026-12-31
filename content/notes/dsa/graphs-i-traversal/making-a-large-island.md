---
{
 "title": "Making A Large Island",
 "lc": 827,
 "difficulty": "Hard",
 "tags": [
  "Grid DFS",
  "Component labels"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Grid DFS",
 "weight": 7,
 "technique": "Label islands with ids and sizes; try each 0",
 "description": "In an n × n grid of 0s and 1s you may change at most one 0 into 1. Return the size of the largest island possible.",
 "problem": [
  "In an n × n grid of 0s and 1s you may change at most one 0 into 1. Return the size of the largest island possible.",
  "Flipping a 0 joins the islands around it. Label every island once with an id and remember its size; then a 0's result is 1 plus the sizes of its distinct neighbouring islands. Use a set, because one island can touch the 0 from two sides."
 ],
 "constraints": [
  "1 ≤ n ≤ 500."
 ],
 "example": "[[1, 0], [0, 1]] → 3\n[[1, 1], [1, 0]] → 4\n[[1, 1], [1, 1]] → 4",
 "exampleNote": "With no 0 to flip, the answer is n².",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Number of Distinct Islands",
  "url": "/notes/dsa/graphs-i-traversal/number-of-distinct-islands/"
 },
 "next": {
  "title": "Clone Graph",
  "url": "/notes/dsa/graphs-i-traversal/clone-graph/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Flip each 0 and measure" time="O(n⁴)" space="O(n²)" >}}
<p><b>Idea.</b> try every 0: set it to 1, BFS the island containing it, and put it back.</p>

<ol><li>For each 0: flip, size = BFS from it, unflip.</li><li>No 0 at all → n².</li></ol>

```swift
func largestIsland(_ grid: [[Int]]) -> Int {
    var g = grid
    let n = g.count
    func size(_ sr: Int, _ sc: Int) -> Int {  // BFS island size
        var seen: Set = [sr * n + sc], q = [(sr, sc)], head = 0
        while head < q.count {
            let (r, c) = q[head]; head += 1
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                if nr >= 0, nr < n, nc >= 0, nc < n, g[nr][nc] == 1,
                   seen.insert(nr * n + nc).inserted {
                    q.append((nr, nc))
                }
            }
        }
        return q.count
    }
    var best = 0, hasZero = false
    for r in 0..<n {
        for c in 0..<n where g[r][c] == 0 {
            hasZero = true
            g[r][c] = 1; best = max(best, size(r, c)); g[r][c] = 0
        }
    }
    return hasZero ? best : n * n
}
```

<p class="dsa-note">Re-measures the same islands for every 0.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Label islands, then combine around each 0" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> give each island an id starting at 2 (so ids don't clash with 0 and 1) and store area[id]. For each 0, collect the ids of its up to four neighbours in a set and add their areas plus one.</p>

<ol><li>Iterative DFS labels cells with id; area.append(size).</li><li>best = largest island (covers the no-0 case).</li><li>Each 0: 1 + sum of area over distinct neighbour ids.</li></ol>

```swift
func largestIsland(_ grid: [[Int]]) -> Int {
    var g = grid, area = [0, 0]  // area[id]; ids start at 2
    let n = g.count
    for sr in 0..<n {
        for sc in 0..<n where g[sr][sc] == 1 {
            let id = area.count
            g[sr][sc] = id
            var stack = [(sr, sc)], size = 0
            while let p = stack.popLast() {
                size += 1
                for (dr, dc) in dirs {
                    let r = p.0 + dr, c = p.1 + dc
                    if r >= 0, r < n, c >= 0, c < n, g[r][c] == 1 {
                        g[r][c] = id; stack.append((r, c))
                    }
                }
            }
            area.append(size)
        }
    }
    var best = area.max()!  // no 0 → the biggest island
    for r in 0..<n {
        for c in 0..<n where g[r][c] == 0 {
            var ids = Set<Int>()  // an island may touch twice
            for (dr, dc) in dirs {
                let nr = r + dr, nc = c + dc
                if nr >= 0, nr < n, nc >= 0, nc < n, g[nr][nc] > 1 {
                    ids.insert(g[nr][nc])
                }
            }
            best = max(best, 1 + ids.reduce(0) { $0 + area[$1] })
        }
    }
    return best
}
```

<p class="dsa-note">An explicit stack avoids deep recursion on a 500 × 500 grid.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 0], [0, 1]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Grid</th><th>area</th><th>best</th></tr></thead><tbody><tr><td>label</td><td class=mono>2 0 / 0 3</td><td class=mono>[0, 0, 1, 1]</td><td class=mono>1</td></tr><tr><td>0 at (0, 1)</td><td class=mono>neighbours 2, 3</td><td class=mono>1 + 1 + 1</td><td class=mono>3</td></tr><tr class="hit"><td>0 at (1, 0)</td><td class=mono>neighbours 2, 3</td><td class=mono>1 + 1 + 1</td><td class=mono>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Flip and measure</td><td>O(n⁴)</td><td>O(n²)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Label + combine</td><td>O(n²)</td><td>O(n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Change one cell to merge components" → <b>label components with ids and sizes</b>, then evaluate each candidate cell locally.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All 1s → n² · all 0s → 1 · the same island on two sides of a 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/number-of-islands/">#200 Number of Islands</a> · #695 Max Area of Island · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/number-of-islands-ii/">#305 Number of Islands II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>label islands id ≥ 2 with area[id]; each 0 → 1 + Σ area of distinct neighbour ids.</p></div></div>
