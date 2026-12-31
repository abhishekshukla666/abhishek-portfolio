---
{
 "title": "Symmetric Tree",
 "lc": 101,
 "difficulty": "Easy",
 "tags": [
  "DFS",
  "Mirror"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 6,
 "technique": "Compare left.left with right.right",
 "description": "Return whether the tree is a mirror image of itself around its centre.",
 "problem": [
  "Return whether the tree is a mirror image of itself around its centre.",
  "Same Tree, but crossed: the left subtree must equal the right subtree mirrored, so outer children are compared with outer, inner with inner."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000.",
  "Follow-up: both recursively and iteratively."
 ],
 "example": "[1,2,2,3,4,4,3]         → true\n[1,2,2,null,3,null,3]   → false",
 "exampleNote": "In the second, both 3s are right children, so they don't mirror.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Same Tree",
  "url": "/notes/dsa/binary-tree/same-tree/"
 },
 "next": {
  "title": "Binary Tree Paths",
  "url": "/notes/dsa/binary-tree/binary-tree-paths/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Queue of mirrored pairs" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> start with (root.left, root.right). Each pair must match; then enqueue (a.left, b.right) and (a.right, b.left).</p>

<ol><li>Pop a pair; both nil → continue; one nil or unequal → false.</li><li>Push the outer and inner pairs.</li></ol>

```swift
func isSymmetric(_ root: TreeNode?) -> Bool {
    var pairs: [(TreeNode?, TreeNode?)] = [(root?.left, root?.right)]
    while let (a, b) = pairs.popLast() {
        if a == nil && b == nil { continue }
        guard let a = a, let b = b, a.val == b.val else { return false }
        pairs.append((a.left, b.right))  // outer pair
        pairs.append((a.right, b.left))  // inner pair
    }
    return true
}
```

<p class="dsa-note">The iterative follow-up.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Recursive mirror check" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> mirror(a, b): both nil → true; one nil → false; else equal values and mirror(a.left, b.right) and mirror(a.right, b.left).</p>

<ol><li>Start with mirror(root.left, root.right).</li></ol>

```swift
func isSymmetric(_ root: TreeNode?) -> Bool {
    func mirror(_ a: TreeNode?, _ b: TreeNode?) -> Bool {
        guard let a = a, let b = b else { return a == nil && b == nil }
        return a.val == b.val
            && mirror(a.left, b.right)  // outer
            && mirror(a.right, b.left)  // inner
    }
    return mirror(root?.left, root?.right)
}
```

<p class="dsa-note">Same Tree with the children crossed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,2,3,4,4,3]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pair</th><th>Values</th><th>Then</th></tr></thead><tbody><tr><td>2, 2</td><td>equal</td><td>outer (3, 3), inner (4, 4)</td></tr><tr><td>3, 3</td><td>equal</td><td>children nil ✓</td></tr><tr class="hit"><td>4, 4</td><td>equal</td><td>children nil → true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Pair queue</td><td>O(n)</td><td>O(width)</td><td>Iterative</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Recursive mirror</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Mirror / symmetry → compare <b>outer with outer, inner with inner</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node (true) · equal values, different shape.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/same-tree/">#100 Same Tree</a> · <a href="/notes/dsa/binary-tree/invert-binary-tree/">#226 Invert Binary Tree</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>mirror(a, b) = vals equal && mirror(a.left, b.right) && mirror(a.right, b.left).</p></div></div>
