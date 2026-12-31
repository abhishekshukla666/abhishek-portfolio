---
{
 "title": "Sum Root to Leaf Numbers",
 "lc": 129,
 "difficulty": "Medium",
 "tags": [
  "DFS",
  "Number building"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 10,
 "technique": "num = num · 10 + val going down",
 "description": "Each root-to-leaf path spells a number (digits 0–9). Return the sum of those numbers.",
 "problem": [
  "Each root-to-leaf path spells a number (digits 0–9). Return the sum of those numbers.",
  "Carry the number built so far: moving to a child appends its digit, num · 10 + val."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; depth ≤ 10, so numbers fit in 32 bits."
 ],
 "example": "[1,2,3]       → 12 + 13 = 25\n[4,9,0,5,1]   → 495 + 491 + 40 = 1026",
 "exampleNote": "The 0 child of 4 makes the number 40.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Path Sum II",
  "url": "/notes/dsa/binary-tree/path-sum-ii/"
 },
 "next": {
  "title": "Count Good Nodes in Binary Tree",
  "url": "/notes/dsa/binary-tree/count-good-nodes-in-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Stack of (node, number)" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> iterative DFS carrying each node's number; leaves add theirs to the total.</p>

<ol><li>Push (root, root.val).</li><li>Leaf → total += num.</li><li>Push children with num · 10 + child.</li></ol>

```swift
func sumNumbers(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    var stack = [(root, root.val)], total = 0
    while let (node, num) = stack.popLast() {
        if node.left == nil && node.right == nil { total += num }
        for child in [node.left, node.right].compactMap({ $0 }) {
            stack.append((child, num * 10 + child.val))
        }
    }
    return total
}
```

<p class="dsa-note">No recursion.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Recursion returning the subtree's sum" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> dfs(node, num) returns the sum of all numbers in node's subtree, given the prefix num.</p>

<ol><li>num = num · 10 + val.</li><li>Leaf → num.</li><li>Else dfs(left) + dfs(right).</li></ol>

```swift
func sumNumbers(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?, _ num: Int) -> Int {
        guard let node = node else { return 0 }
        let num = num * 10 + node.val
        if node.left == nil && node.right == nil { return num }
        return dfs(node.left, num) + dfs(node.right, num)
    }
    return dfs(root, 0)
}
```

<p class="dsa-note">State goes down (num), the answer comes up (sum).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[4,9,0,5,1]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>num</th><th>Returns</th></tr></thead><tbody><tr><td>5</td><td>495</td><td>495</td></tr><tr><td>1</td><td>491</td><td>491</td></tr><tr><td>9</td><td>49</td><td>986</td></tr><tr><td>0</td><td>40</td><td>40</td></tr><tr class="hit"><td>4</td><td>4</td><td>1026 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Stack</td><td>O(n)</td><td>O(h)</td><td>Iterative</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Recursion</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A value that <b>accumulates along the path</b> → pass it as a parameter.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · zeros on the path · one-sided trees.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-paths/">#257 Binary Tree Paths</a> · #112 Path Sum · #1022 Sum of Root To Leaf Binary Numbers</p></div><div class="tk hue-green"><span class="num">In one line</span><p>num = num · 10 + val; leaf → num; else dfs(left, num) + dfs(right, num).</p></div></div>
