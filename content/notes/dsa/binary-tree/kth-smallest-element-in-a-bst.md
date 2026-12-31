---
{
 "title": "Kth Smallest Element in a BST",
 "lc": 230,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Inorder",
  "Early stop"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Inorder property",
 "weight": 53,
 "technique": "Stop the inorder at the k-th pop",
 "description": "Return the k-th smallest value (1-indexed).",
 "problem": [
  "Return the k-th smallest value (1-indexed).",
  "Inorder visits values in increasing order, so the k-th node visited is the answer. An iterative inorder can stop right there."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁴.",
  "Follow-up: frequent inserts / deletes → store subtree sizes."
 ],
 "example": "[3,1,4,null,2], k = 1 → 1\n[5,3,6,2,4,null,null,1], k = 3 → 3",
 "exampleNote": "The early stop makes it O(h + k).",
 "approachCount": 2,
 "best": {
  "time": "O(h + k)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Validate Binary Search Tree",
  "url": "/notes/dsa/binary-tree/validate-binary-search-tree/"
 },
 "next": {
  "title": "Binary Search Tree Iterator",
  "url": "/notes/dsa/binary-tree/binary-search-tree-iterator/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Full inorder, index k − 1" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> list everything in order, then index.</p>

<ol><li>vals = inorder; return vals[k − 1].</li></ol>

```swift
func kthSmallest(_ root: TreeNode?, _ k: Int) -> Int {
    var vals: [Int] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); vals.append(n.val); inorder(n.right)
    }
    inorder(root)
    return vals[k - 1]
}
```

<p class="dsa-note">Visits the whole tree.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Iterative inorder, stop at k" time="O(h + k)" space="O(h)" >}}
<p><b>Idea.</b> the stack loop from #94; count pops and return on the k-th.</p>

<ol><li>Push lefts; pop; k −= 1; k == 0 → return.</li><li>Go right.</li></ol>

```swift
func kthSmallest(_ root: TreeNode?, _ k: Int) -> Int {
    var stack: [TreeNode] = [], cur = root, k = k
    while true {
        while let n = cur { stack.append(n); cur = n.left }
        let n = stack.removeLast()
        k -= 1
        if k == 0 { return n.val }
        cur = n.right
    }
}
```

<p class="dsa-note">For the follow-up, keep each node's subtree size and walk down by counts.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[5,3,6,2,4,null,null,1]</code>, k = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>k after</th></tr></thead><tbody><tr><td>1</td><td>2</td></tr><tr><td>2</td><td>1</td></tr><tr class="hit"><td>3</td><td>0 → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Full inorder</td><td>O(n)</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Early stop</td><td>O(h + k)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>k-th in sorted order in a BST → <b>inorder, stop at k</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 (minimum) · k = n (maximum) · skewed tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-search-tree-iterator/">#173 BST Iterator</a> · <a href="/notes/dsa/binary-tree/binary-tree-inorder-traversal/">#94 Inorder Traversal</a> · <a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>push lefts; pop; if --k == 0 return; cur = right.</p></div></div>
