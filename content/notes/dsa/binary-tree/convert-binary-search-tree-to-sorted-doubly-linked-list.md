---
{
 "title": "Convert Binary Search Tree to Sorted Doubly Linked List",
 "lc": 426,
 "difficulty": "Medium",
 "tags": [
  "Inorder",
  "In place",
  "Premium"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Navigation and construction",
 "weight": 63,
 "technique": "Inorder with prev; close the circle",
 "description": "Convert the BST in place into a sorted circular doubly linked list: left = previous, right = next, and the first and last nodes linked to each other. Retur",
 "problem": [
  "Convert the BST in place into a sorted circular doubly linked list: left = previous, right = next, and the first and last nodes linked to each other. Return the smallest node.",
  "Inorder visits nodes in sorted order; link each node to the one visited just before it. At the end, connect the last back to the first."
 ],
 "constraints": [
  "0 ≤ n ≤ 2000; values distinct.",
  "LeetCode Premium problem."
 ],
 "example": "[4,2,5,1,3]\n→ 1 ⇄ 2 ⇄ 3 ⇄ 4 ⇄ 5 ⇄ (back to 1)",
 "exampleNote": "Return the node holding 1.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Balance a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/balance-a-binary-search-tree/"
 },
 "next": {
  "title": "Largest BST Subtree",
  "url": "/notes/dsa/binary-tree/largest-bst-subtree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Collect nodes, link in order" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> list the nodes in inorder, then link each to its neighbours, wrapping at both ends.</p>

<ol><li>nodes = inorder.</li><li>nodes[i].right = nodes[(i + 1) % n]; left mirrors.</li></ol>

```swift
func treeToDoublyList(_ root: Node?) -> Node? {
    var nodes: [Node] = []
    func inorder(_ n: Node?) {
        guard let n = n else { return }
        inorder(n.left); nodes.append(n); inorder(n.right)
    }
    inorder(root)
    let n = nodes.count
    for (i, node) in nodes.enumerated() {
        node.right = nodes[(i + 1) % n]
        node.left = nodes[(i + n - 1) % n]
    }
    return nodes.first
}
```

<p class="dsa-note">Clear; O(n) extra.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Inorder with first and prev" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> visiting a node: if there's a prev, link prev ⇄ node; else this is the first node. Finally link last ⇄ first.</p>

<ol><li>Inorder.</li><li>prev.right = n; n.left = prev (or first = n).</li><li>first.left = prev; prev.right = first.</li></ol>

```swift
func treeToDoublyList(_ root: Node?) -> Node? {
    var first: Node? = nil, prev: Node? = nil
    func inorder(_ n: Node?) {
        guard let n = n else { return }
        inorder(n.left)
        if let p = prev { p.right = n; n.left = p }
        else { first = n }  // the smallest node
        prev = n
        inorder(n.right)
    }
    inorder(root)
    first?.left = prev  // close the circle
    prev?.right = first
    return first
}
```

<p class="dsa-note">Safe because a node's left subtree is finished before its left pointer is changed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[4,2,5,1,3]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Visit</th><th>Link</th><th>prev</th></tr></thead><tbody><tr><td>1</td><td>first = 1</td><td>1</td></tr><tr><td>2</td><td>1 ⇄ 2</td><td>2</td></tr><tr><td>3, 4, 5</td><td>2 ⇄ 3 ⇄ 4 ⇄ 5</td><td>5</td></tr><tr class="hit"><td>End</td><td>5 ⇄ 1 ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array</td><td>O(n)</td><td>O(n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>first + prev</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Thread a BST into sorted order in place → <b>inorder with prev</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty (nil) · single node (points to itself) · skewed tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/flatten-binary-tree-to-linked-list/">#114 Flatten Binary Tree to Linked List</a> · #897 Increasing Order Search Tree</p></div><div class="tk hue-green"><span class="num">In one line</span><p>inorder: prev ⇄ n (or first = n); prev = n; finally first ⇄ prev.</p></div></div>
