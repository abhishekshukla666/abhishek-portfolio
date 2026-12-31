---
{
 "title": "Inorder Successor in BST",
 "lc": 285,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Walk down",
  "Premium"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Inorder property",
 "weight": 56,
 "technique": "Smallest value greater than p",
 "description": "Given the root and a node p, return p's inorder successor: the node with the smallest value greater than p.val, or nil.",
 "problem": [
  "Given the root and a node p, return p's inorder successor: the node with the smallest value greater than p.val, or nil.",
  "Walk down from the root: whenever a node is bigger than p, it's a candidate; look left for a smaller one. Otherwise go right."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; values distinct.",
  "LeetCode Premium problem."
 ],
 "example": "[2,1,3], p = 1 → 2\n[5,3,6,2,4,null,null,1], p = 6 → nil",
 "exampleNote": "6 is the largest value, so it has no successor.",
 "approachCount": 2,
 "best": {
  "time": "O(h)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Recover Binary Search Tree",
  "url": "/notes/dsa/binary-tree/recover-binary-search-tree/"
 },
 "next": {
  "title": "Inorder Successor in BST II",
  "url": "/notes/dsa/binary-tree/inorder-successor-in-bst-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Full inorder, take the next node" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> list the nodes in order and return the one after p.</p>

<ol><li>nodes = inorder.</li><li>i = index of p; return nodes[i + 1].</li></ol>

```swift
func inorderSuccessor(_ root: TreeNode?,
                      _ p: TreeNode?) -> TreeNode? {
    var nodes: [TreeNode] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); nodes.append(n); inorder(n.right)
    }
    inorder(root)
    guard let i = nodes.firstIndex(where: { $0 === p }),
          i + 1 < nodes.count else { return nil }
    return nodes[i + 1]
}
```

<p class="dsa-note">Ignores the BST shortcut.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Walk down keeping the best candidate" time="O(h)" space="O(1)" >}}
<p><b>Idea.</b> n.val &gt; p.val → n could be the successor; something smaller but still &gt; p would be in its left subtree. Otherwise the successor must be to the right.</p>

<ol><li>p.val &lt; n.val → succ = n; go left.</li><li>Else go right.</li></ol>

```swift
func inorderSuccessor(_ root: TreeNode?,
                      _ p: TreeNode?) -> TreeNode? {
    var cur = root, succ: TreeNode? = nil
    while let n = cur {
        if p!.val < n.val {
            succ = n  // bigger than p: candidate
            cur = n.left  // try for a smaller one
        } else {
            cur = n.right
        }
    }
    return succ
}
```

<p class="dsa-note">The same walk with the inequality flipped gives the predecessor.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[5,3,6,2,4,null,null,1]</code>, p = 4 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>At</th><th>Compare</th><th>succ</th><th>Go</th></tr></thead><tbody><tr><td>5</td><td>4 &lt; 5</td><td>5</td><td>left</td></tr><tr><td>3</td><td>4 ≥ 3</td><td>5</td><td>right</td></tr><tr class="hit"><td>4</td><td>4 ≥ 4</td><td>5</td><td>right → nil ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Inorder list</td><td>O(n)</td><td>O(n)</td><td>Any tree</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Walk down</td><td>O(h)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Next larger value in a BST → <b>walk down</b>, remembering the last node bigger than p.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>p is the maximum (nil) · p has a right subtree · p is the root.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/inorder-successor-in-bst-ii/">#510 Inorder Successor in BST II</a> · <a href="/notes/dsa/binary-tree/closest-binary-search-tree-value/">#270 Closest BST Value</a> · <a href="/notes/dsa/binary-tree/binary-search-tree-iterator/">#173 BST Iterator</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>if p.val &lt; n.val { succ = n; go left } else go right.</p></div></div>
