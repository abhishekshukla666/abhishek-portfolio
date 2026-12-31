---
{
 "title": "Binary Tree Right Side View",
 "lc": 199,
 "difficulty": "Medium",
 "tags": [
  "BFS",
  "DFS"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "BFS and level order",
 "weight": 27,
 "technique": "Last node of each level",
 "description": "Standing on the right of the tree, return the values you can see from top to bottom.",
 "problem": [
  "Standing on the right of the tree, return the values you can see from top to bottom.",
  "You see exactly one node per level: the rightmost one. It may sit in the left subtree when the right side is shorter."
 ],
 "constraints": [
  "0 ≤ n ≤ 100."
 ],
 "example": "[1,2,3,null,5,null,4] → [1, 3, 4]\n[1,2,3,4]             → [1, 3, 4]",
 "exampleNote": "In the second, 4 is in the left subtree but nothing hides it.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Binary Tree Level Order Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-level-order-traversal/"
 },
 "next": {
  "title": "Binary Tree Zigzag Level Order Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-zigzag-level-order-traversal/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS: last of each level" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> the rightmost node of a level is the last element of the level array.</p>

<ol><li>Append level.last.</li><li>level = children.</li></ol>

```swift
func rightSideView(_ root: TreeNode?) -> [Int] {
    var view: [Int] = [], level = root.map { [$0] } ?? []
    while let last = level.last {
        view.append(last.val)
        level = level.flatMap { [$0.left, $0.right] }
                     .compactMap { $0 }  // next level
    }
    return view
}
```

<p class="dsa-note">Direct.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="DFS right-first: first node at each depth" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> visit right before left; the first node you reach at a new depth is the visible one.</p>

<ol><li>depth == view.count → append.</li><li>Recurse right, then left.</li></ol>

```swift
func rightSideView(_ root: TreeNode?) -> [Int] {
    var view: [Int] = []
    func dfs(_ n: TreeNode?, _ d: Int) {
        guard let n = n else { return }
        if d == view.count { view.append(n.val) }  // first here
        dfs(n.right, d + 1)
        dfs(n.left, d + 1)
    }
    dfs(root, 0)
    return view
}
```

<p class="dsa-note">Swap the order for the left side view.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,3,4]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Visit</th><th>Depth</th><th>New depth?</th><th>view</th></tr></thead><tbody><tr><td>1</td><td>0</td><td>yes</td><td>1</td></tr><tr><td>3</td><td>1</td><td>yes</td><td>1 3</td></tr><tr><td>2</td><td>1</td><td>no</td><td></td></tr><tr class="hit"><td>4</td><td>2</td><td>yes</td><td>1 3 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS last</td><td>O(n)</td><td>O(width)</td><td>Clearest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>DFS right-first</td><td>O(n)</td><td>O(h)</td><td>Recursive</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>One node per level from a side → <b>last of each BFS level</b> (or first in a right-first DFS).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · left-only tree · uneven depths.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-level-order-traversal/">#102 Level Order Traversal</a> · <a href="/notes/dsa/binary-tree/boundary-of-binary-tree/">#545 Boundary of Binary Tree</a> · #513 Find Bottom Left Tree Value</p></div><div class="tk hue-green"><span class="num">In one line</span><p>BFS: append level.last; or DFS right-first, record the first node at each depth.</p></div></div>
