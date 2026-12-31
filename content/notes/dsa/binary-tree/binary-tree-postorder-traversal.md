---
{
 "title": "Binary Tree Postorder Traversal",
 "lc": 145,
 "difficulty": "Easy",
 "tags": [
  "DFS",
  "Stack"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Traversals",
 "weight": 3,
 "technique": "Left, right, root",
 "description": "Return the node values in postorder: left subtree, right subtree, then the node.",
 "problem": [
  "Return the node values in postorder: left subtree, right subtree, then the node.",
  "Postorder is the order you'd delete a tree in, or compute anything a node needs from both children first (heights, sizes, sums)."
 ],
 "constraints": [
  "0 ≤ n ≤ 100.",
  "Follow-up: iteratively."
 ],
 "example": "[1,null,2,3] → [3, 2, 1]\n[1,2,3,4,5,null,8,null,null,6,7,9]\n→ [4,6,7,5,2,9,8,3,1]",
 "exampleNote": "The root always comes last.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Binary Tree Inorder Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-inorder-traversal/"
 },
 "next": {
  "title": "Maximum Depth of Binary Tree",
  "url": "/notes/dsa/binary-tree/maximum-depth-of-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> recurse left, recurse right, then visit.</p>

<ol><li>Left; right; append.</li></ol>

```swift
func postorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = []
    func visit(_ node: TreeNode?) {
        guard let node = node else { return }
        visit(node.left)
        visit(node.right)
        out.append(node.val)  // after both children
    }
    visit(root)
    return out
}
```

<p class="dsa-note">The shape of every bottom-up tree computation.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Reverse of root-right-left" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> a preorder that goes right before left yields root, right, left. Reversed, that's left, right, root.</p>

<ol><li>Stack preorder pushing left then right.</li><li>Reverse the output.</li></ol>

```swift
func postorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], stack: [TreeNode] = []
    if let root = root { stack.append(root) }
    while let node = stack.popLast() {
        out.append(node.val)  // root, right, left
        if let l = node.left { stack.append(l) }
        if let r = node.right { stack.append(r) }
    }
    return out.reversed()  // left, right, root
}
```

<p class="dsa-note">Easy trick; the output is built backwards.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One stack + last visited" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> walk left as in inorder. Look at the top: if it has a right child you haven't finished, go there; otherwise the top is done, so record and pop it.</p>

<ol><li>Push lefts.</li><li>top.right exists and isn't last → cur = right.</li><li>Else record top; last = pop.</li></ol>

```swift
func postorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], stack: [TreeNode] = [], cur = root
    var last: TreeNode? = nil  // most recently finished node
    while cur != nil || !stack.isEmpty {
        while let node = cur { stack.append(node); cur = node.left }
        let top = stack.last!
        if let r = top.right, r !== last {
            cur = r  // right subtree not done yet
        } else {
            out.append(top.val)
            last = stack.removeLast()
        }
    }
    return out
}
```

<p class="dsa-note">A true streaming postorder: values come out in final order.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1, 2, 3]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Top</th><th>Right done?</th><th>Action</th><th>Output</th></tr></thead><tbody><tr><td>2</td><td>no right</td><td>record</td><td>2</td></tr><tr><td>1</td><td>3 not done</td><td>go to 3</td><td></td></tr><tr><td>3</td><td>no right</td><td>record</td><td>2 3</td></tr><tr class="hit"><td>1</td><td>3 == last</td><td>record</td><td>2 3 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(n)</td><td>O(h)</td><td>Clearest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Reversed trick</td><td>O(n)</td><td>O(n)</td><td>Quick iterative</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack + last</td><td>O(n)</td><td>O(h)</td><td>True postorder</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A node needs results from <b>both children first</b> → postorder.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · single node · right-only chain.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-preorder-traversal/">#144 Preorder</a> · <a href="/notes/dsa/binary-tree/binary-tree-inorder-traversal/">#94 Inorder</a> · <a href="/notes/dsa/binary-tree/diameter-of-binary-tree/">#543 Diameter of Binary Tree</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Push lefts; if top.right unfinished go right, else record and pop (last = it).</p></div></div>
