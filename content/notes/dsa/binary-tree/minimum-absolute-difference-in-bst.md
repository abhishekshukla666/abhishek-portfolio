---
{
 "title": "Minimum Absolute Difference in BST",
 "lc": 530,
 "difficulty": "Easy",
 "tags": [
  "BST",
  "Inorder",
  "Morris"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Inorder property",
 "weight": 51,
 "technique": "Iterative inorder, or Morris for O(1)",
 "description": "Return the minimum absolute difference between values of any two nodes.",
 "problem": [
  "Return the minimum absolute difference between values of any two nodes.",
  "The same question as #783, so here are the two other ways to walk inorder: with an explicit stack, and with Morris threads in O(1) memory."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁴."
 ],
 "example": "[4,2,6,1,3] → 1\n[1,0,48,null,null,12,49] → 1",
 "exampleNote": "Inorder values are sorted, so check only neighbours.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Minimum Distance Between BST Nodes",
  "url": "/notes/dsa/binary-tree/minimum-distance-between-bst-nodes/"
 },
 "next": {
  "title": "Validate Binary Search Tree",
  "url": "/notes/dsa/binary-tree/validate-binary-search-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Iterative inorder with a stack" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> the stack loop from #94, comparing each popped value with the previous one.</p>

<ol><li>Push lefts; pop; compare with prev; go right.</li></ol>

```swift
func getMinimumDifference(_ root: TreeNode?) -> Int {
    var stack: [TreeNode] = [], cur = root
    var prev: Int? = nil, best = Int.max
    while cur != nil || !stack.isEmpty {
        while let n = cur { stack.append(n); cur = n.left }
        let n = stack.removeLast()
        if let p = prev { best = min(best, n.val - p) }
        prev = n.val
        cur = n.right
    }
    return best
}
```

<p class="dsa-note">No recursion.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Morris inorder" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> threaded inorder (#94, approach 3); "visit" means compare with prev.</p>

<ol><li>Thread, go left; on return remove the thread and visit.</li></ol>

```swift
func getMinimumDifference(_ root: TreeNode?) -> Int {
    var cur = root, prev: Int? = nil, best = Int.max
    func visit(_ v: Int) {
        if let p = prev { best = min(best, v - p) }
        prev = v
    }
    while let n = cur {
        guard let left = n.left else {
            visit(n.val); cur = n.right; continue
        }
        var pred = left
        while let r = pred.right, r !== n { pred = r }
        if pred.right == nil { pred.right = n; cur = left }
        else { pred.right = nil; visit(n.val); cur = n.right }
    }
    return best
}
```

<p class="dsa-note">Restores the tree as it goes.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[4,2,6,1,3]</code> · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>prev</th><th>best</th></tr></thead><tbody><tr><td>1</td><td>—</td><td>∞</td></tr><tr><td>2</td><td>1</td><td>1</td></tr><tr><td>3</td><td>2</td><td>1</td></tr><tr><td>4</td><td>3</td><td>1</td></tr><tr class="hit"><td>6</td><td>4</td><td>1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Stack inorder</td><td>O(n)</td><td>O(h)</td><td>Iterative</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Morris</td><td>O(n)</td><td>O(1)</td><td>No extra memory</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sorted-neighbour question with O(1) memory → <b>Morris inorder</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Two nodes · chain-shaped tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/minimum-distance-between-bst-nodes/">#783 Minimum Distance Between BST Nodes</a> · <a href="/notes/dsa/binary-tree/binary-tree-inorder-traversal/">#94 Inorder Traversal</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>inorder (stack or Morris); best = min(best, val − prev).</p></div></div>
