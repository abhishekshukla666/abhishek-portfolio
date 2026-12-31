---
{
 "title": "Maximum Width of Binary Tree",
 "lc": 662,
 "difficulty": "Medium",
 "tags": [
  "BFS",
  "Heap indices"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "BFS and level order",
 "weight": 31,
 "technique": "Index children 2i and 2i + 1",
 "description": "The width of a level is the distance between its leftmost and rightmost nodes, counting the missing positions in between. Return the maximum width.",
 "problem": [
  "The width of a level is the distance between its leftmost and rightmost nodes, counting the missing positions in between. Return the maximum width.",
  "Number positions like a heap: children of position i are 2i and 2i + 1. Width = last − first + 1. Indices double each level, so subtract the level's first index to keep them small."
 ],
 "constraints": [
  "1 ≤ n ≤ 3000; the answer fits in 32 bits.",
  "Raw indices would overflow on a deep tree."
 ],
 "example": "[1,3,2,5,3,null,9]           → 4\n[1,3,2,5,null,null,9,6,null,7] → 7",
 "exampleNote": "First: positions 0 and 3 on the last level.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(width)"
 },
 "prev": {
  "title": "Populating Next Right Pointers in Each Node II",
  "url": "/notes/dsa/binary-tree/populating-next-right-pointers-in-each-node-ii/"
 },
 "next": {
  "title": "Binary Tree Vertical Order Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-vertical-order-traversal/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS with per-depth first index" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> the first node DFS meets at each depth is the leftmost. Store its index; every node's width candidate is its index − first + 1, and its children use that relative index.</p>

<ol><li>d == first.count → first.append(i).</li><li>j = i − first[d]; best = max(best, j + 1).</li><li>Children: 2j and 2j + 1.</li></ol>

```swift
func widthOfBinaryTree(_ root: TreeNode?) -> Int {
    var first: [Int] = [], best = 0  // leftmost index per depth
    func dfs(_ n: TreeNode?, _ d: Int, _ i: Int) {
        guard let n = n else { return }
        if d == first.count { first.append(i) }
        let j = i - first[d]  // position from the left edge
        best = max(best, j + 1)
        dfs(n.left, d + 1, 2 * j)
        dfs(n.right, d + 1, 2 * j + 1)
    }
    dfs(root, 0, 0)
    return best
}
```

<p class="dsa-note">Re-basing at every level stops the overflow.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS with (node, index)" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> each level is a list of (node, index). Its width is last − first + 1. Children's indices are computed from index − first.</p>

<ol><li>best = max(best, last.i − first + 1).</li><li>j = i − first; children 2j, 2j + 1.</li></ol>

```swift
func widthOfBinaryTree(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    var level = [(root, 0)], best = 0
    while !level.isEmpty {
        let first = level[0].1
        best = max(best, level.last!.1 - first + 1)
        var next: [(TreeNode, Int)] = []
        for (node, i) in level {
            let j = i - first  // keep indices small
            if let l = node.left { next.append((l, 2 * j)) }
            if let r = node.right { next.append((r, 2 * j + 1)) }
        }
        level = next
    }
    return best
}
```

<p class="dsa-note">Same re-basing, level by level.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,3,2,5,3,null,9]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Level</th><th>(value, index)</th><th>Width</th></tr></thead><tbody><tr><td>0</td><td>(1, 0)</td><td>1</td></tr><tr><td>1</td><td>(3, 0) (2, 1)</td><td>2</td></tr><tr class="hit"><td>2</td><td>(5, 0) (3, 1) (9, 3)</td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS first index</td><td>O(n)</td><td>O(h)</td><td>Recursive</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS indices</td><td>O(n)</td><td>O(width)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Positions within a level, counting gaps → <b>heap indices</b> 2i / 2i + 1, re-based per level.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · one child per level (width 1) · very deep, sparse tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/check-completeness-of-a-binary-tree/">#958 Check Completeness of a Binary Tree</a> · <a href="/notes/dsa/binary-tree/binary-tree-level-order-traversal/">#102 Level Order Traversal</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>j = i − first of level; children 2j, 2j + 1; width = last − first + 1.</p></div></div>
