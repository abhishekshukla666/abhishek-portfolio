---
{
 "title": "Binary Tree Vertical Order Traversal",
 "lc": 314,
 "difficulty": "Medium",
 "tags": [
  "BFS",
  "Columns",
  "Premium"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "BFS and level order",
 "weight": 32,
 "technique": "Column = parent ± 1; BFS gives row order",
 "description": "Return the values column by column from left to right; within a column, top to bottom, and left to right for nodes in the same row and column.",
 "problem": [
  "Return the values column by column from left to right; within a column, top to bottom, and left to right for nodes in the same row and column.",
  "Give the root column 0; a left child is column − 1, a right child column + 1. BFS visits nodes top to bottom and left to right, which is exactly the order wanted inside each column."
 ],
 "constraints": [
  "0 ≤ n ≤ 100.",
  "LeetCode Premium problem (#987 is a variant that sorts ties by value)."
 ],
 "example": "[3,9,20,null,null,15,7]\n→ [[9], [3, 15], [20], [7]]",
 "exampleNote": "3 and 15 share column 0.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Maximum Width of Binary Tree",
  "url": "/notes/dsa/binary-tree/maximum-width-of-binary-tree/"
 },
 "next": {
  "title": "Check Completeness of a Binary Tree",
  "url": "/notes/dsa/binary-tree/check-completeness-of-a-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS collecting (column, row, order), then sort" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> record every node's column, row and visit order, then sort by column, then row, then order.</p>

<ol><li>Preorder records (col, row, count, val).</li><li>Sort; split into columns.</li></ol>

```swift
func verticalOrder(_ root: TreeNode?) -> [[Int]] {
    var cells: [(col: Int, row: Int, order: Int, val: Int)] = []
    func dfs(_ n: TreeNode?, _ r: Int, _ c: Int) {
        guard let n = n else { return }
        cells.append((c, r, cells.count, n.val))
        dfs(n.left, r + 1, c - 1); dfs(n.right, r + 1, c + 1)
    }
    dfs(root, 0, 0)
    cells.sort { ($0.col, $0.row, $0.order)
                 < ($1.col, $1.row, $1.order) }
    var result: [[Int]] = [], lastCol: Int? = nil
    for cell in cells {
        if cell.col != lastCol { result.append([]); lastCol = cell.col }
        result[result.count - 1].append(cell.val)
    }
    return result
}
```

<p class="dsa-note">Preorder visits same-row-same-column nodes left before right, so the order tie-break is correct.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS with columns in a dictionary" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> BFS with (node, column); append each value to its column's list, and track the column range. Columns are contiguous, so read lo…hi at the end.</p>

<ol><li>Queue (node, col).</li><li>columns[col].append(val); update lo, hi.</li><li>Return columns[lo…hi].</li></ol>

```swift
func verticalOrder(_ root: TreeNode?) -> [[Int]] {
    guard let root = root else { return [] }
    var columns: [Int: [Int]] = [:], lo = 0, hi = 0
    var q = [(root, 0)], head = 0
    while head < q.count {
        let (node, c) = q[head]; head += 1
        columns[c, default: []].append(node.val)
        lo = min(lo, c); hi = max(hi, c)
        if let l = node.left { q.append((l, c - 1)) }
        if let r = node.right { q.append((r, c + 1)) }
    }
    return (lo...hi).map { columns[$0]! }
}
```

<p class="dsa-note">No sorting needed: BFS order is already right.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,9,20,null,null,15,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Dequeued (val, col)</th><th>columns</th></tr></thead><tbody><tr><td>(3, 0)</td><td>0: [3]</td></tr><tr><td>(9, −1), (20, 1)</td><td>−1: [9], 1: [20]</td></tr><tr><td>(15, 0), (7, 2)</td><td>0: [3, 15], 2: [7]</td></tr><tr class="hit"><td>Read −1…2</td><td>[[9], [3, 15], [20], [7]] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS + sort</td><td>O(n log n)</td><td>O(n)</td><td>Flexible tie rules</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS + columns</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Group by horizontal position → <b>column = parent ± 1</b>; BFS for top-to-bottom order.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · nodes overlapping in one column and row · single node.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#987 Vertical Order Traversal of a Binary Tree · <a href="/notes/dsa/binary-tree/binary-tree-right-side-view/">#199 Right Side View</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>BFS (node, col); columns[col].append; output columns lo…hi.</p></div></div>
