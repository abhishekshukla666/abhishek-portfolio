---
{
 "title": "Matrix",
 "layout": "dsa-chapter",
 "chapterNum": "11",
 "hue": "teal",
 "lead": "A matrix is an array of rows: <code>grid[r][c]</code>, with m rows and n columns. Two families of problems: <b>traversal orders</b> (spiral, diagonal), driven by four boundaries or by direction rules at the walls, and <b>in-place transformations</b> (transpose, rotate, zero, next generation), which reuse the grid itself as scratch space.",
 "subtopics": [
  {
   "name": "Matrix traversal",
   "id": "matrix-traversal",
   "count": 3
  },
  {
   "name": "Matrix transformation",
   "id": "matrix-transformation",
   "count": 5
  }
 ],
 "count": 8,
 "description": "A matrix is an array of rows: grid[r][c], with m rows and n columns. Two families of problems: traversal orders (spiral, diagonal), driven by four boundari",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Matrix traversal" id="matrix-traversal" ids="spiral-matrix,spiral-matrix-ii,diagonal-traverse" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>return or fill cells in a set order: spiral rings, zigzag diagonals.</p></div><div><span class="t-label">Core move</span><p>keep four boundaries and shrink the side you just walked, or move in a direction and turn at a wall. Cells on one anti-diagonal share r + c.</p></div></div>

```swift {title="Template"}
while true {
    for c in left...right { visit(top, c) }
    top += 1
    if top > bottom { break }
    // right col, bottom row, left col
    // likewise, each followed by a check
}
```
{{< /pattern >}}

{{< pattern n="2" name="Matrix transformation" id="matrix-transformation" ids="transpose-matrix,rotate-image,set-matrix-zeroes,game-of-life,candy-crush" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>change the grid in place: transpose, rotate, clear rows and columns, update every cell at once.</p></div><div><span class="t-label">Core move</span><p>build the change from simple steps (transpose + reverse), or keep the old value readable while writing the new one: spare bits, a minus sign, or row 0 / column 0 as flags.</p></div></div>

```swift {title="Template"}
// rotate 90° clockwise
for i in 0..<n { for j in (i + 1)..<n {
    (m[i][j], m[j][i]) = (m[j][i], m[i][j])
} }
for i in 0..<n { m[i].reverse() }
// all-at-once update: next in bit 1
cell |= next << 1  // later: cell >>= 1
```
{{< /pattern >}}
