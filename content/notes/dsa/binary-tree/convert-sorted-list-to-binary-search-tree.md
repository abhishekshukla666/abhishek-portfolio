---
{
 "title": "Convert Sorted List to Binary Search Tree",
 "lc": 109,
 "difficulty": "Medium",
 "tags": [
  "Divide and conquer",
  "Inorder simulation"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Navigation and construction",
 "weight": 60,
 "technique": "Build in inorder, consuming the list",
 "description": "Build a height-balanced BST from a sorted linked list.",
 "problem": [
  "Build a height-balanced BST from a sorted linked list.",
  "Copy to an array and use #108, or notice that an inorder walk visits nodes in list order: build the left subtree first (it consumes the first half of the list), then the root from the current list node, then the right."
 ],
 "constraints": [
  "0 ≤ n ≤ 2 · 10⁴."
 ],
 "example": "-10 → -3 → 0 → 5 → 9\n→ [0,-3,9,-10,null,5]",
 "exampleNote": "Any balanced BST is accepted.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(log n)"
 },
 "prev": {
  "title": "Lowest Common Ancestor of a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/lowest-common-ancestor-of-a-binary-search-tree/"
 },
 "next": {
  "title": "Construct Binary Search Tree from Preorder Traversal",
  "url": "/notes/dsa/binary-tree/construct-binary-search-tree-from-preorder-traversal/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Copy to an array, then #108" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> random access makes the middle easy.</p>

<ol><li>vals = list values.</li><li>build(lo, hi) with the middle as root.</li></ol>

```swift
func sortedListToBST(_ head: ListNode?) -> TreeNode? {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2, root = TreeNode(vals[mid])
        root.left = build(lo, mid - 1)
        root.right = build(mid + 1, hi)
        return root
    }
    return build(0, vals.count - 1)
}
```

<p class="dsa-note">Simple; O(n) extra for the array.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Inorder simulation" time="O(n)" space="O(log n)" >}}
<p><b>Idea.</b> build(lo, hi) creates the subtree for list positions lo…hi in inorder: left part first, then the root takes the current list node and advances it, then the right part.</p>

<ol><li>n = length; cur = head.</li><li>build(lo, hi): left = build(lo, mid − 1).</li><li>root = cur; cur = cur.next; right = build(mid + 1, hi).</li></ol>

```swift
func sortedListToBST(_ head: ListNode?) -> TreeNode? {
    var n = 0, cur = head
    while let x = cur { n += 1; cur = x.next }
    cur = head
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2
        let left = build(lo, mid - 1)  // uses the first half
        let root = TreeNode(cur!.val)
        cur = cur!.next
        root.left = left
        root.right = build(mid + 1, hi)
        return root
    }
    return build(0, n - 1)
}
```

<p class="dsa-note">The list is read exactly once, in order.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>-10 → -3 → 0 → 5 → 9</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call (lo…hi)</th><th>Root takes</th><th>List now at</th></tr></thead><tbody><tr><td>0…1 → 0…−1, then</td><td>−10</td><td>−3</td></tr><tr><td>1…1</td><td>−3</td><td>0</td></tr><tr class="hit"><td>0…4 (root)</td><td>0</td><td>5</td></tr><tr><td>3…4</td><td>5, then 9</td><td>end ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array + #108</td><td>O(n)</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Inorder simulation</td><td>O(n)</td><td>O(log n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Balanced BST from a sorted <b>stream / list</b> → build in inorder, consuming one item per node.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · one node · two nodes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/convert-sorted-array-to-binary-search-tree/">#108 Sorted Array to BST</a> · <a href="/notes/dsa/linked-list/middle-of-the-linked-list/">#876 Middle of the Linked List</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>left = build(lo, mid − 1); root = cur; cur = next; right = build(mid + 1, hi).</p></div></div>
