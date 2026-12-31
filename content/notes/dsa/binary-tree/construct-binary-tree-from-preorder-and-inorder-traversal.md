---
{
 "title": "Construct Binary Tree from Preorder and Inorder Traversal",
 "lc": 105,
 "difficulty": "Medium",
 "tags": [
  "Divide and conquer",
  "Hash map"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Construction and serialization",
 "weight": 38,
 "technique": "Preorder gives the root, inorder splits the sides",
 "description": "Rebuild the tree from its preorder and inorder traversals (values distinct).",
 "problem": [
  "Rebuild the tree from its preorder and inorder traversals (values distinct).",
  "preorder[0] is the root. Its position in inorder splits inorder into the left subtree (before) and right subtree (after), and tells you how many preorder values belong to the left."
 ],
 "constraints": [
  "1 ≤ n ≤ 3000; values distinct."
 ],
 "example": "preorder [3,9,20,15,7]\ninorder  [9,3,15,20,7]\n→ [3,9,20,null,null,15,7]",
 "exampleNote": "3 is the root; [9] is left of it in inorder, [15, 20, 7] right.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Boundary of Binary Tree",
  "url": "/notes/dsa/binary-tree/boundary-of-binary-tree/"
 },
 "next": {
  "title": "Construct Binary Tree from Inorder and Postorder Traversal",
  "url": "/notes/dsa/binary-tree/construct-binary-tree-from-inorder-and-postorder-traversal/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion on array slices" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> find the root in inorder with firstIndex; k values go left. Recurse on the matching slices of both arrays.</p>

<ol><li>root = preorder[0]; k = its inorder index.</li><li>left: preorder[1...k], inorder[..&lt;k].</li><li>right: the rest.</li></ol>

```swift
func buildTree(_ preorder: [Int], _ inorder: [Int]) -> TreeNode? {
    guard let rootVal = preorder.first else { return nil }
    let k = inorder.firstIndex(of: rootVal)!  // left size
    let root = TreeNode(rootVal)
    root.left = buildTree(Array(preorder[1..<(k + 1)]),
                          Array(inorder[..<k]))
    root.right = buildTree(Array(preorder[(k + 1)...]),
                           Array(inorder[(k + 1)...]))
    return root
}
```

<p class="dsa-note">Searching and copying slices costs O(n) per call.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Index map + a moving preorder pointer" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> store each value's inorder index. Build recursively over an inorder range, taking roots from preorder in order: the root, then its whole left subtree, then its right.</p>

<ol><li>index[v] = position in inorder.</li><li>build(lo, hi): root = preorder[p]; p += 1.</li><li>Left = build(lo, mid − 1); right = build(mid + 1, hi).</li></ol>

```swift
func buildTree(_ preorder: [Int], _ inorder: [Int]) -> TreeNode? {
    var index: [Int: Int] = [:]
    for (i, v) in inorder.enumerated() { index[v] = i }
    var p = 0  // next root in preorder
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {  // inorder lo...hi
        guard lo <= hi else { return nil }
        let root = TreeNode(preorder[p]); p += 1
        let mid = index[root.val]!
        root.left = build(lo, mid - 1)  // left first: matches preorder
        root.right = build(mid + 1, hi)
        return root
    }
    return build(0, inorder.count - 1)
}
```

<p class="dsa-note">Building left before right is what keeps the preorder pointer in sync.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>p</th><th>Root</th><th>inorder range</th><th>Split at</th></tr></thead><tbody><tr><td>0</td><td>3</td><td>0…4</td><td>1</td></tr><tr><td>1</td><td>9</td><td>0…0</td><td>0 (leaf)</td></tr><tr><td>2</td><td>20</td><td>2…4</td><td>3</td></tr><tr class="hit"><td>3, 4</td><td>15, 7</td><td>leaves</td><td>→ tree ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Slices</td><td>O(n²)</td><td>O(n²)</td><td>Short code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Index map</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rebuild from two traversals → the <b>root comes from pre/post</b>, <b>inorder splits</b> left from right.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · skewed trees · n = 3000 (avoid slices).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/construct-binary-tree-from-inorder-and-postorder-traversal/">#106 Inorder and Postorder</a> · #889 Preorder and Postorder · <a href="/notes/dsa/binary-tree/construct-binary-search-tree-from-preorder-traversal/">#1008 BST from Preorder</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>map inorder indices; build(lo, hi): root = preorder[p++]; left = build(lo, mid − 1); right = build(mid + 1, hi).</p></div></div>
