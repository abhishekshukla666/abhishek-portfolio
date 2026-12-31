---
{
 "title": "Recover Binary Search Tree",
 "lc": 99,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Inorder",
  "prev"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Inorder property",
 "weight": 55,
 "technique": "Find the two inorder drops",
 "description": "Exactly two nodes of a BST had their values swapped. Fix the tree without changing its structure.",
 "problem": [
  "Exactly two nodes of a BST had their values swapped. Fix the tree without changing its structure.",
  "Inorder should be sorted. A swap creates one or two \"drops\" (prev &gt; current): the first swapped node is prev at the first drop, the second is current at the last drop."
 ],
 "constraints": [
  "2 ≤ n ≤ 1000.",
  "Follow-up: O(1) space (Morris)."
 ],
 "example": "[1,3,null,null,2] → [3,1,null,null,2]\n[3,1,4,null,null,2] → [2,1,4,null,null,3]",
 "exampleNote": "Adjacent swaps give one drop; others give two.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Binary Search Tree Iterator",
  "url": "/notes/dsa/binary-tree/binary-search-tree-iterator/"
 },
 "next": {
  "title": "Inorder Successor in BST",
  "url": "/notes/dsa/binary-tree/inorder-successor-in-bst/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort the inorder values, write them back" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> collect the nodes in inorder, sort their values, and assign them back in order.</p>

<ol><li>nodes = inorder.</li><li>Assign sorted values.</li></ol>

```swift
func recoverTree(_ root: TreeNode?) {
    var nodes: [TreeNode] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); nodes.append(n); inorder(n.right)
    }
    inorder(root)
    let sorted = nodes.map { $0.val }.sorted()
    for (n, v) in zip(nodes, sorted) { n.val = v }
}
```

<p class="dsa-note">Correct, but heavier than needed.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Inorder with prev: first and last drop" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> at each drop, the first time record first = prev; every time record second = current. Swap their values at the end.</p>

<ol><li>prev.val &gt; n.val → drop.</li><li>first = prev (once); second = n.</li><li>Swap values.</li></ol>

```swift
func recoverTree(_ root: TreeNode?) {
    var first: TreeNode? = nil, second: TreeNode? = nil
    var prev: TreeNode? = nil
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left)
        if let p = prev, p.val > n.val {  // order broken here
            if first == nil { first = p }
            second = n
        }
        prev = n
        inorder(n.right)
    }
    inorder(root)
    (first!.val, second!.val) = (second!.val, first!.val)
}
```

<p class="dsa-note">With Morris inorder the same logic runs in O(1) space.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,1,4,null,null,2]</code> (inorder 1 3 2 4) · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>prev → n</th><th>Drop?</th><th>first, second</th></tr></thead><tbody><tr><td>1 → 3</td><td>no</td><td></td></tr><tr><td>3 → 2</td><td>yes</td><td>3, 2</td></tr><tr class="hit"><td>2 → 4</td><td>no</td><td>→ swap 3 and 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort values</td><td>O(n log n)</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two drops</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Two elements swapped in a sorted sequence → <b>first drop's left, last drop's right</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Adjacent swap (one drop) · swap involving the root · n = 2.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/validate-binary-search-tree/">#98 Validate BST</a> · <a href="/notes/dsa/binary-tree/minimum-distance-between-bst-nodes/">#783 Minimum Distance Between BST Nodes</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>inorder with prev; at a drop: first = first ?? prev, second = cur; swap values.</p></div></div>
