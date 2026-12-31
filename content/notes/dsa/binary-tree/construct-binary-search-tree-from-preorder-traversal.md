---
{
 "title": "Construct Binary Search Tree from Preorder Traversal",
 "lc": 1008,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Bounds",
  "Preorder"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Navigation and construction",
 "weight": 61,
 "technique": "Each subtree has an upper bound",
 "description": "Rebuild a BST from its preorder traversal.",
 "problem": [
  "Rebuild a BST from its preorder traversal.",
  "In preorder, a root is followed by its left subtree (values below it) and then its right subtree. Build recursively: keep taking values while they're below the current bound."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; values distinct."
 ],
 "example": "[8,5,1,7,10,12]\n→ [8,5,10,1,7,null,12]",
 "exampleNote": "After 8: 5, 1, 7 are below 8 (left); 10, 12 go right.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Convert Sorted List to Binary Search Tree",
  "url": "/notes/dsa/binary-tree/convert-sorted-list-to-binary-search-tree/"
 },
 "next": {
  "title": "Balance a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/balance-a-binary-search-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Insert each value" time="O(n²) worst" space="O(h)" >}}
<p><b>Idea.</b> inserting values in preorder into an empty BST reproduces the same tree.</p>

<ol><li>root = first; insert the rest one by one.</li></ol>

```swift
func bstFromPreorder(_ preorder: [Int]) -> TreeNode? {
    func insert(_ n: TreeNode?, _ v: Int) -> TreeNode {
        guard let n = n else { return TreeNode(v) }
        if v < n.val { n.left = insert(n.left, v) }
        else { n.right = insert(n.right, v) }
        return n
    }
    var root: TreeNode? = nil
    for v in preorder { root = insert(root, v) }
    return root
}
```

<p class="dsa-note">A sorted input makes each insert O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One pass with an upper bound" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> build(bound) takes the next value only if it's below bound. The left child's bound is the node's value; the right child keeps the parent's bound.</p>

<ol><li>i = 0; build(Int.max).</li><li>preorder[i] ≥ bound → nil.</li><li>Node; left = build(val); right = build(bound).</li></ol>

```swift
func bstFromPreorder(_ preorder: [Int]) -> TreeNode? {
    var i = 0
    func build(_ bound: Int) -> TreeNode? {  // values < bound
        guard i < preorder.count, preorder[i] < bound else {
            return nil
        }
        let root = TreeNode(preorder[i]); i += 1
        root.left = build(root.val)
        root.right = build(bound)
        return root
    }
    return build(Int.max)
}
```

<p class="dsa-note">Each value is read once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[8,5,1,7,10,12]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Value</th><th>Bound</th><th>Placed as</th></tr></thead><tbody><tr><td>8</td><td>∞</td><td>root</td></tr><tr><td>5</td><td>8</td><td>8.left</td></tr><tr><td>1</td><td>5</td><td>5.left</td></tr><tr><td>7</td><td>8 (5's right)</td><td>5.right</td></tr><tr class="hit"><td>10</td><td>∞ (8's right)</td><td>8.right</td></tr><tr><td>12</td><td>∞</td><td>10.right ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Insert each</td><td>O(n²)</td><td>O(h)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Upper bound</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>BST from preorder → recurse with an <b>upper bound</b>; stop when the next value exceeds it.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Increasing (right chain) · decreasing (left chain) · single value.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/construct-binary-tree-from-preorder-and-inorder-traversal/">#105 Construct from Preorder and Inorder</a> · #449 Serialize and Deserialize BST · <a href="/notes/dsa/binary-tree/maximum-binary-tree/">#654 Maximum Binary Tree</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>build(bound): take next if &lt; bound; left = build(val); right = build(bound).</p></div></div>
