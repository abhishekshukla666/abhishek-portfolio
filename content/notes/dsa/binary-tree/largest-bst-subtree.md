---
{
 "title": "Largest BST Subtree",
 "lc": 333,
 "difficulty": "Medium",
 "tags": [
  "Bottom-up DFS",
  "Premium"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Navigation and construction",
 "weight": 64,
 "technique": "Return (size, min, max) or nil",
 "description": "Return the size of the largest subtree (a node with all its descendants) that is a valid BST.",
 "problem": [
  "Return the size of the largest subtree (a node with all its descendants) that is a valid BST.",
  "A node's subtree is a BST when both children's subtrees are BSTs and left max &lt; node &lt; right min. Return that summary from each subtree instead of re-validating."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴.",
  "LeetCode Premium problem. Follow-up: O(n)."
 ],
 "example": "[10,5,15,1,8,null,7] → 3\n[4,2,7,2,3,5,null,2,null,null,null,null,null,1] → 2",
 "exampleNote": "First: the subtree 5 → (1, 8).",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Convert Binary Search Tree to Sorted Doubly Linked List",
  "url": "/notes/dsa/binary-tree/convert-binary-search-tree-to-sorted-doubly-linked-list/"
 },
 "next": {
  "title": "My Calendar I",
  "url": "/notes/dsa/binary-tree/my-calendar-i/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Validate and count at every node" time="O(n²)" space="O(h)" >}}
<p><b>Idea.</b> for each node, check whether its subtree is a BST (with bounds); if so, count it.</p>

<ol><li>valid(root) → size; else max of the children's answers.</li></ol>

```swift
func largestBSTSubtree(_ root: TreeNode?) -> Int {
    func valid(_ n: TreeNode?, _ lo: Int, _ hi: Int) -> Bool {
        guard let n = n else { return true }
        return lo < n.val && n.val < hi
            && valid(n.left, lo, n.val) && valid(n.right, n.val, hi)
    }
    func size(_ n: TreeNode?) -> Int {
        n.map { 1 + size($0.left) + size($0.right) } ?? 0
    }
    guard let root = root else { return 0 }
    if valid(root, Int.min, Int.max) { return size(root) }
    return max(largestBSTSubtree(root.left),
               largestBSTSubtree(root.right))
}
```

<p class="dsa-note">Each check walks the whole subtree.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Postorder returning (size, min, max)" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> each call returns its subtree's size, min and max if it's a BST, or nil. Empty trees return size 0 with min = +∞, max = −∞ so any value fits.</p>

<ol><li>l, r = both children (always compute both).</li><li>Both BSTs and l.hi &lt; val &lt; r.lo → BST; update best.</li><li>Else nil.</li></ol>

```swift
func largestBSTSubtree(_ root: TreeNode?) -> Int {
    var best = 0
    // (size, min, max) if the subtree is a BST, else nil
    func dfs(_ n: TreeNode?) -> (size: Int, lo: Int, hi: Int)? {
        guard let n = n else { return (0, Int.max, Int.min) }
        let left = dfs(n.left), right = dfs(n.right)  // both!
        guard let l = left, let r = right,
              l.hi < n.val, n.val < r.lo else { return nil }
        let size = l.size + r.size + 1
        best = max(best, size)
        return (size, min(l.lo, n.val), max(r.hi, n.val))
    }
    _ = dfs(root)
    return best
}
```

<p class="dsa-note">Compute both children before checking, so best is updated everywhere.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[10,5,15,1,8,null,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>Children</th><th>Returns</th></tr></thead><tbody><tr><td>1, 8</td><td>empty</td><td>(1, …) each</td></tr><tr class="hit"><td>5</td><td>1 &lt; 5 &lt; 8</td><td>(3, 1, 8) → best 3</td></tr><tr><td>7</td><td>empty</td><td>(1, 7, 7)</td></tr><tr><td>15</td><td>right min 7 &lt; 15</td><td>nil</td></tr><tr><td>10</td><td>right nil</td><td>nil → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Validate each</td><td>O(n²)</td><td>O(h)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>(size, min, max)</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Largest subtree with a property → return a <b>summary tuple</b> bottom-up (or nil when it fails).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · whole tree is a BST · duplicates (not BST).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/validate-binary-search-tree/">#98 Validate BST</a> · #1373 Maximum Sum BST in Binary Tree</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dfs → (size, lo, hi)?; BST iff both children BST and l.hi &lt; val &lt; r.lo.</p></div></div>
