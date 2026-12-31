---
{
 "title": "Same Tree",
 "lc": 100,
 "difficulty": "Easy",
 "tags": [
  "DFS",
  "Structure"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 5,
 "technique": "Compare in lockstep",
 "description": "Return whether two trees have the same shape and the same values.",
 "problem": [
  "Return whether two trees have the same shape and the same values.",
  "Walk both trees together: at every step the two nodes must both be missing, or both exist with equal values and equal subtrees."
 ],
 "constraints": [
  "0 ≤ n ≤ 100."
 ],
 "example": "[1,2,3], [1,2,3]       → true\n[1,2], [1,null,2]       → false\n[1,2,1], [1,1,2]        → false",
 "exampleNote": "The second pair has the same values in a different shape.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Maximum Depth of Binary Tree",
  "url": "/notes/dsa/binary-tree/maximum-depth-of-binary-tree/"
 },
 "next": {
  "title": "Symmetric Tree",
  "url": "/notes/dsa/binary-tree/symmetric-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Serialise both, compare strings" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> a preorder string with markers for missing children identifies a tree uniquely.</p>

<ol><li>ser(node) = val, ser(left), ser(right); nil → "#".</li><li>Compare.</li></ol>

```swift
func isSameTree(_ p: TreeNode?, _ q: TreeNode?) -> Bool {
    func ser(_ n: TreeNode?) -> String {
        guard let n = n else { return "#" }
        return "\(n.val),\(ser(n.left)),\(ser(n.right))"
    }
    return ser(p) == ser(q)
}
```

<p class="dsa-note">Works, but builds two strings.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Recursive lockstep" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> both nil → true; one nil → false; else equal values and both pairs of subtrees equal.</p>

<ol><li>Handle nils.</li><li>p.val == q.val && same(left) && same(right).</li></ol>

```swift
func isSameTree(_ p: TreeNode?, _ q: TreeNode?) -> Bool {
    guard let p = p, let q = q else { return p == nil && q == nil }
    return p.val == q.val
        && isSameTree(p.left, q.left)
        && isSameTree(p.right, q.right)
}
```

<p class="dsa-note">Stops at the first difference.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2]</code> vs <code>[1,null,2]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pair</th><th>Check</th><th>Result</th></tr></thead><tbody><tr><td>1, 1</td><td>equal values</td><td>go on</td></tr><tr class="hit"><td>left: 2, nil</td><td>one is nil</td><td>false ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Serialise</td><td>O(n)</td><td>O(n)</td><td>Hash / compare later</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Lockstep</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Compare two trees → <b>recurse on pairs</b> of nodes.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Both empty · one empty · equal values, different shape.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/symmetric-tree/">#101 Symmetric Tree</a> · <a href="/notes/dsa/binary-tree/subtree-of-another-tree/">#572 Subtree of Another Tree</a> · #951 Flip Equivalent Binary Trees</p></div><div class="tk hue-green"><span class="num">In one line</span><p>both nil → true; one nil → false; vals equal && same(lefts) && same(rights).</p></div></div>
