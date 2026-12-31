---
{
 "title": "Flatten Binary Tree to Linked List",
 "lc": 114,
 "difficulty": "Medium",
 "tags": [
  "DFS",
  "Preorder",
  "In place"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 23,
 "technique": "Right pointers in preorder, lefts nil",
 "description": "Flatten the tree in place into a \"linked list\" that follows preorder, using right pointers as next and setting every left to nil.",
 "problem": [
  "Flatten the tree in place into a \"linked list\" that follows preorder, using right pointers as next and setting every left to nil.",
  "Reverse preorder (right, left, node) visits nodes from the end of the list backwards, so each node can simply point to the previously visited one."
 ],
 "constraints": [
  "0 ≤ n ≤ 2000.",
  "Follow-up: O(1) extra space."
 ],
 "example": "[1,2,5,3,4,null,6]\n→ 1 → 2 → 3 → 4 → 5 → 6",
 "exampleNote": "Everything ends up on the right; all lefts are nil.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Delete Nodes And Return Forest",
  "url": "/notes/dsa/binary-tree/delete-nodes-and-return-forest/"
 },
 "next": {
  "title": "Binary Tree Maximum Path Sum",
  "url": "/notes/dsa/binary-tree/binary-tree-maximum-path-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Preorder into an array, relink" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> list the nodes in preorder, then chain them.</p>

<ol><li>Collect preorder.</li><li>nodes[i].left = nil; nodes[i].right = nodes[i + 1].</li></ol>

```swift
func flatten(_ root: TreeNode?) {
    var nodes: [TreeNode] = []
    func pre(_ n: TreeNode?) {
        guard let n = n else { return }
        nodes.append(n); pre(n.left); pre(n.right)
    }
    pre(root)
    for (i, n) in nodes.enumerated() {
        n.left = nil
        n.right = i + 1 < nodes.count ? nodes[i + 1] : nil
    }
}
```

<p class="dsa-note">Simplest to get right.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Reverse preorder with prev" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> visit right, then left, then the node: the last list node first. Each node points right at prev (the node after it in the list).</p>

<ol><li>dfs(right); dfs(left).</li><li>node.right = prev; node.left = nil; prev = node.</li></ol>

```swift
func flatten(_ root: TreeNode?) {
    var prev: TreeNode? = nil  // next node in the list
    func dfs(_ n: TreeNode?) {
        guard let n = n else { return }
        dfs(n.right)
        dfs(n.left)
        n.right = prev
        n.left = nil
        prev = n
    }
    dfs(root)
}
```

<p class="dsa-note">Children are visited before the node changes their links.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Morris-style splice" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> at each node with a left subtree: the left subtree's rightmost node should come just before node.right. Hook node.right onto it, move the left subtree to the right, and continue down the right.</p>

<ol><li>pred = rightmost of node.left.</li><li>pred.right = node.right.</li><li>node.right = node.left; node.left = nil.</li><li>Move to node.right.</li></ol>

```swift
func flatten(_ root: TreeNode?) {
    var cur = root
    while let node = cur {
        if let left = node.left {
            var pred = left  // last node of the left part
            while let r = pred.right { pred = r }
            pred.right = node.right
            node.right = left
            node.left = nil
        }
        cur = node.right
    }
}
```

<p class="dsa-note">No recursion and no stack.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,5,3,4,null,6]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>At</th><th>pred</th><th>After the splice</th></tr></thead><tbody><tr><td>1</td><td>4</td><td>1 → 2 → (3, 4) … 4 → 5 → 6</td></tr><tr><td>2</td><td>3</td><td>2 → 3 → 4 → 5 → 6</td></tr><tr class="hit"><td>3, 4, 5, 6</td><td>no left</td><td>→ 1 2 3 4 5 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array relink</td><td>O(n)</td><td>O(n)</td><td>Simplest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Reverse preorder</td><td>O(n)</td><td>O(h)</td><td>Elegant</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Splice</td><td>O(n)</td><td>O(1)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rewire a tree in place along a traversal → visit in <b>reverse order</b> with prev, or splice Morris-style.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · already a right chain · left-only chain.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/flatten-a-multilevel-doubly-linked-list/">#430 Flatten a Multilevel Doubly Linked List</a> · <a href="/notes/dsa/binary-tree/convert-binary-search-tree-to-sorted-doubly-linked-list/">#426 Convert BST to Sorted Doubly Linked List</a> · #897 Increasing Order Search Tree</p></div><div class="tk hue-green"><span class="num">In one line</span><p>pred = rightmost(left); pred.right = node.right; node.right = left; node.left = nil.</p></div></div>
