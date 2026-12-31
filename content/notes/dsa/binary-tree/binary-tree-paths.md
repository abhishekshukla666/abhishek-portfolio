---
{
 "title": "Binary Tree Paths",
 "lc": 257,
 "difficulty": "Easy",
 "tags": [
  "DFS",
  "Backtracking"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 7,
 "technique": "Carry the path down; record at leaves",
 "description": "Return every root-to-leaf path as a string like \"1->2->5\".",
 "problem": [
  "Return every root-to-leaf path as a string like \"1->2->5\".",
  "Top-down: each call knows the path from the root to itself. A leaf turns that path into an answer."
 ],
 "constraints": [
  "1 ≤ n ≤ 100."
 ],
 "example": "[1,2,3,null,5]\n→ [\"1->2->5\", \"1->3\"]\n[1] → [\"1\"]",
 "exampleNote": "A node with one child is not a leaf.",
 "approachCount": 2,
 "best": {
  "time": "O(n · h)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Symmetric Tree",
  "url": "/notes/dsa/binary-tree/symmetric-tree/"
 },
 "next": {
  "title": "Sum of Left Leaves",
  "url": "/notes/dsa/binary-tree/sum-of-left-leaves/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Pass a new string to each call" time="O(n · h)" space="O(n · h)" >}}
<p><b>Idea.</b> build path + "->" + val for the child call; at a leaf, record it.</p>

<ol><li>path = parent's path + val.</li><li>Leaf → record; else recurse into existing children.</li></ol>

```swift
func binaryTreePaths(_ root: TreeNode?) -> [String] {
    var result: [String] = []
    func dfs(_ node: TreeNode, _ path: String) {
        let path = path.isEmpty ? "\(node.val)" : path + "->\(node.val)"
        if node.left == nil && node.right == nil {
            result.append(path); return
        }
        if let l = node.left { dfs(l, path) }
        if let r = node.right { dfs(r, path) }
    }
    if let root = root { dfs(root, "") }
    return result
}
```

<p class="dsa-note">Each call creates its own string copy.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Shared value path + backtracking" time="O(n · h)" space="O(h)" >}}
<p><b>Idea.</b> keep one array of values; push on the way down, pop on the way back, and join only at leaves.</p>

<ol><li>Append val.</li><li>Leaf → join with "->".</li><li>Recurse; removeLast.</li></ol>

```swift
func binaryTreePaths(_ root: TreeNode?) -> [String] {
    var result: [String] = [], path: [Int] = []
    func dfs(_ node: TreeNode?) {
        guard let node = node else { return }
        path.append(node.val)
        defer { path.removeLast() }  // backtrack
        if node.left == nil && node.right == nil {
            result.append(path.map(String.init)
                              .joined(separator: "->"))
            return
        }
        dfs(node.left)
        dfs(node.right)
    }
    dfs(root)
    return result
}
```

<p class="dsa-note">Strings are built only for the answers.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,3,null,5]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Visit</th><th>path</th><th>Recorded</th></tr></thead><tbody><tr><td>1</td><td>1</td><td></td></tr><tr><td>2</td><td>1 2</td><td></td></tr><tr><td>5 (leaf)</td><td>1 2 5</td><td>1->2->5</td></tr><tr class="hit"><td>3 (leaf)</td><td>1 3</td><td>1->3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>String per call</td><td>O(n · h)</td><td>O(n · h)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Shared path</td><td>O(n · h)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Root-to-leaf paths → carry the path <b>down</b>, act at <b>leaves</b>, undo on the way back.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · nodes with one child · negative values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/path-sum-ii/">#113 Path Sum II</a> · <a href="/notes/dsa/binary-tree/sum-root-to-leaf-numbers/">#129 Sum Root to Leaf Numbers</a> · #988 Smallest String Starting From Leaf</p></div><div class="tk hue-green"><span class="num">In one line</span><p>append val; leaf → record joined path; recurse; removeLast.</p></div></div>
