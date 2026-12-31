---
{
 "title": "Balance a Binary Search Tree",
 "lc": 1382,
 "difficulty": "Medium",
 "tags": [
  "Inorder",
  "Divide and conquer"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Navigation and construction",
 "weight": 62,
 "technique": "Inorder, then middle-out rebuild",
 "description": "Return a balanced BST with the same values.",
 "problem": [
  "Return a balanced BST with the same values.",
  "Inorder gives the values sorted; building middle-out from a sorted list gives a balanced tree (#108). The nodes themselves can be reused."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴."
 ],
 "example": "[1,null,2,null,3,null,4]\n→ [2,1,3,null,null,null,4]",
 "exampleNote": "Any balanced answer is accepted.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Construct Binary Search Tree from Preorder Traversal",
  "url": "/notes/dsa/binary-tree/construct-binary-search-tree-from-preorder-traversal/"
 },
 "next": {
  "title": "Convert Binary Search Tree to Sorted Doubly Linked List",
  "url": "/notes/dsa/binary-tree/convert-binary-search-tree-to-sorted-doubly-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Inorder values, build new nodes" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> collect the sorted values and build a fresh balanced tree.</p>

<ol><li>vals = inorder.</li><li>#108 on vals.</li></ol>

```swift
func balanceBST(_ root: TreeNode?) -> TreeNode? {
    var vals: [Int] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); vals.append(n.val); inorder(n.right)
    }
    inorder(root)
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2, n = TreeNode(vals[mid])
        n.left = build(lo, mid - 1); n.right = build(mid + 1, hi)
        return n
    }
    return build(0, vals.count - 1)
}
```

<p class="dsa-note">Allocates n new nodes.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Inorder nodes, relink them" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> collect the nodes themselves in inorder and rewire their children middle-out.</p>

<ol><li>nodes = inorder.</li><li>build: mid node; set its left and right.</li></ol>

```swift
func balanceBST(_ root: TreeNode?) -> TreeNode? {
    var nodes: [TreeNode] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); nodes.append(n); inorder(n.right)
    }
    inorder(root)
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2, n = nodes[mid]
        n.left = build(lo, mid - 1)
        n.right = build(mid + 1, hi)
        return n
    }
    return build(0, nodes.count - 1)
}
```

<p class="dsa-note">No allocation; every child pointer is overwritten.</p><p class="dsa-why"><b>O(1) extra space:</b> the Day–Stout–Warren algorithm rotates the tree into a right chain (a "vine") and then back into a balanced tree with left rotations.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,null,2,null,3,null,4]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Range</th><th>mid node</th><th>Children</th></tr></thead><tbody><tr><td>0…3</td><td>2 (index 1)</td><td>1, and 3…4</td></tr><tr class="hit"><td>2…3</td><td>3</td><td>right 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>New nodes</td><td>O(n)</td><td>O(n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Reuse nodes</td><td>O(n)</td><td>O(n)</td><td>No allocation</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rebalance a BST → <b>inorder + middle-out rebuild</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already balanced · chain · single node.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/convert-sorted-array-to-binary-search-tree/">#108 Sorted Array to BST</a> · <a href="/notes/dsa/binary-tree/balanced-binary-tree/">#110 Balanced Binary Tree</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>inorder nodes; build(lo, hi) with nodes[mid] as root.</p></div></div>
