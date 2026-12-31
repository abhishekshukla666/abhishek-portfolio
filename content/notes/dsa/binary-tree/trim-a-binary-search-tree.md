---
{
 "title": "Trim a Binary Search Tree",
 "lc": 669,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Recursion"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Basic BST operations",
 "weight": 49,
 "technique": "Out-of-range node → replace by its trimmed inner side",
 "description": "Remove every value outside [low, high], keeping the relative structure of what remains. Return the new root.",
 "problem": [
  "Remove every value outside [low, high], keeping the relative structure of what remains. Return the new root.",
  "A node below low is gone along with its left subtree, but its right subtree may still have values in range: return the trimmed right subtree in its place. Mirror for above high."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; values distinct."
 ],
 "example": "[1,0,2], [1, 2] → [1,null,2]\n[3,0,4,null,2,null,null,1], [1, 3]\n→ [3,2,null,1]",
 "exampleNote": "0 is removed; its right subtree (2 → 1) moves up.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Delete Node in a BST",
  "url": "/notes/dsa/binary-tree/delete-node-in-a-bst/"
 },
 "next": {
  "title": "Minimum Distance Between BST Nodes",
  "url": "/notes/dsa/binary-tree/minimum-distance-between-bst-nodes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> too small → trim(right); too big → trim(left); in range → trim both children and keep the node.</p>

<ol><li>nil → nil.</li><li>Out of range → return the trimmed inner side.</li><li>Else fix both children.</li></ol>

```swift
func trimBST(_ root: TreeNode?, _ low: Int,
             _ high: Int) -> TreeNode? {
    guard let root = root else { return nil }
    if root.val < low { return trimBST(root.right, low, high) }
    if root.val > high { return trimBST(root.left, low, high) }
    root.left = trimBST(root.left, low, high)
    root.right = trimBST(root.right, low, high)
    return root
}
```

<p class="dsa-note">Four lines that read like the rule.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Loop: find a valid root, then fix both edges" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> move the root until it's in range. Then walk down the left side: any left child below low is replaced by its right child. Do the mirror on the right side.</p>

<ol><li>Step root right / left until in range.</li><li>Left side: l.val &lt; low → cur.left = l.right; else go down.</li><li>Right side mirrored.</li></ol>

```swift
func trimBST(_ root: TreeNode?, _ low: Int,
             _ high: Int) -> TreeNode? {
    var root = root
    while let r = root, r.val < low || r.val > high {
        root = r.val < low ? r.right : r.left
    }
    guard let top = root else { return nil }
    var cur = top
    while let l = cur.left {  // drop values < low
        if l.val < low { cur.left = l.right } else { cur = l }
    }
    cur = top
    while let r = cur.right {  // drop values > high
        if r.val > high { cur.right = r.left } else { cur = r }
    }
    return top
}
```

<p class="dsa-note">Only the two edges can contain out-of-range nodes once the root is valid.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,0,4,null,2,null,null,1]</code>, [1, 3] · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>Rule</th><th>Returns</th></tr></thead><tbody><tr><td>4</td><td>&gt; 3</td><td>trim(left) = nil</td></tr><tr><td>0</td><td>&lt; 1</td><td>trim(right) = 2 → 1</td></tr><tr class="hit"><td>3</td><td>in range</td><td>3 with left 2 → 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Loop</td><td>O(n)</td><td>O(1)</td><td>No stack</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Remove a value range from a BST → an out-of-range node is <b>replaced by its trimmed inner subtree</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Everything trimmed · nothing trimmed · root out of range.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/range-sum-of-bst/">#938 Range Sum of BST</a> · <a href="/notes/dsa/binary-tree/delete-node-in-a-bst/">#450 Delete Node in a BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>&lt; low → trim(right); &gt; high → trim(left); else trim children.</p></div></div>
