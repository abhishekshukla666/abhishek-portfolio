---
{
 "title": "Maximum Difference Between Node and Ancestor",
 "lc": 1026,
 "difficulty": "Medium",
 "tags": [
  "DFS",
  "Min / max down"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 12,
 "technique": "Carry the path's min and max",
 "description": "Return the maximum |a.val − b.val| where a is an ancestor of b.",
 "problem": [
  "Return the maximum |a.val − b.val| where a is an ancestor of b.",
  "For any node, the best ancestor partner is the smallest or the largest value above it. So pass both down; at the leaves, max − min of the path is the best difference on it."
 ],
 "constraints": [
  "2 ≤ n ≤ 5000."
 ],
 "example": "[8,3,10,1,6,null,14,null,null,4,7,13]\n→ 7  (|8 − 1|)\n[1,null,2,null,0,3] → 3",
 "exampleNote": "Every path's best is its max minus its min.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Count Good Nodes in Binary Tree",
  "url": "/notes/dsa/binary-tree/count-good-nodes-in-binary-tree/"
 },
 "next": {
  "title": "Path Sum III",
  "url": "/notes/dsa/binary-tree/path-sum-iii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare every node with its whole subtree" time="O(n²)" space="O(h)" >}}
<p><b>Idea.</b> for each node as the ancestor, scan its subtree for the biggest difference.</p>

<ol><li>For each node: walk its subtree comparing values.</li></ol>

```swift
func maxAncestorDiff(_ root: TreeNode?) -> Int {
    var best = 0
    func scan(_ node: TreeNode?, _ anc: Int) {
        guard let node = node else { return }
        best = max(best, abs(anc - node.val))
        scan(node.left, anc); scan(node.right, anc)
    }
    func each(_ node: TreeNode?) {
        guard let node = node else { return }
        scan(node.left, node.val); scan(node.right, node.val)
        each(node.left); each(node.right)
    }
    each(root)
    return best
}
```

<p class="dsa-note">Quadratic for a skewed tree.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Pass the path's min and max down" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> update lo and hi with each node; at a nil child the path ends, and hi − lo is its best difference.</p>

<ol><li>lo = min(lo, val), hi = max(hi, val).</li><li>nil → return hi − lo.</li><li>max of both children.</li></ol>

```swift
func maxAncestorDiff(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?, _ lo: Int, _ hi: Int) -> Int {
        guard let node = node else { return hi - lo }  // path ended
        let lo = min(lo, node.val), hi = max(hi, node.val)
        return max(dfs(node.left, lo, hi), dfs(node.right, lo, hi))
    }
    guard let root = root else { return 0 }
    return dfs(root, root.val, root.val)
}
```

<p class="dsa-note">One pass, two numbers of state.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the first example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Path</th><th>lo, hi</th><th>hi − lo</th></tr></thead><tbody><tr><td>8 3 1</td><td>1, 8</td><td>7</td></tr><tr><td>8 3 6 4</td><td>3, 8</td><td>5</td></tr><tr><td>8 3 6 7</td><td>3, 8</td><td>5</td></tr><tr class="hit"><td>8 10 14 13</td><td>8, 14</td><td>6 → max 7 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Subtree scans</td><td>O(n²)</td><td>O(h)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Min / max down</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Best pair along an <b>ancestor chain</b> → carry the chain's min and max.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Two nodes · decreasing chain · all equal (0).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/count-good-nodes-in-binary-tree/">#1448 Count Good Nodes in Binary Tree</a> · <a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock/">#121 Best Time to Buy and Sell Stock</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dfs(node, lo, hi): nil → hi − lo; update lo, hi; max of children.</p></div></div>
