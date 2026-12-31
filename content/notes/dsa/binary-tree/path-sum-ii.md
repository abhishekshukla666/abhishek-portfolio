---
{
 "title": "Path Sum II",
 "lc": 113,
 "difficulty": "Medium",
 "tags": [
  "DFS",
  "Backtracking"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 9,
 "technique": "Remaining target down, path backtracked",
 "description": "Return every root-to-leaf path whose values sum to targetSum.",
 "problem": [
  "Return every root-to-leaf path whose values sum to targetSum.",
  "Carry the remaining target down; at a leaf, the remainder must be exactly the leaf's value."
 ],
 "constraints": [
  "0 ≤ n ≤ 5000; values may be negative."
 ],
 "example": "[5,4,8,11,null,13,4,7,2,null,null,5,1]\ntarget 22\n→ [5,4,11,2] [5,8,4,5]",
 "exampleNote": "Negatives mean you can't stop early when the sum passes the target.",
 "approachCount": 2,
 "best": {
  "time": "O(n · h)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Sum of Left Leaves",
  "url": "/notes/dsa/binary-tree/sum-of-left-leaves/"
 },
 "next": {
  "title": "Sum Root to Leaf Numbers",
  "url": "/notes/dsa/binary-tree/sum-root-to-leaf-numbers/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Copy the path into each call" time="O(n · h)" space="O(n · h)" >}}
<p><b>Idea.</b> pass path + [val] down; a leaf with remaining == val records it.</p>

<ol><li>path = path + [val].</li><li>Leaf and remain == val → record.</li><li>Recurse with remain − val.</li></ol>

```swift
func pathSum(_ root: TreeNode?, _ targetSum: Int) -> [[Int]] {
    var result: [[Int]] = []
    func dfs(_ node: TreeNode?, _ remain: Int, _ path: [Int]) {
        guard let node = node else { return }
        let path = path + [node.val]
        if node.left == nil && node.right == nil {
            if remain == node.val { result.append(path) }
            return
        }
        dfs(node.left, remain - node.val, path)
        dfs(node.right, remain - node.val, path)
    }
    dfs(root, targetSum, [])
    return result
}
```

<p class="dsa-note">Every call allocates a new array.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Shared path with backtracking" time="O(n · h)" space="O(h)" >}}
<p><b>Idea.</b> one path array: append on entry, remove on exit; copy only when recording.</p>

<ol><li>Append; defer removeLast.</li><li>Leaf check; recurse.</li></ol>

```swift
func pathSum(_ root: TreeNode?, _ targetSum: Int) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    func dfs(_ node: TreeNode?, _ remain: Int) {
        guard let node = node else { return }
        path.append(node.val)
        defer { path.removeLast() }
        let left = remain - node.val
        if node.left == nil && node.right == nil {
            if left == 0 { result.append(path) }
            return
        }
        dfs(node.left, left)
        dfs(node.right, left)
    }
    dfs(root, targetSum)
    return result
}
```

<p class="dsa-note">Output copies are the only big cost.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Path</th><th>Remaining</th><th>Leaf?</th></tr></thead><tbody><tr><td>5 4 11</td><td>2</td><td>no</td></tr><tr><td>5 4 11 7</td><td>−5</td><td>yes ✗</td></tr><tr><td>5 4 11 2</td><td>0</td><td>yes ✓</td></tr><tr class="hit"><td>5 8 4 5</td><td>0</td><td>yes ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Copy per call</td><td>O(n · h)</td><td>O(n · h)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Backtracking</td><td>O(n · h)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Root-to-leaf paths with a sum → <b>remaining target down</b>, path backtracked.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty tree · negative values · target at the root only (not a leaf).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#112 Path Sum · <a href="/notes/dsa/binary-tree/path-sum-iii/">#437 Path Sum III</a> · <a href="/notes/dsa/binary-tree/binary-tree-paths/">#257 Binary Tree Paths</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>append; remain −= val; leaf with 0 → record copy; recurse; removeLast.</p></div></div>
