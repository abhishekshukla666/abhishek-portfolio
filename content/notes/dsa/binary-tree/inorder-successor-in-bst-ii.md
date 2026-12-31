---
{
 "title": "Inorder Successor in BST II",
 "lc": 510,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Parent pointers",
  "Premium"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Inorder property",
 "weight": 57,
 "technique": "Right subtree's leftmost, or climb up from a left child",
 "description": "Nodes have a parent pointer and you get only the node (no root). Return its inorder successor.",
 "problem": [
  "Nodes have a parent pointer and you get only the node (no root). Return its inorder successor.",
  "Two cases. With a right subtree, the successor is that subtree's leftmost node. Without one, climb until you come up from a left child: that parent is next."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; values distinct.",
  "LeetCode Premium problem."
 ],
 "example": "[2,1,3], node = 1 → 2\n[5,3,6,2,4,null,null,1], node = 4 → 5",
 "exampleNote": "4 has no right child; climbing from 4 → 3 (a right child) → 5 (from the left).",
 "approachCount": 2,
 "best": {
  "time": "O(h)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Inorder Successor in BST",
  "url": "/notes/dsa/binary-tree/inorder-successor-in-bst/"
 },
 "next": {
  "title": "Convert Sorted Array to Binary Search Tree",
  "url": "/notes/dsa/binary-tree/convert-sorted-array-to-binary-search-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Climb to the root, inorder everything" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> find the root through parents, list the inorder, return the next node.</p>

<ol><li>root = climb.</li><li>Inorder; index of node; next.</li></ol>

```swift
func inorderSuccessor(_ node: Node?) -> Node? {
    var root = node!
    while let p = root.parent { root = p }
    var order: [Node] = []
    func inorder(_ n: Node?) {
        guard let n = n else { return }
        inorder(n.left); order.append(n); inorder(n.right)
    }
    inorder(root)
    let i = order.firstIndex { $0 === node }!
    return i + 1 < order.count ? order[i + 1] : nil
}
```

<p class="dsa-note">Throws away the parent pointers' advantage.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two cases with parent pointers" time="O(h)" space="O(1)" >}}
<p><b>Idea.</b> right subtree → its leftmost. No right subtree → move up while you're a right child; the first parent you reach from a left child is the successor (nil at the root).</p>

<ol><li>node.right → go left as far as possible.</li><li>Else climb while cur is its parent's right child.</li><li>Return cur.parent.</li></ol>

```swift
func inorderSuccessor(_ node: Node?) -> Node? {
    guard let node = node else { return nil }
    if var cur = node.right {  // leftmost of the right subtree
        while let l = cur.left { cur = l }
        return cur
    }
    var cur = node  // climb until coming up from a left child
    while let p = cur.parent, p.right === cur { cur = p }
    return cur.parent
}
```

<p class="dsa-note">Never looks at nodes outside the path.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">node = 4 in <code>[5,3,6,2,4,null,null,1]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Detail</th></tr></thead><tbody><tr><td>Right subtree?</td><td>no</td></tr><tr><td>4 is 3's right child</td><td>climb to 3</td></tr><tr class="hit"><td>3 is 5's left child</td><td>stop → 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Inorder all</td><td>O(n)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two cases</td><td>O(h)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Successor with parent pointers → <b>leftmost of right subtree</b>, or climb to the first left-child ancestor.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>The maximum (nil) · the root · a leaf that's a left child.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/inorder-successor-in-bst/">#285 Inorder Successor in BST</a> · <a href="/notes/dsa/binary-tree/binary-search-tree-iterator/">#173 BST Iterator</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>right? leftmost(right) : climb while cur is a right child; return parent.</p></div></div>
