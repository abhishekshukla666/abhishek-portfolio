---
{
 "title": "Range Sum of BST",
 "lc": 938,
 "difficulty": "Easy",
 "tags": [
  "BST",
  "Pruned DFS"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Basic BST operations",
 "weight": 45,
 "technique": "Skip subtrees that can't be in range",
 "description": "Return the sum of values in [low, high].",
 "problem": [
  "Return the sum of values in [low, high].",
  "If a node is below low, its whole left subtree is too; if it's above high, so is its right subtree. Skip those."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 · 10⁴; values distinct."
 ],
 "example": "[10,5,15,3,7,null,18], [7, 15] → 32\n[10,5,15,3,7,13,18,1,null,6], [6, 10] → 23",
 "exampleNote": "First: 7 + 10 + 15.",
 "approachCount": 2,
 "best": {
  "time": "O(h + k)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Closest Binary Search Tree Value",
  "url": "/notes/dsa/binary-tree/closest-binary-search-tree-value/"
 },
 "next": {
  "title": "Two Sum IV - Input is a BST",
  "url": "/notes/dsa/binary-tree/two-sum-iv-input-is-a-bst/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Visit everything" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> plain DFS adding values that fall in range.</p>

<ol><li>In range → add.</li><li>Recurse both sides always.</li></ol>

```swift
func rangeSumBST(_ root: TreeNode?, _ low: Int,
                 _ high: Int) -> Int {
    guard let n = root else { return 0 }
    let here = (low...high).contains(n.val) ? n.val : 0
    return here + rangeSumBST(n.left, low, high)
                + rangeSumBST(n.right, low, high)
}
```

<p class="dsa-note">Works for any binary tree.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Prune with the BST order" time="O(h + k)" space="O(h)" >}}
<p><b>Idea.</b> below low → only the right subtree can help; above high → only the left. Otherwise count it and go both ways.</p>

<ol><li>val &lt; low → right only.</li><li>val &gt; high → left only.</li><li>Else val + both.</li></ol>

```swift
func rangeSumBST(_ root: TreeNode?, _ low: Int,
                 _ high: Int) -> Int {
    guard let n = root else { return 0 }
    if n.val < low { return rangeSumBST(n.right, low, high) }
    if n.val > high { return rangeSumBST(n.left, low, high) }
    return n.val + rangeSumBST(n.left, low, high)
                 + rangeSumBST(n.right, low, high)
}
```

<p class="dsa-note">k = number of nodes in range.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[10,5,15,3,7,null,18]</code>, [7, 15] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>Decision</th><th>Adds</th></tr></thead><tbody><tr><td>10</td><td>in range</td><td>10</td></tr><tr><td>5</td><td>&lt; 7 → right only</td><td></td></tr><tr><td>7</td><td>in range</td><td>7</td></tr><tr><td>15</td><td>in range</td><td>15</td></tr><tr class="hit"><td>18</td><td>&gt; 15 → left only (nil)</td><td>→ 32 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Visit all</td><td>O(n)</td><td>O(h)</td><td>Any tree</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Pruned</td><td>O(h + k)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Range query on a BST → <b>prune</b> subtrees entirely outside the range.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Range covers everything · empty range · bounds equal node values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/trim-a-binary-search-tree/">#669 Trim a Binary Search Tree</a> · <a href="/notes/dsa/binary-tree/search-in-a-binary-search-tree/">#700 Search in a BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>&lt; low → right; &gt; high → left; else val + both.</p></div></div>
