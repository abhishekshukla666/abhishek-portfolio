---
{
 "title": "Word Search",
 "lc": 79,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Grid DFS"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Partitioning and grid search",
 "weight": 14,
 "technique": "Mark the cell, try 4 directions, unmark",
 "description": "Return whether word can be traced in the grid through horizontally or vertically adjacent cells, using each cell at most once.",
 "problem": [
  "Return whether word can be traced in the grid through horizontally or vertically adjacent cells, using each cell at most once.",
  "From every starting cell, DFS letter by letter. A cell is \"in use\" only while it's on the current path, so mark it before going deeper and unmark it when you return."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 6; 1 ≤ word ≤ 15.",
  "Follow-up: prune for larger boards."
 ],
 "example": "[[A,B,C,E],\n [S,F,C,S],\n [A,D,E,E]]\n\"ABCCED\" → true\n\"SEE\"    → true\n\"ABCB\"   → false",
 "exampleNote": "\"ABCB\" would need to reuse the B.",
 "approachCount": 2,
 "best": {
  "time": "O(m·n · 3ᴸ)",
  "space": "O(L)"
 },
 "prev": {
  "title": "Restore IP Addresses",
  "url": "/notes/dsa/backtracking/restore-ip-addresses/"
 },
 "next": {
  "title": "N-Queens",
  "url": "/notes/dsa/backtracking/n-queens/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS with a visited set" time="O(m·n · 3ᴸ)" space="O(L)" >}}
<p><b>Idea.</b> keep the path's cells in a Set; skip cells already in it.</p>

<ol><li>dfs(r, c, i): out of bounds, used or wrong letter → false.</li><li>Insert; try 4 neighbours; remove.</li></ol>

```swift
func exist(_ board: [[Character]], _ word: String) -> Bool {
    let w = Array(word), m = board.count, n = board[0].count
    var used = Set<Int>()  // r * n + c of the current path
    func dfs(_ r: Int, _ c: Int, _ i: Int) -> Bool {
        if i == w.count { return true }
        guard r >= 0, r < m, c >= 0, c < n,
              board[r][c] == w[i], !used.contains(r * n + c)
        else { return false }
        used.insert(r * n + c)
        defer { used.remove(r * n + c) }  // undo on return
        return dfs(r + 1, c, i + 1) || dfs(r - 1, c, i + 1)
            || dfs(r, c + 1, i + 1) || dfs(r, c - 1, i + 1)
    }
    for r in 0..<m { for c in 0..<n where dfs(r, c, 0) {
        return true
    } }
    return false
}
```

<p class="dsa-note">Hashing every step costs time compared with marking in place.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Mark in place + letter-count pruning" time="O(m·n · 3ᴸ)" space="O(L)" >}}
<p><b>Idea.</b> overwrite the cell with "#" while it's on the path, then restore it. Before searching, fail fast if the board lacks enough of some letter, and search from the rarer end of the word.</p>

<ol><li>Count letters; impossible → false.</li><li>Reverse word if its first letter is more common than its last.</li><li>DFS marking in place.</li></ol>

```swift
func exist(_ board: [[Character]], _ word: String) -> Bool {
    var b = board, w = Array(word)
    let m = b.count, n = b[0].count
    var have: [Character: Int] = [:]
    for row in b { for ch in row { have[ch, default: 0] += 1 } }
    var need: [Character: Int] = [:]
    for ch in w { need[ch, default: 0] += 1 }
    if need.contains(where: { have[$0.key, default: 0] < $0.value }) {
        return false
    }
    if have[w[0]]! > have[w[w.count - 1]]! { w.reverse() }
    func dfs(_ r: Int, _ c: Int, _ i: Int) -> Bool {
        if i == w.count { return true }
        guard r >= 0, r < m, c >= 0, c < n, b[r][c] == w[i]
        else { return false }
        b[r][c] = "#"  // on the path
        let found = dfs(r + 1, c, i + 1) || dfs(r - 1, c, i + 1)
                 || dfs(r, c + 1, i + 1) || dfs(r, c - 1, i + 1)
        b[r][c] = w[i]  // restore
        return found
    }
    for r in 0..<m { for c in 0..<n where dfs(r, c, 0) {
        return true
    } }
    return false
}
```

<p class="dsa-note">The pruning is what makes the follow-up practical.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"SEE" on the example grid · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Cell</th><th>Letter</th><th>Action</th></tr></thead><tbody><tr><td>(1, 3)</td><td>S ✓</td><td>mark #, try neighbours</td></tr><tr><td>(2, 3)</td><td>E ✓</td><td>mark #</td></tr><tr class="hit"><td>(2, 2)</td><td>E ✓</td><td>i == 3 → true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Visited set</td><td>O(mn · 3ᴸ)</td><td>O(L)</td><td>Clear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>In place + pruning</td><td>O(mn · 3ᴸ)</td><td>O(L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Trace a path through a grid without reusing cells → <b>DFS, mark, recurse, unmark</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × 1 board · word longer than m · n · repeated letters.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/word-search-ii/">#212 Word Search II</a> · <a href="/notes/dsa/backtracking/unique-paths-iii/">#980 Unique Paths III</a> · <a href="/notes/dsa/graphs-i-traversal/number-of-islands/">#200 Number of Islands</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dfs: bounds and letter check; mark #; OR of 4 neighbours; restore.</p></div></div>
