---
{
 "title": "Binary Tree Inorder Traversal",
 "lc": 94,
 "difficulty": "Easy",
 "tags": [
  "DFS",
  "Stack",
  "Morris"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Traversals",
 "weight": 2,
 "technique": "Left, root, right",
 "description": "Return the node values in inorder: left subtree, then the node, then the right subtree.",
 "problem": [
  "Return the node values in inorder: left subtree, then the node, then the right subtree.",
  "For a binary search tree, inorder visits the values in sorted order. That's why it underlies most BST problems."
 ],
 "constraints": [
  "0 ≤ n ≤ 100.",
  "Follow-up: iteratively."
 ],
 "example": "[1,null,2,3] → [1, 3, 2]\n[] → []\n[1] → [1]",
 "exampleNote": "3 is 2's left child, so it comes before 2.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Binary Tree Preorder Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-preorder-traversal/"
 },
 "next": {
  "title": "Binary Tree Postorder Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-postorder-traversal/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> recurse left, visit, recurse right.</p>

<ol><li>nil → return.</li><li>Left; append; right.</li></ol>

```swift
func inorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = []
    func visit(_ node: TreeNode?) {
        guard let node = node else { return }
        visit(node.left)
        out.append(node.val)  // between the subtrees
        visit(node.right)
    }
    visit(root)
    return out
}
```

<p class="dsa-note">Three lines of real work.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Stack: go left, pop, go right" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> push nodes while walking left. When you can't go further, pop: that's the next node in order. Then do the same for its right subtree.</p>

<ol><li>While cur: push, cur = left.</li><li>Pop → record.</li><li>cur = popped.right.</li></ol>

```swift
func inorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], stack: [TreeNode] = [], cur = root
    while cur != nil || !stack.isEmpty {
        while let node = cur {  // go left as far as possible
            stack.append(node); cur = node.left
        }
        let node = stack.removeLast()
        out.append(node.val)
        cur = node.right
    }
    return out
}
```

<p class="dsa-note">This loop is the basis of BST iterators and k-th smallest.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Morris traversal" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the same threads as Morris preorder, but record a node on the second visit (when the thread is found), which is after its left subtree.</p>

<ol><li>No left → record, go right.</li><li>Thread missing → create it, go left.</li><li>Thread found → remove it, record, go right.</li></ol>

```swift
func inorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], cur = root
    while let node = cur {
        guard let left = node.left else {
            out.append(node.val); cur = node.right; continue
        }
        var pred = left
        while let r = pred.right, r !== node { pred = r }
        if pred.right == nil {
            pred.right = node  // thread back, then go left
            cur = left
        } else {
            pred.right = nil  // left side done
            out.append(node.val)
            cur = node.right
        }
    }
    return out
}
```

<p class="dsa-note">Only the moment of recording differs from preorder.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[2, 1, 3]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Stack</th><th>Output</th></tr></thead><tbody><tr><td>Go left from 2</td><td>2 1</td><td></td></tr><tr><td>Pop 1</td><td>2</td><td>1</td></tr><tr><td>Pop 2, go right</td><td>3</td><td>1 2</td></tr><tr class="hit"><td>Pop 3</td><td></td><td>1 2 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(n)</td><td>O(h)</td><td>Clearest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Stack</td><td>O(n)</td><td>O(h)</td><td>Iterators, k-th</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Morris</td><td>O(n)</td><td>O(1)</td><td>No extra memory</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>BST in sorted order, or "previous / next" in order → <b>inorder</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · single node · skewed trees.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-preorder-traversal/">#144 Preorder</a> · <a href="/notes/dsa/binary-tree/kth-smallest-element-in-a-bst/">#230 Kth Smallest Element in a BST</a> · <a href="/notes/dsa/binary-tree/binary-search-tree-iterator/">#173 Binary Search Tree Iterator</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>while cur || stack: push lefts; pop, record; cur = right.</p></div></div>
