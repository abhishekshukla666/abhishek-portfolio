---
{
 "title": "Diagonal Traverse",
 "lc": 498,
 "difficulty": "Medium",
 "tags": [
  "Matrix",
  "Simulation",
  "r + c"
 ],
 "chapter": "Matrix",
 "chapterNum": "11",
 "chapterSlug": "matrix",
 "hue": "teal",
 "subtopic": "Matrix traversal",
 "weight": 3,
 "technique": "Cells on one diagonal share r + c",
 "description": "Return all elements of an m × n matrix in zigzag diagonal order: up-right along the first diagonal, down-left along the next, and so on.",
 "problem": [
  "Return all elements of an <code>m × n</code> matrix in zigzag diagonal order: up-right along the first diagonal, down-left along the next, and so on.",
  "Every cell on one anti-diagonal has the same r + c. Diagonal s = r + c runs up when s is even, down when s is odd."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 10⁴; m · n ≤ 10⁴."
 ],
 "example": "[[1, 2, 3],\n [4, 5, 6],\n [7, 8, 9]]\n→ [1, 2, 4, 7, 5, 3, 6, 8, 9]\n\n[[1, 2], [3, 4]] → [1, 2, 3, 4]",
 "exampleNote": "Diagonals: 1 | 2 4 | 7 5 3 | 6 8 | 9, with every other one reversed.",
 "approachCount": 3,
 "best": {
  "time": "O(m·n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Spiral Matrix II",
  "url": "/notes/dsa/matrix/spiral-matrix-ii/"
 },
 "next": {
  "title": "Transpose Matrix",
  "url": "/notes/dsa/matrix/transpose-matrix/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort cells by diagonal" time="O(mn log mn)" space="O(m·n)" >}}
<p><b>Idea.</b> the order is just a sort: first by s = r + c, then inside a diagonal by row, descending when s is even and ascending when s is odd.</p>

<ol><li>List every (r, c).</li><li>Sort by s, then by row with the direction s decides.</li><li>Map to values.</li></ol>

```swift
func findDiagonalOrder(_ mat: [[Int]]) -> [Int] {
    var cells: [(Int, Int)] = []
    for r in mat.indices {
        for c in mat[0].indices { cells.append((r, c)) }
    }
    cells.sort { a, b in
        let sa = a.0 + a.1, sb = b.0 + b.1
        if sa != sb { return sa < sb }
        return sa % 2 == 0 ? a.0 > b.0 : a.0 < b.0  // up : down
    }
    return cells.map { mat[$0.0][$0.1] }
}
```

<p class="dsa-note">A correct rule, but sorting is far more than the problem needs.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Collect each diagonal, reverse the even ones" time="O(m·n)" space="O(min(m, n)) temp" >}}
<p><b>Idea.</b> for s = 0…m + n − 2, the rows on diagonal s run from max(0, s − n + 1) to min(s, m − 1). Read them top-down and reverse when s is even.</p>

<ol><li>rows = max(0, s − n + 1)…min(s, m − 1).</li><li>diag = mat[r][s − r] for each row.</li><li>Append reversed if s is even.</li></ol>

```swift
func findDiagonalOrder(_ mat: [[Int]]) -> [Int] {
    let m = mat.count, n = mat[0].count
    var out: [Int] = []
    for s in 0..<(m + n - 1) {
        let rows = max(0, s - n + 1)...min(s, m - 1)
        let diag = rows.map { mat[$0][s - $0] }
        out += s % 2 == 0 ? Array(diag.reversed()) : diag
    }
    return out
}
```

<p class="dsa-note">Clear and linear; the temporary diagonal is at most min(m, n) long.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Walk and bounce off the walls" time="O(m·n)" space="O(1) extra" >}}
<p><b>Idea.</b> move one cell at a time. Even s goes up-right; odd s goes down-left. When a step would leave the grid, slide along the wall instead, which starts the next diagonal.</p>

<ol><li>Up-right: on the right wall go down; on the top go right; else (r − 1, c + 1).</li><li>Down-left: on the bottom go right; on the left wall go down; else (r + 1, c − 1).</li></ol>

```swift
func findDiagonalOrder(_ mat: [[Int]]) -> [Int] {
    let m = mat.count, n = mat[0].count
    var r = 0, c = 0, out: [Int] = []
    out.reserveCapacity(m * n)
    for _ in 0..<(m * n) {
        out.append(mat[r][c])
        if (r + c) % 2 == 0 {               // moving up-right
            if c == n - 1 { r += 1 }        // right wall
            else if r == 0 { c += 1 }       // top wall
            else { r -= 1; c += 1 }
        } else {                            // moving down-left
            if r == m - 1 { c += 1 }        // bottom wall
            else if c == 0 { r += 1 }       // left wall
            else { r += 1; c -= 1 }
        }
    }
    return out
}
```

<p class="dsa-note">Check the right wall before the top (and the bottom before the left) so corners turn the right way.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">3 × 3, values 1…9 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>(r, c)</th><th>Value</th><th>r + c</th><th>Next move</th></tr></thead><tbody><tr><td>(0, 0)</td><td class=mono>1</td><td class=mono>0 up</td><td class=mono>top wall → right</td></tr><tr><td>(0, 1)</td><td class=mono>2</td><td class=mono>1 down</td><td class=mono>→ (1, 0)</td></tr><tr><td>(1, 0)</td><td class=mono>4</td><td class=mono>1 down</td><td class=mono>left wall → down</td></tr><tr><td>(2, 0)</td><td class=mono>7</td><td class=mono>2 up</td><td class=mono>→ (1, 1)</td></tr><tr><td>(1, 1)</td><td class=mono>5</td><td class=mono>2 up</td><td class=mono>→ (0, 2)</td></tr><tr class="hit"><td>(0, 2)</td><td class=mono>3</td><td class=mono>2 up</td><td class=mono>right wall → down</td></tr><tr><td>(1, 2)</td><td class=mono>6</td><td class=mono>3 down</td><td class=mono>→ (2, 1)</td></tr><tr><td>(2, 1)</td><td class=mono>8</td><td class=mono>3 down</td><td class=mono>bottom wall → right</td></tr><tr><td>(2, 2)</td><td class=mono>9</td><td class=mono>4</td><td class=mono>done ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort by diagonal</td><td>O(mn log mn)</td><td>O(m·n)</td><td>States the rule</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Collect + reverse</td><td>O(m·n)</td><td>O(min(m, n))</td><td>Clearest linear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Walk + bounce</td><td>O(m·n)</td><td>O(1) extra</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Diagonals → group cells by <b>r + c</b> (anti) or <b>r − c</b> (main).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × n · m × 1 · 1 × 1 · corners (two walls).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1424 Diagonal Traverse II · #1329 Sort the Matrix Diagonally</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Even r + c: up-right; odd: down-left; at a wall slide along it (right / bottom first). O(m·n).</p></div></div>
