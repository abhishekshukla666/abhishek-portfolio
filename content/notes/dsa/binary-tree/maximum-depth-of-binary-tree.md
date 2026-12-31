---
{
 "title": "Maximum Depth of Binary Tree",
 "lc": 104,
 "difficulty": "Easy",
 "tags": [
  "DFS",
  "BFS"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 4,
 "technique": "Pass depth down, or 1 + max(children)",
 "description": "Return the number of nodes on the longest root-to-leaf path.",
 "problem": [
  "Return the number of nodes on the longest root-to-leaf path.",
  "Top-down: carry the current depth and record the deepest leaf. Bottom-up: a node's depth is 1 + the deeper of its children."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴."
 ],
 "example": "[3,9,20,null,null,15,7] → 3\n[1,null,2]              → 2",
 "exampleNote": "Depth counts nodes, not edges.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Binary Tree Postorder Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-postorder-traversal/"
 },
 "next": {
  "title": "Same Tree",
  "url": "/notes/dsa/binary-tree/same-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS, count levels" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> process the tree level by level; the number of levels is the depth.</p>

<ol><li>level = [root].</li><li>Each round: depth += 1; next = all children.</li></ol>

```swift
func maxDepth(_ root: TreeNode?) -> Int {
    var level = root.map { [$0] } ?? [], depth = 0
    while !level.isEmpty {
        depth += 1
        level = level.flatMap { [$0.left, $0.right].compactMap { $0 } }
    }
    return depth
}
```

<p class="dsa-note">Iterative; memory is the widest level.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Top-down: pass the depth" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> each call knows its own depth; leaves (and every node) update the best.</p>

<ol><li>dfs(node, d): best = max(best, d).</li><li>Recurse with d + 1.</li></ol>

```swift
func maxDepth(_ root: TreeNode?) -> Int {
    var best = 0
    func dfs(_ node: TreeNode?, _ depth: Int) {
        guard let node = node else { return }
        best = max(best, depth)
        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)
    }
    dfs(root, 1)
    return best
}
```

<p class="dsa-note">The pattern of this sub-topic: state flows down as parameters.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bottom-up: 1 + max(children)" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> an empty tree has depth 0; otherwise 1 + the deeper subtree.</p>

<ol><li>nil → 0.</li><li>1 + max(left, right).</li></ol>

```swift
func maxDepth(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    return 1 + max(maxDepth(root.left), maxDepth(root.right))
}
```

<p class="dsa-note">The shortest version; the template for Bottom-up DFS.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,9,20,null,null,15,7]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>left, right</th><th>Depth</th></tr></thead><tbody><tr><td>9</td><td>0, 0</td><td>1</td></tr><tr><td>15, 7</td><td>0, 0</td><td>1 each</td></tr><tr><td>20</td><td>1, 1</td><td>2</td></tr><tr class="hit"><td>3</td><td>1, 2</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS levels</td><td>O(n)</td><td>O(width)</td><td>Iterative</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Top-down depth</td><td>O(n)</td><td>O(h)</td><td>State down</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bottom-up</td><td>O(n)</td><td>O(h)</td><td>Shortest</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Depth / height → <b>1 + max(children)</b>, or carry depth down.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty (0) · single node (1) · skewed tree (n).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#111 Minimum Depth of Binary Tree · <a href="/notes/dsa/binary-tree/balanced-binary-tree/">#110 Balanced Binary Tree</a> · <a href="/notes/dsa/binary-tree/diameter-of-binary-tree/">#543 Diameter of Binary Tree</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>nil → 0; 1 + max(maxDepth(left), maxDepth(right)).</p></div></div>
