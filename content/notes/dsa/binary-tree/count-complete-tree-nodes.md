---
{
 "title": "Count Complete Tree Nodes",
 "lc": 222,
 "difficulty": "Easy",
 "tags": [
  "Bottom-up DFS",
  "Heights"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 18,
 "technique": "Equal left / right depths → perfect: 2ʰ − 1",
 "description": "Count the nodes of a complete binary tree (every level full except possibly the last, which fills from the left) in less than O(n).",
 "problem": [
  "Count the nodes of a complete binary tree (every level full except possibly the last, which fills from the left) in less than O(n).",
  "If the leftmost depth equals the rightmost depth, the tree is perfect and has 2ʰ − 1 nodes. Otherwise recurse: at least one of the two subtrees is perfect."
 ],
 "constraints": [
  "0 ≤ n ≤ 5 · 10⁴; the tree is complete."
 ],
 "example": "[1,2,3,4,5,6] → 6\n[] → 0\n[1] → 1",
 "exampleNote": "Only one path down the tree is not perfect.",
 "approachCount": 2,
 "best": {
  "time": "O(log² n)",
  "space": "O(log n)"
 },
 "prev": {
  "title": "Subtree of Another Tree",
  "url": "/notes/dsa/binary-tree/subtree-of-another-tree/"
 },
 "next": {
  "title": "Longest Univalue Path",
  "url": "/notes/dsa/binary-tree/longest-univalue-path/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count every node" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> 1 + count(left) + count(right).</p>

<ol><li>nil → 0.</li></ol>

```swift
func countNodes(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    return 1 + countNodes(root.left) + countNodes(root.right)
}
```

<p class="dsa-note">Ignores the completeness guarantee.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Use perfect subtrees" time="O(log² n)" space="O(log n)" >}}
<p><b>Idea.</b> walk the far-left and far-right edges. Equal depths h → 2ʰ − 1 nodes. Otherwise 1 + count(left) + count(right), where one of the two calls finishes immediately.</p>

<ol><li>lh = depth along lefts, rh = depth along rights.</li><li>lh == rh → (1 &lt;&lt; lh) − 1.</li><li>Else recurse.</li></ol>

```swift
func countNodes(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    var lh = 0, rh = 0, l: TreeNode? = root, r: TreeNode? = root
    while let n = l { lh += 1; l = n.left }
    while let n = r { rh += 1; r = n.right }
    if lh == rh { return (1 << lh) - 1 }  // perfect tree
    return 1 + countNodes(root.left) + countNodes(root.right)
}
```

<p class="dsa-note">O(log n) levels, each with an O(log n) depth walk.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,3,4,5,6]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>lh, rh</th><th>Result</th></tr></thead><tbody><tr><td>1</td><td>3, 2</td><td>recurse</td></tr><tr><td>2</td><td>2, 2</td><td>perfect: 3</td></tr><tr><td>3</td><td>2, 1</td><td>recurse: 1 + 1 (6) + 0 = 2</td></tr><tr class="hit"><td>1</td><td></td><td>1 + 3 + 2 = 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count all</td><td>O(n)</td><td>O(h)</td><td>Any tree</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Perfect subtrees</td><td>O(log² n)</td><td>O(log n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Complete tree + "faster than O(n)" → <b>compare edge depths</b>; perfect parts are 2ʰ − 1.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · perfect tree · last level with one node.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/check-completeness-of-a-binary-tree/">#958 Check Completeness of a Binary Tree</a> · <a href="/notes/dsa/binary-tree/maximum-depth-of-binary-tree/">#104 Maximum Depth of Binary Tree</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lh == rh → 2^lh − 1; else 1 + count(left) + count(right).</p></div></div>
