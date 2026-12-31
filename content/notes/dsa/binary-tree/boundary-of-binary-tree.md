---
{
 "title": "Boundary of Binary Tree",
 "lc": 545,
 "difficulty": "Medium",
 "tags": [
  "DFS",
  "Three parts",
  "Premium"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Paths, views and LCA",
 "weight": 37,
 "technique": "Root + left edge + leaves + reversed right edge",
 "description": "Return the boundary anticlockwise: the root, the left boundary (top-down, without leaves), all leaves left to right, then the right boundary bottom-up (wit",
 "problem": [
  "Return the boundary anticlockwise: the root, the left boundary (top-down, without leaves), all leaves left to right, then the right boundary bottom-up (without leaves).",
  "The left boundary follows left children, or the right child when there's no left. The right boundary mirrors that. Leaves come from any DFS."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴.",
  "LeetCode Premium problem."
 ],
 "example": "[1,null,2,3,4] → [1, 3, 4, 2]\n[1,2,3,4,5,6,null,null,null,7,8,9,10]\n→ [1,2,4,7,8,9,10,6,3]",
 "exampleNote": "In the first, the root has no left child, so the left boundary is empty.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Step-By-Step Directions From a Binary Tree Node to Another",
  "url": "/notes/dsa/binary-tree/step-by-step-directions-from-a-binary-tree-node-to-another/"
 },
 "next": {
  "title": "Construct Binary Tree from Preorder and Inorder Traversal",
  "url": "/notes/dsa/binary-tree/construct-binary-tree-from-preorder-and-inorder-traversal/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Three separate walks" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> walk down the left edge, collect leaves with DFS, walk down the right edge and reverse it.</p>

<ol><li>Left edge: cur = left ?? right, stop at a leaf.</li><li>Leaves: DFS.</li><li>Right edge: cur = right ?? left; reverse.</li></ol>

```swift
func boundaryOfBinaryTree(_ root: TreeNode?) -> [Int] {
    guard let root = root else { return [] }
    func isLeaf(_ n: TreeNode) -> Bool {
        n.left == nil && n.right == nil
    }
    if isLeaf(root) { return [root.val] }
    var result = [root.val], cur = root.left
    while let n = cur, !isLeaf(n) {  // left edge
        result.append(n.val); cur = n.left ?? n.right
    }
    func leaves(_ n: TreeNode?) {
        guard let n = n else { return }
        if isLeaf(n) { result.append(n.val); return }
        leaves(n.left); leaves(n.right)
    }
    leaves(root)
    var right: [Int] = []
    cur = root.right
    while let n = cur, !isLeaf(n) {  // right edge
        right.append(n.val); cur = n.right ?? n.left
    }
    return result + right.reversed()
}
```

<p class="dsa-note">Each part is simple on its own.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One DFS with edge flags" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> pass isLeft / isRight down. A left-edge node's left child stays on the edge; its right child only if there's no left child. Mirror for the right edge. Leaves go to their own list.</p>

<ol><li>Leaf → leaves.</li><li>isLeft → left; isRight → right.</li><li>Children inherit the flags by the rule above.</li></ol>

```swift
func boundaryOfBinaryTree(_ root: TreeNode?) -> [Int] {
    guard let root = root else { return [] }
    if root.left == nil && root.right == nil { return [root.val] }
    var left: [Int] = [], leaves: [Int] = [], right: [Int] = []
    func dfs(_ n: TreeNode?, _ isLeft: Bool, _ isRight: Bool) {
        guard let n = n else { return }
        if n.left == nil && n.right == nil {
            leaves.append(n.val); return
        }
        if isLeft { left.append(n.val) }
        else if isRight { right.append(n.val) }
        dfs(n.left, isLeft, isRight && n.right == nil)
        dfs(n.right, isLeft && n.left == nil, isRight)
    }
    dfs(root.left, true, false)
    dfs(root.right, false, true)
    return [root.val] + left + leaves + right.reversed()
}
```

<p class="dsa-note">Single pass; the three lists are joined at the end.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,null,2,3,4]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>Flags</th><th>Goes to</th></tr></thead><tbody><tr><td>1</td><td>root</td><td>result</td></tr><tr><td>2</td><td>isRight</td><td>right</td></tr><tr><td>3</td><td>(inherits nothing)</td><td>leaves</td></tr><tr><td>4</td><td>isRight</td><td>leaves</td></tr><tr class="hit"><td>Join</td><td></td><td>[1] + [] + [3, 4] + [2] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Three walks</td><td>O(n)</td><td>O(h)</td><td>Clearest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One DFS + flags</td><td>O(n)</td><td>O(h)</td><td>Single pass</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Outline of a tree → <b>left edge + leaves + reversed right edge</b>, avoiding duplicates.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · missing left or right subtree · a leaf on the edge (count once).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-right-side-view/">#199 Right Side View</a> · <a href="/notes/dsa/binary-tree/binary-tree-paths/">#257 Binary Tree Paths</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>[root] + left edge (no leaves) + leaves + reversed right edge (no leaves).</p></div></div>
