---
{
 "title": "Average of Levels in Binary Tree",
 "lc": 637,
 "difficulty": "Easy",
 "tags": [
  "BFS",
  "Level order"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "BFS and level order",
 "weight": 25,
 "technique": "One level at a time",
 "description": "Return the average value of the nodes on each level.",
 "problem": [
  "Return the average value of the nodes on each level.",
  "BFS hands you a whole level at once; DFS can also do it by keeping a running sum and count per depth."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; values within 32-bit range (sum with Int)."
 ],
 "example": "[3,9,20,null,null,15,7]\n→ [3.0, 14.5, 11.0]",
 "exampleNote": "Level 2: (9 + 20) / 2 = 14.5.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(width)"
 },
 "prev": {
  "title": "Binary Tree Maximum Path Sum",
  "url": "/notes/dsa/binary-tree/binary-tree-maximum-path-sum/"
 },
 "next": {
  "title": "Binary Tree Level Order Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-level-order-traversal/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS with sums and counts per depth" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> visit every node with its depth; add its value to sums[depth] and 1 to counts[depth].</p>

<ol><li>New depth → append zeros.</li><li>Divide at the end.</li></ol>

```swift
func averageOfLevels(_ root: TreeNode?) -> [Double] {
    var sums: [Int] = [], counts: [Int] = []
    func dfs(_ n: TreeNode?, _ d: Int) {
        guard let n = n else { return }
        if d == sums.count { sums.append(0); counts.append(0) }
        sums[d] += n.val; counts[d] += 1
        dfs(n.left, d + 1); dfs(n.right, d + 1)
    }
    dfs(root, 0)
    return zip(sums, counts).map { Double($0) / Double($1) }
}
```

<p class="dsa-note">Works with any traversal order.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS level by level" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> the current level is an array; average it, then replace it with all its children.</p>

<ol><li>level = [root].</li><li>Append the average; level = children.</li></ol>

```swift
func averageOfLevels(_ root: TreeNode?) -> [Double] {
    var result: [Double] = [], level = root.map { [$0] } ?? []
    while !level.isEmpty {
        let sum = level.reduce(0) { $0 + $1.val }
        result.append(Double(sum) / Double(level.count))
        level = level.flatMap { [$0.left, $0.right] }
                     .compactMap { $0 }  // next level
    }
    return result
}
```

<p class="dsa-note">The level-array pattern used throughout this sub-topic.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,9,20,null,null,15,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Level</th><th>Values</th><th>Average</th></tr></thead><tbody><tr><td>0</td><td>3</td><td>3.0</td></tr><tr><td>1</td><td>9, 20</td><td>14.5</td></tr><tr class="hit"><td>2</td><td>15, 7</td><td>11.0 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS per depth</td><td>O(n)</td><td>O(h)</td><td>Any order</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS levels</td><td>O(n)</td><td>O(width)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Anything "per level" → <b>BFS with a level array</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · large values (use Int sums) · skewed tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-level-order-traversal/">#102 Level Order Traversal</a> · #515 Find Largest Value in Each Tree Row · #1161 Maximum Level Sum of a Binary Tree</p></div><div class="tk hue-green"><span class="num">In one line</span><p>while level nonempty: record f(level); level = children.</p></div></div>
