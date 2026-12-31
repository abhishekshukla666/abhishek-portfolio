---
{
 "title": "Maximum Binary Tree",
 "lc": 654,
 "difficulty": "Medium",
 "tags": [
  "Divide and conquer",
  "Monotonic stack"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Construction and serialization",
 "weight": 40,
 "technique": "Max is the root; or a decreasing stack",
 "description": "Build a tree from distinct numbers: the root is the maximum, its left subtree is built from the values to its left, its right subtree from the values to it",
 "problem": [
  "Build a tree from distinct numbers: the root is the maximum, its left subtree is built from the values to its left, its right subtree from the values to its right, recursively.",
  "Recursion follows the definition. A decreasing stack builds it in one pass: a new value adopts the largest smaller node it pops as its left child, and becomes the right child of the node left on the stack."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; values distinct."
 ],
 "example": "[3,2,1,6,0,5]\n→ [6,3,5,null,2,0,null,null,1]",
 "exampleNote": "6 is the root; [3, 2, 1] builds its left subtree.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Construct Binary Tree from Inorder and Postorder Traversal",
  "url": "/notes/dsa/binary-tree/construct-binary-tree-from-inorder-and-postorder-traversal/"
 },
 "next": {
  "title": "Construct Quad Tree",
  "url": "/notes/dsa/binary-tree/construct-quad-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion: find the max, split" time="O(n²) worst" space="O(n)" >}}
<p><b>Idea.</b> exactly the definition.</p>

<ol><li>m = index of the max in [lo, hi).</li><li>left = build(lo, m), right = build(m + 1, hi).</li></ol>

```swift
func constructMaximumBinaryTree(_ nums: [Int]) -> TreeNode? {
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {  // lo..<hi
        guard lo < hi else { return nil }
        let m = (lo..<hi).max { nums[$0] < nums[$1] }!
        let root = TreeNode(nums[m])
        root.left = build(lo, m)
        root.right = build(m + 1, hi)
        return root
    }
    return build(0, nums.count)
}
```

<p class="dsa-note">Sorted input makes every split one-sided.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Decreasing stack of nodes" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the stack holds the right spine (values decreasing). A new node pops every smaller node; the last one popped (the largest of them) becomes its left child. Then it becomes the right child of whatever is left on top.</p>

<ol><li>Pop smaller; last popped → node.left.</li><li>stack.last?.right = node.</li><li>Push node; answer = stack.first.</li></ol>

```swift
func constructMaximumBinaryTree(_ nums: [Int]) -> TreeNode? {
    var stack: [TreeNode] = []  // right spine, values falling
    for x in nums {
        let node = TreeNode(x)
        var last: TreeNode? = nil
        while let top = stack.last, top.val < x {
            last = stack.removeLast()
        }
        node.left = last  // the biggest smaller node so far
        stack.last?.right = node
        stack.append(node)
    }
    return stack.first
}
```

<p class="dsa-note">Each node is pushed and popped once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,2,1,6,0,5]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Popped → left</th><th>Becomes right of</th><th>Stack</th></tr></thead><tbody><tr><td>3</td><td></td><td></td><td>3</td></tr><tr><td>2</td><td></td><td>3</td><td>3 2</td></tr><tr><td>1</td><td></td><td>2</td><td>3 2 1</td></tr><tr class="hit"><td>6</td><td>1, 2, 3 → left = 3</td><td></td><td>6</td></tr><tr><td>0</td><td></td><td>6</td><td>6 0</td></tr><tr><td>5</td><td>0 → left = 0</td><td>6</td><td>6 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(n²)</td><td>O(n)</td><td>Definition</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Monotonic stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Tree defined by "the max is the root" (a Cartesian tree) → <b>decreasing stack</b> of nodes.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Sorted ascending (left chain) · descending (right chain) · single value.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#998 Maximum Binary Tree II · <a href="/notes/dsa/stacks/largest-rectangle-in-histogram/">#84 Largest Rectangle in Histogram</a> · <a href="/notes/dsa/binary-tree/construct-binary-search-tree-from-preorder-traversal/">#1008 BST from Preorder</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Pop smaller (last popped → left); stack.last?.right = node; push.</p></div></div>
