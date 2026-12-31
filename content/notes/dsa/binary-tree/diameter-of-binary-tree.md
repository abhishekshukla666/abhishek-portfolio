---
{
 "title": "Diameter of Binary Tree",
 "lc": 543,
 "difficulty": "Easy",
 "tags": [
  "Bottom-up DFS",
  "Global best"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 16,
 "technique": "Return height, update best with l + r",
 "description": "Return the length (in edges) of the longest path between any two nodes. It may not pass through the root.",
 "problem": [
  "Return the length (in edges) of the longest path between any two nodes. It may not pass through the root.",
  "Every path has one highest node. Through that node, the path's length is height(left) + height(right). One DFS returns heights and updates the best on the way up."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴."
 ],
 "example": "[1,2,3,4,5] → 3\n[1,2]       → 1",
 "exampleNote": "4 → 2 → 1 → 3 has 3 edges.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Balanced Binary Tree",
  "url": "/notes/dsa/binary-tree/balanced-binary-tree/"
 },
 "next": {
  "title": "Subtree of Another Tree",
  "url": "/notes/dsa/binary-tree/subtree-of-another-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Heights computed separately at every node" time="O(n²) worst" space="O(h)" >}}
<p><b>Idea.</b> diameter = max over nodes of height(left) + height(right), each computed from scratch.</p>

<ol><li>For each node: through = h(left) + h(right).</li><li>Max with the children's diameters.</li></ol>

```swift
func diameterOfBinaryTree(_ root: TreeNode?) -> Int {
    func height(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        return 1 + max(height(n.left), height(n.right))
    }
    guard let root = root else { return 0 }
    return max(height(root.left) + height(root.right),
               diameterOfBinaryTree(root.left),
               diameterOfBinaryTree(root.right))
}
```

<p class="dsa-note">Recomputes heights for every ancestor.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One DFS: return height, record l + r" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> height(node) returns 1 + max(l, r) to its parent, and on the side updates best with l + r, the longest path through this node.</p>

<ol><li>nil → 0.</li><li>best = max(best, l + r).</li><li>Return 1 + max(l, r).</li></ol>

```swift
func diameterOfBinaryTree(_ root: TreeNode?) -> Int {
    var best = 0
    func height(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        let l = height(n.left), r = height(n.right)
        best = max(best, l + r)  // path through n
        return 1 + max(l, r)  // what the parent can extend
    }
    _ = height(root)
    return best
}
```

<p class="dsa-note">"Return one thing, record another" is the core bottom-up trick.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,3,4,5]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>l, r</th><th>best</th><th>Returns</th></tr></thead><tbody><tr><td>4, 5</td><td>0, 0</td><td>0</td><td>1</td></tr><tr><td>2</td><td>1, 1</td><td>2</td><td>2</td></tr><tr><td>3</td><td>0, 0</td><td>2</td><td>1</td></tr><tr class="hit"><td>1</td><td>2, 1</td><td>3 ✓</td><td>3</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Separate heights</td><td>O(n²)</td><td>O(h)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One DFS</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest path anywhere in a tree → <b>return the best arm, record left + right</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node (0) · path not through the root · chain.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-maximum-path-sum/">#124 Binary Tree Maximum Path Sum</a> · <a href="/notes/dsa/binary-tree/longest-univalue-path/">#687 Longest Univalue Path</a> · #1522 Diameter of N-Ary Tree</p></div><div class="tk hue-green"><span class="num">In one line</span><p>l, r = heights; best = max(best, l + r); return 1 + max(l, r).</p></div></div>
