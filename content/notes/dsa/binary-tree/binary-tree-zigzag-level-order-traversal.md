---
{
 "title": "Binary Tree Zigzag Level Order Traversal",
 "lc": 103,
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
 "weight": 28,
 "technique": "Reverse every other level",
 "description": "Return level order, but alternate direction: left to right, then right to left, and so on.",
 "problem": [
  "Return level order, but alternate direction: left to right, then right to left, and so on.",
  "Keep visiting children left to right as usual; just reverse the output of the odd levels."
 ],
 "constraints": [
  "0 ≤ n ≤ 2000."
 ],
 "example": "[3,9,20,null,null,15,7]\n→ [[3], [20, 9], [15, 7]]",
 "exampleNote": "Only the output order changes; the traversal doesn't.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(width)"
 },
 "prev": {
  "title": "Binary Tree Right Side View",
  "url": "/notes/dsa/binary-tree/binary-tree-right-side-view/"
 },
 "next": {
  "title": "Populating Next Right Pointers in Each Node",
  "url": "/notes/dsa/binary-tree/populating-next-right-pointers-in-each-node/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS by depth, reverse odd levels at the end" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> build normal level order with DFS, then reverse levels 1, 3, 5…</p>

<ol><li>levels[d].append(val).</li><li>Reverse odd indices.</li></ol>

```swift
func zigzagLevelOrder(_ root: TreeNode?) -> [[Int]] {
    var levels: [[Int]] = []
    func dfs(_ n: TreeNode?, _ d: Int) {
        guard let n = n else { return }
        if d == levels.count { levels.append([]) }
        levels[d].append(n.val)
        dfs(n.left, d + 1); dfs(n.right, d + 1)
    }
    dfs(root, 0)
    for d in stride(from: 1, to: levels.count, by: 2) {
        levels[d].reverse()
    }
    return levels
}
```

<p class="dsa-note">Two simple steps.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS with a direction flag" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> take each level's values and reverse them when the flag says right to left; flip the flag each level.</p>

<ol><li>vals = level values.</li><li>leftToRight ? vals : reversed.</li><li>Flip; next level.</li></ol>

```swift
func zigzagLevelOrder(_ root: TreeNode?) -> [[Int]] {
    var result: [[Int]] = [], level = root.map { [$0] } ?? []
    var leftToRight = true
    while !level.isEmpty {
        let vals = level.map { $0.val }
        result.append(leftToRight ? vals : vals.reversed())
        leftToRight.toggle()
        level = level.flatMap { [$0.left, $0.right] }
                     .compactMap { $0 }  // next level
    }
    return result
}
```

<p class="dsa-note">Reversing a level is O(width), so the total stays O(n).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,9,20,null,null,15,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Level</th><th>Values</th><th>Direction</th><th>Recorded</th></tr></thead><tbody><tr><td>0</td><td>3</td><td>→</td><td>[3]</td></tr><tr><td>1</td><td>9 20</td><td>←</td><td>[20, 9]</td></tr><tr class="hit"><td>2</td><td>15 7</td><td>→</td><td>[15, 7] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS + reverse</td><td>O(n)</td><td>O(h)</td><td>Recursive</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS + flag</td><td>O(n)</td><td>O(width)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Alternating level directions → normal BFS, <b>reverse the output</b> of every other level.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · single node · one node per level.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-level-order-traversal/">#102 Level Order Traversal</a> · #107 Level Order Traversal II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>BFS; append vals or vals.reversed(); toggle each level.</p></div></div>
