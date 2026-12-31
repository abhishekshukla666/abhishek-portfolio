---
{
 "title": "Invert Binary Tree",
 "lc": 226,
 "difficulty": "Easy",
 "tags": [
  "DFS",
  "BFS",
  "Swap"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 14,
 "technique": "Swap children at every node",
 "description": "Mirror the tree: swap every node's left and right children. Return the root.",
 "problem": [
  "Mirror the tree: swap every node's left and right children. Return the root.",
  "The mirror of a tree is the root with its mirrored right subtree on the left and mirrored left subtree on the right."
 ],
 "constraints": [
  "0 ≤ n ≤ 100."
 ],
 "example": "[4,2,7,1,3,6,9] → [4,7,2,9,6,3,1]\n[2,1,3] → [2,3,1]",
 "exampleNote": "Every level reads backwards.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Path Sum III",
  "url": "/notes/dsa/binary-tree/path-sum-iii/"
 },
 "next": {
  "title": "Balanced Binary Tree",
  "url": "/notes/dsa/binary-tree/balanced-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS, swap each node's children" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> visit every node in any order and swap its two children.</p>

<ol><li>Queue of nodes.</li><li>Swap; enqueue children.</li></ol>

```swift
func invertTree(_ root: TreeNode?) -> TreeNode? {
    var level = root.map { [$0] } ?? []
    while !level.isEmpty {
        for node in level { (node.left, node.right) = (node.right, node.left) }
        level = level.flatMap { [$0.left, $0.right].compactMap { $0 } }
    }
    return root
}
```

<p class="dsa-note">Order doesn't matter; every node is swapped once.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Recursion" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> invert both subtrees, then attach them swapped.</p>

<ol><li>nil → nil.</li><li>(left, right) = (invert(right), invert(left)).</li></ol>

```swift
func invertTree(_ root: TreeNode?) -> TreeNode? {
    guard let root = root else { return nil }
    (root.left, root.right) = (invertTree(root.right),
                               invertTree(root.left))
    return root
}
```

<p class="dsa-note">Bottom-up: the children are fully inverted before the node uses them.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[2, 1, 3]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>Children before</th><th>After</th></tr></thead><tbody><tr><td>1</td><td>none</td><td>none</td></tr><tr><td>3</td><td>none</td><td>none</td></tr><tr class="hit"><td>2</td><td>1, 3</td><td>3, 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS swap</td><td>O(n)</td><td>O(width)</td><td>Iterative</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Recursion</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Mirror a tree → <b>swap children</b> everywhere.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · single node · skewed.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/symmetric-tree/">#101 Symmetric Tree</a> · <a href="/notes/dsa/binary-tree/same-tree/">#100 Same Tree</a> · #951 Flip Equivalent Binary Trees</p></div><div class="tk hue-green"><span class="num">In one line</span><p>(left, right) = (invert(right), invert(left)).</p></div></div>
