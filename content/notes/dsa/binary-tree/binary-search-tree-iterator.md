---
{
 "title": "Binary Search Tree Iterator",
 "lc": 173,
 "difficulty": "Medium",
 "tags": [
  "Design",
  "Inorder",
  "Stack"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Inorder property",
 "weight": 54,
 "technique": "The inorder loop, paused between calls",
 "description": "Build an iterator over a BST in ascending order: next() returns the next value, hasNext() whether one remains.",
 "problem": [
  "Build an iterator over a BST in ascending order: next() returns the next value, hasNext() whether one remains.",
  "Take the iterative inorder loop and pause it between calls: the stack holds the path of nodes still waiting to be visited."
 ],
 "constraints": [
  "Up to 10⁵ nodes and calls.",
  "Follow-up: O(1) average time and O(h) memory."
 ],
 "example": "[7,3,15,null,null,9,20]\nnext → 3, next → 7, hasNext → true\nnext → 9, 15, 20; hasNext → false",
 "exampleNote": "Values come out sorted.",
 "approachCount": 2,
 "best": {
  "time": "O(1) amortised",
  "space": "O(h)"
 },
 "prev": {
  "title": "Kth Smallest Element in a BST",
  "url": "/notes/dsa/binary-tree/kth-smallest-element-in-a-bst/"
 },
 "next": {
  "title": "Recover Binary Search Tree",
  "url": "/notes/dsa/binary-tree/recover-binary-search-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Flatten into an array" time="O(n) init, O(1) calls" space="O(n)" >}}
<p><b>Idea.</b> do a full inorder up front, then walk an index.</p>

<ol><li>init: inorder into vals.</li><li>next: vals[i]; i += 1.</li></ol>

```swift
class BSTIterator {
    private var vals: [Int] = [], i = 0
    init(_ root: TreeNode?) {
        func inorder(_ n: TreeNode?) {
            guard let n = n else { return }
            inorder(n.left); vals.append(n.val); inorder(n.right)
        }
        inorder(root)
    }
    func next() -> Int { i += 1; return vals[i - 1] }
    func hasNext() -> Bool { i < vals.count }
}
```

<p class="dsa-note">Fast calls, but O(n) memory.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Controlled stack of the left spine" time="O(1) amortised" space="O(h)" >}}
<p><b>Idea.</b> the stack holds nodes whose left side is done. next() pops one, then pushes the left spine of its right child.</p>

<ol><li>init: pushLeft(root).</li><li>next: pop n; pushLeft(n.right); return n.val.</li><li>hasNext: stack not empty.</li></ol>

```swift
class BSTIterator {
    private var stack: [TreeNode] = []
    init(_ root: TreeNode?) { pushLeft(root) }
    func next() -> Int {
        let n = stack.removeLast()
        pushLeft(n.right)  // its right side comes next
        return n.val
    }
    func hasNext() -> Bool { !stack.isEmpty }
    private func pushLeft(_ node: TreeNode?) {
        var cur = node
        while let n = cur { stack.append(n); cur = n.left }
    }
}
```

<p class="dsa-note">Each node is pushed and popped once over the whole iteration.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[7,3,15,null,null,9,20]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Returns</th><th>Stack after</th></tr></thead><tbody><tr><td>init</td><td></td><td>7 3</td></tr><tr><td>next</td><td>3</td><td>7</td></tr><tr class="hit"><td>next</td><td>7</td><td>15 9</td></tr><tr><td>next</td><td>9</td><td>15</td></tr><tr><td>next</td><td>15</td><td>20</td></tr><tr><td>next</td><td>20</td><td>empty ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Flatten</td><td>O(1) / call</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Left-spine stack</td><td>O(1) amortised</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Lazy / step-by-step inorder → keep the <b>left spine</b> on a stack.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · right-only chain · many hasNext calls.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/binary-tree-inorder-traversal/">#94 Inorder Traversal</a> · <a href="/notes/dsa/binary-tree/kth-smallest-element-in-a-bst/">#230 Kth Smallest Element in a BST</a> · <a href="/notes/dsa/binary-tree/two-sum-iv-input-is-a-bst/">#653 Two Sum IV</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>pushLeft(root); next: pop, pushLeft(popped.right).</p></div></div>
