---
{
 "title": "Lowest Common Ancestor of a Binary Search Tree",
 "lc": 235,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Walk down"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Navigation and construction",
 "weight": 59,
 "technique": "First node between p and q",
 "description": "Return the lowest common ancestor of p and q in a BST.",
 "problem": [
  "Return the lowest common ancestor of p and q in a BST.",
  "Walk from the root: if both values are smaller, the LCA is to the left; if both are bigger, to the right. The first node where they split (or that equals one of them) is the LCA."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; p ≠ q; both exist."
 ],
 "example": "[6,2,8,0,4,7,9,null,null,3,5]\np = 2, q = 8 → 6\np = 2, q = 4 → 2",
 "exampleNote": "No parent maps or full searches needed.",
 "approachCount": 2,
 "best": {
  "time": "O(h)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Convert Sorted Array to Binary Search Tree",
  "url": "/notes/dsa/binary-tree/convert-sorted-array-to-binary-search-tree/"
 },
 "next": {
  "title": "Convert Sorted List to Binary Search Tree",
  "url": "/notes/dsa/binary-tree/convert-sorted-list-to-binary-search-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion" time="O(h)" space="O(h)" >}}
<p><b>Idea.</b> both smaller → recurse left; both bigger → right; otherwise this node.</p>

<ol><li>Compare with p.val and q.val.</li><li>Split → return root.</li></ol>

```swift
func lowestCommonAncestor(_ root: TreeNode?, _ p: TreeNode?,
                          _ q: TreeNode?) -> TreeNode? {
    guard let root = root, let p = p, let q = q else { return nil }
    if p.val < root.val && q.val < root.val {
        return lowestCommonAncestor(root.left, p, q)
    }
    if p.val > root.val && q.val > root.val {
        return lowestCommonAncestor(root.right, p, q)
    }
    return root  // they split here (or one is root)
}
```

<p class="dsa-note">Same decision as the loop.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Loop" time="O(h)" space="O(1)" >}}
<p><b>Idea.</b> keep stepping toward the side that holds both values.</p>

<ol><li>hi &lt; val → left; lo &gt; val → right; else return.</li></ol>

```swift
func lowestCommonAncestor(_ root: TreeNode?, _ p: TreeNode?,
                          _ q: TreeNode?) -> TreeNode? {
    let lo = min(p!.val, q!.val), hi = max(p!.val, q!.val)
    var cur = root
    while let n = cur {
        if hi < n.val { cur = n.left }  // both smaller
        else if lo > n.val { cur = n.right }  // both bigger
        else { return n }
    }
    return nil
}
```

<p class="dsa-note">Much simpler than #236 thanks to the ordering.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">p = 3, q = 5 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>At</th><th>Compare</th><th>Go</th></tr></thead><tbody><tr><td>6</td><td>both &lt; 6</td><td>left</td></tr><tr><td>2</td><td>both &gt; 2</td><td>right</td></tr><tr class="hit"><td>4</td><td>3 &lt; 4 &lt; 5</td><td>return 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(h)</td><td>O(h)</td><td>Short</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Loop</td><td>O(h)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>LCA in a BST → <b>walk down until p and q are on different sides</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>p ancestor of q · p and q in different subtrees of the root.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/lowest-common-ancestor-of-a-binary-tree/">#236 LCA of a Binary Tree</a> · <a href="/notes/dsa/binary-tree/search-in-a-binary-search-tree/">#700 Search in a BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>both &lt; val → left; both &gt; val → right; else this node.</p></div></div>
