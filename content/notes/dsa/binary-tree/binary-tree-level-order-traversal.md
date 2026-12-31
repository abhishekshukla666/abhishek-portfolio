---
{
 "title": "Binary Tree Level Order Traversal",
 "lc": 102,
 "difficulty": "Medium",
 "tags": [
  "BFS",
  "Level order"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "BFS and level order",
 "weight": 26,
 "technique": "Group nodes by depth",
 "description": "Return the values level by level, left to right.",
 "problem": [
  "Return the values level by level, left to right.",
  "BFS naturally visits one level after another. DFS can do it too if each node knows its depth."
 ],
 "constraints": [
  "0 ≤ n ≤ 2000."
 ],
 "example": "[3,9,20,null,null,15,7]\n→ [[3], [9, 20], [15, 7]]",
 "exampleNote": "Empty tree → [].",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(width)"
 },
 "prev": {
  "title": "Average of Levels in Binary Tree",
  "url": "/notes/dsa/binary-tree/average-of-levels-in-binary-tree/"
 },
 "next": {
  "title": "Binary Tree Right Side View",
  "url": "/notes/dsa/binary-tree/binary-tree-right-side-view/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS with depth" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> preorder visits each level's nodes left to right, so append each value to levels[depth].</p>

<ol><li>New depth → append an empty level.</li><li>levels[d].append(val).</li></ol>

```swift
func levelOrder(_ root: TreeNode?) -> [[Int]] {
    var levels: [[Int]] = []
    func dfs(_ n: TreeNode?, _ d: Int) {
        guard let n = n else { return }
        if d == levels.count { levels.append([]) }
        levels[d].append(n.val)
        dfs(n.left, d + 1); dfs(n.right, d + 1)
    }
    dfs(root, 0)
    return levels
}
```

<p class="dsa-note">Left before right keeps the order within each level.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS with a level array" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> record the values of the current level, then move to its children.</p>

<ol><li>levels.append(level.map(val)).</li><li>level = children.</li></ol>

```swift
func levelOrder(_ root: TreeNode?) -> [[Int]] {
    var levels: [[Int]] = [], level = root.map { [$0] } ?? []
    while !level.isEmpty {
        levels.append(level.map { $0.val })
        level = level.flatMap { [$0.left, $0.right] }
                     .compactMap { $0 }  // next level
    }
    return levels
}
```

<p class="dsa-note">The standard answer.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,9,20,null,null,15,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Round</th><th>level</th><th>Recorded</th></tr></thead><tbody><tr><td>1</td><td>3</td><td>[3]</td></tr><tr><td>2</td><td>9 20</td><td>[9, 20]</td></tr><tr class="hit"><td>3</td><td>15 7</td><td>[15, 7] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS + depth</td><td>O(n)</td><td>O(h)</td><td>Recursive</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS levels</td><td>O(n)</td><td>O(width)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Output grouped by level → <b>BFS</b> (or DFS keyed by depth).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · single node · one-sided tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#107 Level Order Traversal II · <a href="/notes/dsa/binary-tree/binary-tree-zigzag-level-order-traversal/">#103 Zigzag Level Order</a> · <a href="/notes/dsa/binary-tree/average-of-levels-in-binary-tree/">#637 Average of Levels</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>levels.append(level values); level = all children.</p></div></div>
