---
{
 "title": "Binary Tree Cameras",
 "lc": 968,
 "difficulty": "Hard",
 "tags": [
  "Tree DP",
  "Greedy"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Tree DP",
 "weight": 4,
 "technique": "Three states per node: camera, covered, needs cover",
 "description": "A camera at a node watches the node, its parent and its children. Return the fewest cameras that watch every node.",
 "problem": [
  "A camera at a node watches the node, its parent and its children. Return the fewest cameras that watch every node.",
  "Work bottom-up. A leaf should never hold a camera: putting it on the leaf's parent covers strictly more. So from the bottom, a node either needs cover, is covered by a child, or must hold a camera because a child needs cover."
 ],
 "constraints": [
  "1 ≤ nodes ≤ 1000; values are 0. Uses LeetCode's <code>TreeNode</code>."
 ],
 "example": "[0, 0, null, 0, 0] → 1\n[0, 0, null, 0, null, 0, null, null, 0] → 2",
 "exampleNote": "First: one camera on the root's left child covers all four nodes.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Number of Ways to Arrive at Destination",
  "url": "/notes/dsa/advanced-dp/number-of-ways-to-arrive-at-destination/"
 },
 "next": {
  "title": "Sum of Distances in Tree",
  "url": "/notes/dsa/advanced-dp/sum-of-distances-in-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Tree DP" hue="blue" title="DP with three costs per node" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> for each subtree, the fewest cameras when: the node has a camera, the node is covered by a child's camera, or the node is still open (its children are covered, it isn't).</p>

<ol><li>Nil: camera impossible (∞), covered 0, open 0.</li><li>cam = 1 + best of each child in any state.</li><li>covered = one child has a camera, the other covered or camera.</li><li>open = both children covered without cameras. Root: min(cam, covered).</li></ol>

```swift
func minCameraCover(_ root: TreeNode?) -> Int {
    let inf = 1_000_000
    // cam: camera here; covered: watched by a child; open: not watched
    func dfs(_ node: TreeNode?) -> (cam: Int, covered: Int, open: Int) {
        guard let n = node else { return (inf, 0, 0) }
        let l = dfs(n.left), r = dfs(n.right)
        let cam = 1 + min(l.cam, l.covered, l.open)
                    + min(r.cam, r.covered, r.open)
        let covered = min(l.cam + min(r.cam, r.covered),
                          r.cam + min(l.cam, l.covered))
        let open = l.covered + r.covered
        return (cam, covered, open)
    }
    let res = dfs(root)
    return min(res.cam, res.covered)
}
```

<p class="dsa-note">Exact and easy to extend (weighted cameras, for example).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Greedy post-order states" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> return 0 = needs cover, 1 = has camera, 2 = covered. If a child needs cover, place a camera here. If a child has a camera, this node is covered. Otherwise it needs cover from its parent.</p>

<ol><li>Nil → 2 (covered, so leaves don't get cameras).</li><li>Child 0 → camera here, return 1.</li><li>Child 1 → return 2. Else return 0.</li><li>Root returns 0 → one more camera.</li></ol>

```swift
func minCameraCover(_ root: TreeNode?) -> Int {
    var cameras = 0
    // 0 = needs cover, 1 = has a camera, 2 = covered
    func dfs(_ node: TreeNode?) -> Int {
        guard let n = node else { return 2 }
        let l = dfs(n.left), r = dfs(n.right)
        if l == 0 || r == 0 { cameras += 1; return 1 }
        return (l == 1 || r == 1) ? 2 : 0
    }
    if dfs(root) == 0 { cameras += 1 }  // root still uncovered
    return cameras
}
```

<p class="dsa-note">Same answer as the DP, with one integer per node.</p><p class="dsa-why"><b>Why is greedy right?</b> Moving a camera from a leaf to its parent never uncovers anything and covers more, so cameras go as high as the bottom-most uncovered nodes allow.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">chain root → a → b → c → d (second example) · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>Children say</th><th>Returns</th><th>cameras</th></tr></thead><tbody><tr><td>d (leaf)</td><td>2, 2</td><td>0 needs cover</td><td>0</td></tr><tr><td>c</td><td>0</td><td>1 camera</td><td>1</td></tr><tr><td>b</td><td>1</td><td>2 covered</td><td>1</td></tr><tr><td>a</td><td>2</td><td>0 needs cover</td><td>1</td></tr><tr class="hit"><td>root</td><td>0</td><td>1 camera</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Three-state DP</td><td>O(n)</td><td>O(h)</td><td>Weighted variants</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Greedy states</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Cover</b> every node of a tree with items that watch neighbours → post-order with states: needs cover / has item / covered.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node → 1 · nil children count as covered · root left uncovered needs its own camera.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/house-robber-iii/">#337 House Robber III</a> · <a href="/notes/dsa/binary-tree/distribute-coins-in-binary-tree/">#979 Distribute Coins in Binary Tree</a> · #2477 Minimum Fuel Cost to Report to the Capital</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Nil = covered; a child needs cover → camera; a child has a camera → covered; else needs cover; fix the root.</p></div></div>
