---
{
 "title": "Delete Node in a BST",
 "lc": 450,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Successor"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Basic BST operations",
 "weight": 48,
 "technique": "Two children → copy the successor, delete it",
 "description": "Delete the node with value key (if present) and return the root.",
 "problem": [
  "Delete the node with value key (if present) and return the root.",
  "Zero or one child: the child replaces the node. Two children: the inorder successor (smallest in the right subtree) can take its place, since it's bigger than everything on the left and smaller than everything else on the right."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴; values distinct.",
  "Follow-up: O(h)."
 ],
 "example": "[5,3,6,2,4,null,7], key = 3\n→ [5,4,6,2,null,null,7]\nkey = 0 → unchanged",
 "exampleNote": "3's successor 4 moves up.",
 "approachCount": 2,
 "best": {
  "time": "O(h)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Insert into a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/insert-into-a-binary-search-tree/"
 },
 "next": {
  "title": "Trim a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/trim-a-binary-search-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Rebuild from the inorder values" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> list the values without key and build a balanced BST from them.</p>

<ol><li>Inorder values; remove key.</li><li>Build from the middle out.</li></ol>

```swift
func deleteNode(_ root: TreeNode?, _ key: Int) -> TreeNode? {
    var vals: [Int] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); vals.append(n.val); inorder(n.right)
    }
    inorder(root)
    vals.removeAll { $0 == key }
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2, n = TreeNode(vals[mid])
        n.left = build(lo, mid - 1); n.right = build(mid + 1, hi)
        return n
    }
    return build(0, vals.count - 1)
}
```

<p class="dsa-note">Valid output, but rebuilds the whole tree.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Recursive delete with the successor" time="O(h)" space="O(h)" >}}
<p><b>Idea.</b> find key. With one child or none, return the other child. With two, copy the successor's value into the node and delete the successor from the right subtree.</p>

<ol><li>key &lt; val / &gt; val → recurse and reattach.</li><li>No left → return right; no right → return left.</li><li>Successor = leftmost of right; copy; delete it.</li></ol>

```swift
func deleteNode(_ root: TreeNode?, _ key: Int) -> TreeNode? {
    guard let root = root else { return nil }
    if key < root.val {
        root.left = deleteNode(root.left, key); return root
    }
    if key > root.val {
        root.right = deleteNode(root.right, key); return root
    }
    guard let l = root.left else { return root.right }
    guard let r = root.right else { return l }
    var succ = r  // smallest value in the right subtree
    while let s = succ.left { succ = s }
    root.val = succ.val
    root.right = deleteNode(r, succ.val)
    return root
}
```

<p class="dsa-note">The successor has no left child, so its own deletion is the easy case.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">key = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Detail</th></tr></thead><tbody><tr><td>Find 3</td><td>5 → left</td></tr><tr><td>Two children</td><td>successor = 4</td></tr><tr><td>Copy</td><td>node becomes 4</td></tr><tr class="hit"><td>Delete 4 from the right subtree</td><td>leaf → removed ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Rebuild</td><td>O(n)</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Successor swap</td><td>O(h)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Delete from a BST → 0 / 1 child: splice; <b>2 children: replace with the successor</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Key missing · delete the root · leaf · node with one child.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/insert-into-a-binary-search-tree/">#701 Insert into a BST</a> · <a href="/notes/dsa/binary-tree/inorder-successor-in-bst/">#285 Inorder Successor in BST</a> · <a href="/notes/dsa/binary-tree/delete-nodes-and-return-forest/">#1110 Delete Nodes And Return Forest</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>find; no left → right; no right → left; else val = min(right); delete it from right.</p></div></div>
