---
{
 "title": "Construct Binary Tree from Inorder and Postorder Traversal",
 "lc": 106,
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
 "weight": 39,
 "technique": "Postorder's last is the root; build right first",
 "description": "Rebuild the tree from its inorder and postorder traversals (values distinct).",
 "problem": [
  "Rebuild the tree from its inorder and postorder traversals (values distinct).",
  "Postorder ends with the root. Reading postorder from the back gives root, right subtree, left subtree, so build the right side first."
 ],
 "constraints": [
  "1 ≤ n ≤ 3000; values distinct."
 ],
 "example": "inorder   [9,3,15,20,7]\npostorder [9,15,7,20,3]\n→ [3,9,20,null,null,15,7]",
 "exampleNote": "3 is last in postorder, so it's the root.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Construct Binary Tree from Preorder and Inorder Traversal",
  "url": "/notes/dsa/binary-tree/construct-binary-tree-from-preorder-and-inorder-traversal/"
 },
 "next": {
  "title": "Maximum Binary Tree",
  "url": "/notes/dsa/binary-tree/maximum-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion on array slices" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> root = postorder.last; k = its inorder index. The first k postorder values are the left subtree, the next ones (before the root) the right.</p>

<ol><li>left: inorder[..&lt;k], postorder[..&lt;k].</li><li>right: inorder[(k + 1)...], postorder[k..&lt;n − 1].</li></ol>

```swift
func buildTree(_ inorder: [Int], _ postorder: [Int]) -> TreeNode? {
    guard let rootVal = postorder.last else { return nil }
    let k = inorder.firstIndex(of: rootVal)!  // left size
    let root = TreeNode(rootVal)
    root.left = buildTree(Array(inorder[..<k]),
                          Array(postorder[..<k]))
    root.right = buildTree(Array(inorder[(k + 1)...]),
                           Array(postorder[k..<(postorder.count - 1)]))
    return root
}
```

<p class="dsa-note">Same slicing cost as #105.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Index map + pointer from the end" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> take roots from the end of postorder; after a root comes its right subtree (reading backwards), so recurse right before left.</p>

<ol><li>p = n − 1.</li><li>root = postorder[p]; p −= 1.</li><li>Right = build(mid + 1, hi) first, then left.</li></ol>

```swift
func buildTree(_ inorder: [Int], _ postorder: [Int]) -> TreeNode? {
    var index: [Int: Int] = [:]
    for (i, v) in inorder.enumerated() { index[v] = i }
    var p = postorder.count - 1  // next root, from the back
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let root = TreeNode(postorder[p]); p -= 1
        let mid = index[root.val]!
        root.right = build(mid + 1, hi)  // right first
        root.left = build(lo, mid - 1)
        return root
    }
    return build(0, inorder.count - 1)
}
```

<p class="dsa-note">The only change from #105 is the direction and the order of the two calls.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>p</th><th>Root</th><th>inorder range</th><th>Builds next</th></tr></thead><tbody><tr><td>4</td><td>3</td><td>0…4</td><td>right 2…4</td></tr><tr><td>3</td><td>20</td><td>2…4</td><td>right 4…4 (7), left 2…2 (15)</td></tr><tr class="hit"><td>0</td><td>9</td><td>0…0</td><td>→ tree ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Slices</td><td>O(n²)</td><td>O(n²)</td><td>Short code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Index map</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Inorder + postorder → roots from the <b>back</b> of postorder, <b>right subtree first</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · left-only / right-only chains.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/construct-binary-tree-from-preorder-and-inorder-traversal/">#105 Preorder and Inorder</a> · #889 Preorder and Postorder</p></div><div class="tk hue-green"><span class="num">In one line</span><p>p from the end; root = post[p--]; right = build(mid + 1, hi); left = build(lo, mid − 1).</p></div></div>
