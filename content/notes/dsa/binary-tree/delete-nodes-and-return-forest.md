---
{
 "title": "Delete Nodes And Return Forest",
 "lc": 1110,
 "difficulty": "Medium",
 "tags": [
  "DFS",
  "Postorder",
  "Forest"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 22,
 "technique": "Children of a deleted node become roots",
 "description": "Delete every node whose value is in to_delete. Return the roots of the remaining trees.",
 "problem": [
  "Delete every node whose value is in to_delete. Return the roots of the remaining trees.",
  "A surviving node is a new root when its parent was deleted (or it's the original root). Deleted nodes must also be cut off from their parents."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; values distinct."
 ],
 "example": "[1,2,3,4,5,6,7], delete [3, 5]\n→ [[1,2,null,4], [6], [7]]",
 "exampleNote": "6 and 7 lose their parent 3, so they become roots.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Find Duplicate Subtrees",
  "url": "/notes/dsa/binary-tree/find-duplicate-subtrees/"
 },
 "next": {
  "title": "Flatten Binary Tree to Linked List",
  "url": "/notes/dsa/binary-tree/flatten-binary-tree-to-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Top-down with an isRoot flag" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> pass down whether the node would be a root (its parent was deleted). A kept node with isRoot joins the forest; a deleted node makes its children roots. The return value tells the parent whether to keep the link.</p>

<ol><li>deleted = val in the set.</li><li>isRoot && !deleted → add.</li><li>Recurse with isRoot = deleted; relink children.</li></ol>

```swift
func delNodes(_ root: TreeNode?, _ to_delete: [Int])
    -> [TreeNode?] {
    let del = Set(to_delete)
    var forest: [TreeNode?] = []
    func dfs(_ n: TreeNode?, _ isRoot: Bool) -> TreeNode? {
        guard let n = n else { return nil }
        let deleted = del.contains(n.val)
        if isRoot && !deleted { forest.append(n) }
        n.left = dfs(n.left, deleted)  // children of a deleted
        n.right = dfs(n.right, deleted)  // node become roots
        return deleted ? nil : n
    }
    _ = dfs(root, true)
    return forest
}
```

<p class="dsa-note">State down (isRoot), link decision up (nil or node).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Postorder: fix children first" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> process children before the node. If the node is deleted, its (already processed) children join the forest, and the node returns nil to its parent. The original root is added at the end if it survives.</p>

<ol><li>n.left = dfs(left); n.right = dfs(right).</li><li>Deleted → add surviving children; return nil.</li><li>Add root if it survives.</li></ol>

```swift
func delNodes(_ root: TreeNode?, _ to_delete: [Int])
    -> [TreeNode?] {
    let del = Set(to_delete)
    var forest: [TreeNode?] = []
    func dfs(_ n: TreeNode?) -> TreeNode? {
        guard let n = n else { return nil }
        n.left = dfs(n.left)
        n.right = dfs(n.right)
        guard del.contains(n.val) else { return n }
        if let l = n.left { forest.append(l) }
        if let r = n.right { forest.append(r) }
        return nil  // cut from the parent
    }
    if let r = dfs(root) { forest.append(r) }
    return forest
}
```

<p class="dsa-note">No flag: the deletion is seen from below.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">delete [3, 5] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>Deleted?</th><th>Forest after</th></tr></thead><tbody><tr><td>4</td><td>no</td><td></td></tr><tr><td>5</td><td>yes (no children)</td><td></td></tr><tr><td>2</td><td>no</td><td></td></tr><tr><td>6, 7</td><td>no</td><td></td></tr><tr><td>3</td><td>yes</td><td>[6], [7]</td></tr><tr class="hit"><td>1 (root)</td><td>no</td><td>[6], [7], [1,2,null,4] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>isRoot flag</td><td>O(n)</td><td>O(n)</td><td>State down</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Postorder</td><td>O(n)</td><td>O(n)</td><td>No flag</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Remove nodes and keep the pieces → children of a removed node are <b>new roots</b>; return nil to cut the link.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Delete the root · delete everything · delete leaves only.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/delete-node-in-a-bst/">#450 Delete Node in a BST</a> · <a href="/notes/dsa/binary-tree/trim-a-binary-search-tree/">#669 Trim a Binary Search Tree</a> · #814 Binary Tree Pruning</p></div><div class="tk hue-green"><span class="num">In one line</span><p>n.left = dfs(left); n.right = dfs(right); deleted → add its children, return nil.</p></div></div>
