---
{
 "title": "House Robber III",
 "lc": 337,
 "difficulty": "Medium",
 "tags": [
  "Tree DP",
  "Post-order"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Tree DP",
 "weight": 1,
 "technique": "Each node returns (rob me, skip me)",
 "description": "Houses form a binary tree. Robbing two directly linked houses sets off the alarm. Return the most money you can rob.",
 "problem": [
  "Houses form a binary tree. Robbing two directly linked houses sets off the alarm. Return the most money you can rob.",
  "At each node there are two cases: rob it (then both children are skipped) or skip it (then each child does whatever is best for it). If every node returns both numbers, the parent combines them in O(1)."
 ],
 "constraints": [
  "1 ≤ nodes ≤ 10⁴; 0 ≤ val ≤ 10⁴. Uses LeetCode's <code>TreeNode</code> (chapter 17)."
 ],
 "example": "[3, 2, 3, null, 3, null, 1] → 7\n[3, 4, 5, 1, 3, null, 1] → 9",
 "exampleNote": "First: 3 + 3 + 1. Second: 4 + 5.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": null,
 "next": {
  "title": "Unique Binary Search Trees II",
  "url": "/notes/dsa/advanced-dp/unique-binary-search-trees-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Plain recursion: me + grandchildren vs children" time="exponential" space="O(h)" >}}
<p><b>Idea.</b> best(node) = max(node.val + best of the four grandchildren, best(left) + best(right)).</p>

<ol><li>Nil → 0.</li><li>take = val + rob(grandchildren).</li><li>Return max(take, rob(left) + rob(right)).</li></ol>

```swift
func rob(_ root: TreeNode?) -> Int {
    guard let n = root else { return 0 }
    var take = n.val
    if let l = n.left { take += rob(l.left) + rob(l.right) }
    if let r = n.right { take += rob(r.left) + rob(r.right) }
    return max(take, rob(n.left) + rob(n.right))
}
```

<p class="dsa-note">Grandchildren are solved again from every ancestor.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Same recursion, memoised by node" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the recursion only has n different subproblems, one per node. Cache by object identity.</p>

<ol><li><code>memo[ObjectIdentifier(node)]</code>.</li><li>Same formula; store before returning.</li></ol>

```swift
func rob(_ root: TreeNode?) -> Int {
    var memo: [ObjectIdentifier: Int] = [:]
    func best(_ node: TreeNode?) -> Int {
        guard let n = node else { return 0 }
        if let v = memo[ObjectIdentifier(n)] { return v }
        var take = n.val
        if let l = n.left { take += best(l.left) + best(l.right) }
        if let r = n.right { take += best(r.left) + best(r.right) }
        let v = max(take, best(n.left) + best(n.right))
        memo[ObjectIdentifier(n)] = v
        return v
    }
    return best(root)
}
```

<p class="dsa-note">Hashing per node; the next version needs no cache.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Return (take, skip) from each node" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> take = val + left.skip + right.skip. skip = best of each child, chosen independently.</p>

<ol><li>Nil → (0, 0).</li><li>Post-order: compute both children first.</li><li>Answer: max(take, skip) at the root.</li></ol>

```swift
func rob(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?) -> (take: Int, skip: Int) {
        guard let n = node else { return (0, 0) }
        let l = dfs(n.left), r = dfs(n.right)
        return (n.val + l.skip + r.skip,              // rob n
                max(l.take, l.skip) + max(r.take, r.skip))
    }
    let res = dfs(root)
    return max(res.take, res.skip)
}
```

<p class="dsa-note">The standard tree-DP shape: return a small tuple of states.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[3, 4, 5, 1, 3, null, 1] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>(take, skip)</th><th>Why</th></tr></thead><tbody><tr><td>1</td><td class=mono>(1, 0)</td><td class=mono>leaf</td></tr><tr><td>3</td><td class=mono>(3, 0)</td><td class=mono>leaf</td></tr><tr><td>4</td><td class=mono>(4, 4)</td><td class=mono>4 + 0 + 0; 1 + 3</td></tr><tr><td>1 (right)</td><td class=mono>(1, 0)</td><td class=mono>leaf</td></tr><tr><td>5</td><td class=mono>(5, 1)</td><td class=mono>5 + 0; 1</td></tr><tr class="hit"><td>3 (root)</td><td class=mono>(3 + 4 + 1, 4 + 5)</td><td class=mono>(8, 9) → 9 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Plain recursion</td><td>exponential</td><td>O(h)</td><td>Never</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Memo by node</td><td>O(n)</td><td>O(n)</td><td>From the formula</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>(take, skip)</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pick nodes of a tree, <b>no two adjacent</b> → each node returns (with me, without me).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node → its value · chain of nodes = House Robber on a line · skip isn't "skip both children": each child chooses freely.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/house-robber/">#198 House Robber</a> · <a href="/notes/dsa/advanced-dp/binary-tree-cameras/">#968 Binary Tree Cameras</a> · #2646 Minimize the Total Price of the Trips</p></div><div class="tk hue-green"><span class="num">In one line</span><p>take = val + l.skip + r.skip; skip = max(l) + max(r); answer max at the root.</p></div></div>
