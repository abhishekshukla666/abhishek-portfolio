---
{
 "title": "Binary Tree Preorder Traversal",
 "lc": 144,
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
 "weight": 1,
 "technique": "Root, left, right",
 "description": "Return the node values in preorder: the node first, then its left subtree, then its right subtree.",
 "problem": [
  "Return the node values in preorder: the node first, then its left subtree, then its right subtree.",
  "Preorder is the order you'd copy a tree in: you need the parent before you can attach its children."
 ],
 "constraints": [
  "0 ≤ n ≤ 100.",
  "Follow-up: iteratively."
 ],
 "example": "[1,null,2,3] → [1, 2, 3]\n[1,2,3,4,5,null,8,null,null,6,7,9]\n→ [1,2,4,5,6,7,3,8,9]",
 "exampleNote": "Trees are written in LeetCode's level order, with null for missing children.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Binary Tree Inorder Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-inorder-traversal/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion" time="O(n)" space="O(h) stack" >}}
<p><b>Idea.</b> visit the node, recurse left, recurse right.</p>

<ol><li>nil → return.</li><li>Append val; go left; go right.</li></ol>

```swift
func preorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = []
    func visit(_ node: TreeNode?) {
        guard let node = node else { return }
        out.append(node.val)  // root first
        visit(node.left)
        visit(node.right)
    }
    visit(root)
    return out
}
```

<p class="dsa-note">h is the height: O(n) for a skewed tree.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Explicit stack" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> pop a node, record it, then push right before left so the left child is popped next.</p>

<ol><li>Push root.</li><li>Pop, append, push right, push left.</li></ol>

```swift
func preorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], stack: [TreeNode] = []
    if let root = root { stack.append(root) }
    while let node = stack.popLast() {
        out.append(node.val)
        if let r = node.right { stack.append(r) }  // right first,
        if let l = node.left { stack.append(l) }   // so left pops first
    }
    return out
}
```

<p class="dsa-note">The simplest iterative traversal.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Morris traversal" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> temporarily point the rightmost node of the left subtree back to the current node (a thread), so you can return without a stack. Record a node the first time you reach it.</p>

<ol><li>No left child → record, go right.</li><li>Find pred = rightmost of left subtree.</li><li>pred.right == nil → record, thread, go left.</li><li>Thread exists → remove it, go right.</li></ol>

```swift
func preorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], cur = root
    while let node = cur {
        guard let left = node.left else {
            out.append(node.val); cur = node.right; continue
        }
        var pred = left  // rightmost node of the left subtree
        while let r = pred.right, r !== node { pred = r }
        if pred.right == nil {  // first visit
            out.append(node.val)
            pred.right = node  // thread back
            cur = left
        } else {  // back again: remove the thread
            pred.right = nil
            cur = node.right
        }
    }
    return out
}
```

<p class="dsa-note">The tree is restored by the time the walk ends.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1, 2, 3]</code> (2 left, 3 right) · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>Output</th><th>Stack after</th></tr></thead><tbody><tr><td>1</td><td>1</td><td>3 2</td></tr><tr><td>2</td><td>1 2</td><td>3</td></tr><tr class="hit"><td>3</td><td>1 2 3 ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(n)</td><td>O(h)</td><td>Clearest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Stack</td><td>O(n)</td><td>O(h)</td><td>Iterative follow-up</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Morris</td><td>O(n)</td><td>O(1)</td><td>No extra memory</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Need a parent before its children (copy, serialise) → <b>preorder</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty tree · single node · a left- or right-only chain.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-inorder-traversal/">#94 Inorder Traversal</a> · <a href="/notes/dsa/binary-tree/binary-tree-postorder-traversal/">#145 Postorder Traversal</a> · #589 N-ary Tree Preorder Traversal</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Stack: pop, record, push right, push left.</p></div></div>
