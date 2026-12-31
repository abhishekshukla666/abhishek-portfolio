---
{
 "title": "Check Completeness of a Binary Tree",
 "lc": 958,
 "difficulty": "Medium",
 "tags": [
  "BFS",
  "Heap indices"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "BFS and level order",
 "weight": 33,
 "technique": "No node may come after a gap",
 "description": "Return whether the tree is complete: every level full except possibly the last, whose nodes are packed to the left.",
 "problem": [
  "Return whether the tree is complete: every level full except possibly the last, whose nodes are packed to the left.",
  "In BFS order (including empty children), a complete tree's nodes all come before its first gap. Equivalently, its heap indices are exactly 1…n."
 ],
 "constraints": [
  "1 ≤ n ≤ 100."
 ],
 "example": "[1,2,3,4,5,6]       → true\n[1,2,3,4,5,null,7]  → false",
 "exampleNote": "In the second, 7 appears after a gap.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(width)"
 },
 "prev": {
  "title": "Binary Tree Vertical Order Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-vertical-order-traversal/"
 },
 "next": {
  "title": "Lowest Common Ancestor of a Binary Tree",
  "url": "/notes/dsa/binary-tree/lowest-common-ancestor-of-a-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Heap indices must all be ≤ n" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> number nodes 1, 2, 3… as in a heap (children 2i, 2i + 1). A tree with n nodes is complete exactly when no index exceeds n.</p>

<ol><li>n = count(root).</li><li>fits(node, i): i ≤ n and both children fit.</li></ol>

```swift
func isCompleteTree(_ root: TreeNode?) -> Bool {
    func count(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        return 1 + count(n.left) + count(n.right)
    }
    let total = count(root)
    func fits(_ n: TreeNode?, _ i: Int) -> Bool {  // 1-based index
        guard let n = n else { return true }
        return i <= total && fits(n.left, 2 * i)
            && fits(n.right, 2 * i + 1)
    }
    return fits(root, 1)
}
```

<p class="dsa-note">Indices stop growing as soon as one exceeds n, so no overflow.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS: no node after the first gap" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> enqueue children even when nil. Once a nil has been dequeued, any later real node means the tree isn't complete.</p>

<ol><li>Dequeue; nil → seenGap = true.</li><li>Real node after a gap → false.</li><li>Enqueue both children.</li></ol>

```swift
func isCompleteTree(_ root: TreeNode?) -> Bool {
    var q: [TreeNode?] = [root], head = 0, seenGap = false
    while head < q.count {
        let node = q[head]; head += 1
        guard let n = node else { seenGap = true; continue }
        if seenGap { return false }  // a node after a gap
        q.append(n.left)
        q.append(n.right)
    }
    return true
}
```

<p class="dsa-note">Reads like the definition.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,3,4,5,null,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Dequeued</th><th>seenGap</th><th>Result</th></tr></thead><tbody><tr><td>1, 2, 3, 4, 5</td><td>false</td><td></td></tr><tr><td>nil (3's left)</td><td>true</td><td></td></tr><tr class="hit"><td>7</td><td>true</td><td>false ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Heap indices</td><td>O(n)</td><td>O(h)</td><td>Recursive</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS gap check</td><td>O(n)</td><td>O(width)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Complete" (heap-shaped) → <b>BFS: nothing after a gap</b>, or indices 1…n.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · last level partly filled · perfect tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/count-complete-tree-nodes/">#222 Count Complete Tree Nodes</a> · <a href="/notes/dsa/binary-tree/maximum-width-of-binary-tree/">#662 Maximum Width of Binary Tree</a> · #919 Complete Binary Tree Inserter</p></div><div class="tk hue-green"><span class="num">In one line</span><p>BFS with nils; after the first nil, any real node → false.</p></div></div>
