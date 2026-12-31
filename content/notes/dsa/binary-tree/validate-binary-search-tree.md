---
{
 "title": "Validate Binary Search Tree",
 "lc": 98,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Bounds",
  "Inorder"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Inorder property",
 "weight": 52,
 "technique": "Each node has an allowed (lo, hi) range",
 "description": "Return whether the tree is a valid BST: every value in a left subtree is smaller than the node, every value in a right subtree is larger.",
 "problem": [
  "Return whether the tree is a valid BST: every value in a left subtree is smaller than the node, every value in a right subtree is larger.",
  "Checking only a node against its children isn't enough: a deep right descendant of a left child must still be smaller than the root. Pass the allowed range down, or check that inorder is strictly increasing."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; values can be Int32.min or Int32.max."
 ],
 "example": "[2,1,3] → true\n[5,1,4,null,null,3,6] → false\n[5,4,6,null,null,3,7] → false",
 "exampleNote": "Third: 3 is under 6 (fine locally) but in 5's right subtree.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Minimum Absolute Difference in BST",
  "url": "/notes/dsa/binary-tree/minimum-absolute-difference-in-bst/"
 },
 "next": {
  "title": "Kth Smallest Element in a BST",
  "url": "/notes/dsa/binary-tree/kth-smallest-element-in-a-bst/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Inorder must be strictly increasing" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> a BST's inorder is sorted; check each value against the previous one.</p>

<ol><li>Inorder; val ≤ prev → false; prev = val.</li></ol>

```swift
func isValidBST(_ root: TreeNode?) -> Bool {
    var prev: Int? = nil
    func inorder(_ n: TreeNode?) -> Bool {
        guard let n = n else { return true }
        guard inorder(n.left) else { return false }
        if let p = prev, n.val <= p { return false }
        prev = n.val
        return inorder(n.right)
    }
    return inorder(root)
}
```

<p class="dsa-note">Stops at the first violation.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Pass the allowed range down" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> the root may be anything. Going left caps the range at the node's value; going right raises the floor to it.</p>

<ol><li>Outside (lo, hi) → false.</li><li>left: (lo, val); right: (val, hi).</li></ol>

```swift
func isValidBST(_ root: TreeNode?) -> Bool {
    func valid(_ n: TreeNode?, _ lo: Int?, _ hi: Int?) -> Bool {
        guard let n = n else { return true }
        if let lo = lo, n.val <= lo { return false }
        if let hi = hi, n.val >= hi { return false }
        return valid(n.left, lo, n.val) && valid(n.right, n.val, hi)
    }
    return valid(root, nil, nil)
}
```

<p class="dsa-note">Optional bounds avoid Int.min / Int.max sentinel edge cases.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[5,4,6,null,null,3,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>Range</th><th>OK?</th></tr></thead><tbody><tr><td>5</td><td>(−∞, ∞)</td><td>yes</td></tr><tr><td>4</td><td>(−∞, 5)</td><td>yes</td></tr><tr><td>6</td><td>(5, ∞)</td><td>yes</td></tr><tr class="hit"><td>3</td><td>(5, 6)</td><td>no → false ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Inorder increasing</td><td>O(n)</td><td>O(h)</td><td>Sorted view</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bounds</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Check a BST → <b>range per node</b> (or strictly increasing inorder), not just parent-child pairs.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicates (invalid) · Int32 extremes · single node.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/recover-binary-search-tree/">#99 Recover BST</a> · <a href="/notes/dsa/binary-tree/largest-bst-subtree/">#333 Largest BST Subtree</a> · <a href="/notes/dsa/binary-tree/minimum-absolute-difference-in-bst/">#530 Minimum Absolute Difference in BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>valid(n, lo, hi): lo &lt; val &lt; hi; left (lo, val), right (val, hi).</p></div></div>
