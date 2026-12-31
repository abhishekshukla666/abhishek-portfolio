---
{
 "title": "Longest Univalue Path",
 "lc": 687,
 "difficulty": "Medium",
 "tags": [
  "Bottom-up DFS",
  "Global best"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 19,
 "technique": "Arm length if child has the same value",
 "description": "Return the length (in edges) of the longest path whose nodes all have the same value. It may not pass through the root.",
 "problem": [
  "Return the length (in edges) of the longest path whose nodes all have the same value. It may not pass through the root.",
  "Diameter of Binary Tree with a condition: an arm only extends into a child that has the same value as the node."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴."
 ],
 "example": "[5,4,5,1,1,null,5]  → 2\n[1,4,5,4,4,null,5]  → 2",
 "exampleNote": "First: 5 → 5 → 5 down the right side.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Count Complete Tree Nodes",
  "url": "/notes/dsa/binary-tree/count-complete-tree-nodes/"
 },
 "next": {
  "title": "Distribute Coins in Binary Tree",
  "url": "/notes/dsa/binary-tree/distribute-coins-in-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Longest arms recomputed per node" time="O(n²) worst" space="O(h)" >}}
<p><b>Idea.</b> for each node, compute the longest same-value arm down each side from scratch.</p>

<ol><li>arm(child, v): 0 unless child.val == v.</li><li>best through node = arm(left) + arm(right).</li></ol>

```swift
func longestUnivaluePath(_ root: TreeNode?) -> Int {
    func arm(_ n: TreeNode?, _ v: Int) -> Int {  // edges down
        guard let n = n, n.val == v else { return 0 }
        return 1 + max(arm(n.left, v), arm(n.right, v))
    }
    guard let root = root else { return 0 }
    let through = arm(root.left, root.val)
                + arm(root.right, root.val)
    return max(through, longestUnivaluePath(root.left),
               longestUnivaluePath(root.right))
}
```

<p class="dsa-note">Arms are recomputed for every ancestor.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One DFS returning the arm" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> dfs returns the longest same-value arm starting at node. A child's arm counts (+1 edge) only if its value matches; best tracks left arm + right arm.</p>

<ol><li>l, r = dfs(children).</li><li>al = left matches ? l + 1 : 0; same for ar.</li><li>best = max(best, al + ar); return max(al, ar).</li></ol>

```swift
func longestUnivaluePath(_ root: TreeNode?) -> Int {
    var best = 0
    func dfs(_ n: TreeNode?) -> Int {  // longest arm from n
        guard let n = n else { return 0 }
        let l = dfs(n.left), r = dfs(n.right)
        let al = n.left?.val == n.val ? l + 1 : 0
        let ar = n.right?.val == n.val ? r + 1 : 0
        best = max(best, al + ar)
        return max(al, ar)
    }
    _ = dfs(root)
    return best
}
```

<p class="dsa-note">Same skeleton as Diameter.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[5,4,5,1,1,null,5]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>al, ar</th><th>best</th><th>Returns</th></tr></thead><tbody><tr><td>1, 1</td><td>0, 0</td><td>0</td><td>0</td></tr><tr><td>4</td><td>0, 0 (1 ≠ 4)</td><td>0</td><td>0</td></tr><tr><td>5 (right leaf)</td><td>0, 0</td><td>0</td><td>0</td></tr><tr><td>5 (right)</td><td>0, 1</td><td>1</td><td>1</td></tr><tr class="hit"><td>5 (root)</td><td>0, 2</td><td>2 ✓</td><td>2</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Arms per node</td><td>O(n²)</td><td>O(h)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One DFS</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest path with a <b>per-edge condition</b> → Diameter template, zero the arm when the condition fails.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · all equal · no equal neighbours (0).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/diameter-of-binary-tree/">#543 Diameter of Binary Tree</a> · <a href="/notes/dsa/binary-tree/binary-tree-maximum-path-sum/">#124 Binary Tree Maximum Path Sum</a> · <a href="/notes/dsa/graphs-i-traversal/longest-path-with-different-adjacent-characters/">#2246 Longest Path With Different Adjacent Characters</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>al = left.val == val ? l + 1 : 0; best = max(best, al + ar); return max(al, ar).</p></div></div>
