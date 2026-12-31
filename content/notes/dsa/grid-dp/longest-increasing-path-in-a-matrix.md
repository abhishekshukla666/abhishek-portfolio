---
{
 "title": "Longest Increasing Path in a Matrix",
 "lc": 329,
 "difficulty": "Hard",
 "tags": [
  "DFS + memo",
  "Topological sort"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 12,
 "technique": "f(cell) = 1 + max f(larger neighbour)",
 "description": "Return the length of the longest strictly increasing path in a matrix, moving up, down, left or right.",
 "problem": [
  "Return the length of the longest strictly increasing path in a matrix, moving up, down, left or right.",
  "A strictly increasing path can never revisit a cell, so the \"larger neighbour\" relation forms a DAG. The longest path from a cell is 1 + the longest from its best larger neighbour, which never changes: memoise it. Or peel the DAG in layers from the local minima (Kahn's algorithm); the number of layers is the answer."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 200; 0 ≤ values ≤ 2³¹ − 1."
 ],
 "example": "[[9,9,4],[6,6,8],[2,1,1]] → 4\n[[3,4,5],[3,2,6],[2,2,1]] → 4",
 "exampleNote": "First: 1 → 2 → 6 → 9. Second: 3 → 4 → 5 → 6.",
 "approachCount": 3,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n)"
 },
 "prev": {
  "title": "Dungeon Game",
  "url": "/notes/dsa/grid-dp/dungeon-game/"
 },
 "next": {
  "title": "Cherry Pickup",
  "url": "/notes/dsa/grid-dp/cherry-pickup/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Plain DFS from every cell" time="exponential" space="O(m · n) stack" >}}
<p><b>Idea.</b> explore every increasing path; no state is remembered.</p>

<ol><li>dfs(cell) = 1 + max dfs(larger neighbours).</li><li>Run from every cell.</li></ol>

```swift
func longestIncreasingPath(_ matrix: [[Int]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    func dfs(_ r: Int, _ c: Int) -> Int {
        var best = 1
        for (dr, dc) in dirs {
            let x = r + dr, y = c + dc
            guard x >= 0, x < m, y >= 0, y < n,
                  matrix[x][y] > matrix[r][c] else { continue }
            best = max(best, 1 + dfs(x, y))
        }
        return best
    }
    var ans = 0
    for r in 0..<m { for c in 0..<n { ans = max(ans, dfs(r, c)) } }
    return ans
}
```

<p class="dsa-note">Long increasing snakes make it blow up.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="DFS with memo" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> the answer from a cell doesn't depend on how you got there (strictness rules out cycles), so cache it.</p>

<ol><li>memo[r][c] = 0 means unknown.</li><li>Same DFS, store the result.</li><li>Max over all cells.</li></ol>

```swift
func longestIncreasingPath(_ matrix: [[Int]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    let row = [Int](repeating: 0, count: n)
    var memo = [[Int]](repeating: row, count: m)  // 0 = unknown
    func dfs(_ r: Int, _ c: Int) -> Int {
        if memo[r][c] > 0 { return memo[r][c] }
        var best = 1
        for (dr, dc) in dirs {
            let x = r + dr, y = c + dc
            guard x >= 0, x < m, y >= 0, y < n,
                  matrix[x][y] > matrix[r][c] else { continue }
            best = max(best, 1 + dfs(x, y))
        }
        memo[r][c] = best
        return best
    }
    var ans = 0
    for r in 0..<m { for c in 0..<n { ans = max(ans, dfs(r, c)) } }
    return ans
}
```

<p class="dsa-note">No visited set is needed: the increasing rule prevents loops.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Peel layers from the minima" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> indegree = number of smaller neighbours. Start from cells with none and BFS level by level, releasing a cell when all its smaller neighbours are done. Levels = longest path.</p>

<ol><li>Count smaller neighbours.</li><li>Queue the zeros; each level: decrement larger neighbours.</li><li>Return the number of levels.</li></ol>

```swift
func longestIncreasingPath(_ matrix: [[Int]]) -> Int {
    let m = matrix.count, n = matrix[0].count
    let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    func nbrs(_ r: Int, _ c: Int) -> [(Int, Int)] {
        dirs.map { (r + $0.0, c + $0.1) }
            .filter { $0.0 >= 0 && $0.0 < m && $0.1 >= 0 && $0.1 < n }
    }
    let row = [Int](repeating: 0, count: n)
    var deg = [[Int]](repeating: row, count: m), level: [(Int, Int)] = []
    for r in 0..<m {
        for c in 0..<n {
            deg[r][c] = nbrs(r, c).filter { matrix[$0.0][$0.1] < matrix[r][c] }.count
            if deg[r][c] == 0 { level.append((r, c)) }  // local minimum
        }
    }
    var layers = 0
    while !level.isEmpty {
        layers += 1
        var next: [(Int, Int)] = []
        for (r, c) in level {
            for (x, y) in nbrs(r, c) where matrix[x][y] > matrix[r][c] {
                deg[x][y] -= 1
                if deg[x][y] == 0 { next.append((x, y)) }
            }
        }
        level = next
    }
    return layers
}
```

<p class="dsa-note">Kahn's algorithm on the implicit DAG; no recursion.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[9,9,4],[6,6,8],[2,1,1]] · approach 2 (memo values)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>c0</th><th>c1</th><th>c2</th></tr></thead><tbody><tr><td>0</td><td>1 (9)</td><td>1 (9)</td><td>2 (4 → 8)</td></tr><tr><td>1</td><td>2 (6 → 9)</td><td>2 (6 → 9)</td><td>1 (8)</td></tr><tr class="hit"><td>2</td><td>3 (2 → 6)</td><td>4 (1 → 2) ✓</td><td>2 (1 → 8)</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Plain DFS</td><td>exponential</td><td>O(mn)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>DFS + memo</td><td>O(mn)</td><td>O(mn)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Topological layers</td><td>O(mn)</td><td>O(mn)</td><td>No recursion</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest path where each step must <b>increase</b> → the moves form a DAG: memo DFS or topological layers.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal → 1 · single cell · long snake (deep recursion).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#2328 Number of Increasing Paths in a Grid · #207 Course Schedule · <a href="/notes/dsa/longest-increasing-subsequence/longest-string-chain/">#1048 Longest String Chain</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>f(cell) = 1 + max f(larger neighbour), memoised.</p></div></div>
