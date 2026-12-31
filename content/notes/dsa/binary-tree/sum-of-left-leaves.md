---
{
 "title": "Sum of Left Leaves",
 "lc": 404,
 "difficulty": "Easy",
 "tags": [
  "DFS",
  "Flag down"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 8,
 "technique": "Pass isLeft to the child",
 "description": "Return the sum of all leaves that are the left child of their parent.",
 "problem": [
  "Return the sum of all leaves that are the left child of their parent.",
  "A node can't tell on its own whether it's a left child, so the parent tells it: pass a flag down."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000."
 ],
 "example": "[3,9,20,null,null,15,7] → 24\n[1] → 0",
 "exampleNote": "9 and 15 are left leaves; the root alone isn't a left leaf.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Binary Tree Paths",
  "url": "/notes/dsa/binary-tree/binary-tree-paths/"
 },
 "next": {
  "title": "Path Sum II",
  "url": "/notes/dsa/binary-tree/path-sum-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS: check each node's left child" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> for each node, if its left child exists and is a leaf, add its value.</p>

<ol><li>Level by level.</li><li>left is a leaf → sum += left.val.</li></ol>

```swift
func sumOfLeftLeaves(_ root: TreeNode?) -> Int {
    var level = root.map { [$0] } ?? [], sum = 0
    while !level.isEmpty {
        for node in level {
            if let l = node.left, l.left == nil, l.right == nil {
                sum += l.val
            }
        }
        level = level.flatMap { [$0.left, $0.right].compactMap { $0 } }
    }
    return sum
}
```

<p class="dsa-note">The parent does the checking.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="DFS with an isLeft flag" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> dfs(node, isLeft): a leaf returns its value only if isLeft; others return the sum of their children's results.</p>

<ol><li>Leaf → isLeft ? val : 0.</li><li>dfs(left, true) + dfs(right, false).</li></ol>

```swift
func sumOfLeftLeaves(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?, _ isLeft: Bool) -> Int {
        guard let node = node else { return 0 }
        if node.left == nil && node.right == nil {
            return isLeft ? node.val : 0
        }
        return dfs(node.left, true) + dfs(node.right, false)
    }
    return dfs(root, false)
}
```

<p class="dsa-note">State passed down, answer summed up.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,9,20,null,null,15,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>isLeft</th><th>Leaf?</th><th>Returns</th></tr></thead><tbody><tr><td>9</td><td>true</td><td>yes</td><td>9</td></tr><tr><td>15</td><td>true</td><td>yes</td><td>15</td></tr><tr><td>7</td><td>false</td><td>yes</td><td>0</td></tr><tr class="hit"><td>3</td><td></td><td></td><td>9 + 15 + 0 = 24 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS</td><td>O(n)</td><td>O(width)</td><td>Parent checks</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>DFS + flag</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A node needs to know <b>how it was reached</b> (left / right, depth) → pass it down.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node (0) · right leaves only · left child that isn't a leaf.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-paths/">#257 Binary Tree Paths</a> · #112 Path Sum</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dfs(node, isLeft): leaf → isLeft ? val : 0; else dfs(left, true) + dfs(right, false).</p></div></div>
