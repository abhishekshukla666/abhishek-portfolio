---
{
 "title": "Lowest Common Ancestor of a Binary Tree",
 "lc": 236,
 "difficulty": "Medium",
 "tags": [
  "DFS",
  "Bottom-up"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Paths, views and LCA",
 "weight": 34,
 "technique": "The node where p and q split sides",
 "description": "Return the lowest node that has both p and q as descendants (a node counts as its own descendant).",
 "problem": [
  "Return the lowest node that has both p and q as descendants (a node counts as its own descendant).",
  "Search both subtrees. If p is found on one side and q on the other, this node is where their paths split: the LCA. If both are on one side, the answer is down there."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; p ≠ q; both exist; values distinct."
 ],
 "example": "[3,5,1,6,2,0,8,null,null,7,4]\np = 5, q = 1 → 3\np = 5, q = 4 → 5",
 "exampleNote": "5 is an ancestor of 4, so it's the LCA itself.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Check Completeness of a Binary Tree",
  "url": "/notes/dsa/binary-tree/check-completeness-of-a-binary-tree/"
 },
 "next": {
  "title": "All Nodes Distance K in Binary Tree",
  "url": "/notes/dsa/binary-tree/all-nodes-distance-k-in-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Parent pointers + ancestor set" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> record every node's parent; collect p's ancestors; walk up from q until you hit one.</p>

<ol><li>DFS to fill parent.</li><li>Ancestors of p into a Set.</li><li>Climb from q until in the Set.</li></ol>

```swift
func lowestCommonAncestor(_ root: TreeNode?, _ p: TreeNode?,
                          _ q: TreeNode?) -> TreeNode? {
    var parent: [ObjectIdentifier: TreeNode] = [:]
    var stack = [root!]
    while let n = stack.popLast() {
        for c in [n.left, n.right].compactMap({ $0 }) {
            parent[ObjectIdentifier(c)] = n; stack.append(c)
        }
    }
    var ancestors = Set<ObjectIdentifier>(), a = p
    while let x = a {
        ancestors.insert(ObjectIdentifier(x))
        a = parent[ObjectIdentifier(x)]
    }
    var b = q
    while let y = b, !ancestors.contains(ObjectIdentifier(y)) {
        b = parent[ObjectIdentifier(y)]
    }
    return b
}
```

<p class="dsa-note">Classes are keyed by ObjectIdentifier.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Recursive split detection" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> return p or q when you reach them (or nil). If both sides return something, this node is the LCA; otherwise pass up whichever side found something.</p>

<ol><li>nil, p or q → return it.</li><li>l = left, r = right.</li><li>Both non-nil → root; else l ?? r.</li></ol>

```swift
func lowestCommonAncestor(_ root: TreeNode?, _ p: TreeNode?,
                          _ q: TreeNode?) -> TreeNode? {
    guard let root = root, root !== p, root !== q else {
        return root  // nil, p or q
    }
    let l = lowestCommonAncestor(root.left, p, q)
    let r = lowestCommonAncestor(root.right, p, q)
    if l != nil && r != nil { return root }  // split here
    return l ?? r
}
```

<p class="dsa-note">Stopping at p is right even if q is below it: p is then the LCA.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">p = 5, q = 1 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>l</th><th>r</th><th>Returns</th></tr></thead><tbody><tr><td>5</td><td>—</td><td>—</td><td>5 (it's p)</td></tr><tr><td>1</td><td>—</td><td>—</td><td>1 (it's q)</td></tr><tr class="hit"><td>3</td><td>5</td><td>1</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Parents + set</td><td>O(n)</td><td>O(n)</td><td>Many queries</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Recursive split</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Lowest common ancestor → return p / q upward; <b>both sides non-nil</b> = LCA.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>p ancestor of q · p and q siblings · root is the LCA.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/lowest-common-ancestor-of-a-binary-search-tree/">#235 LCA of a Binary Search Tree</a> · #1650 LCA of a Binary Tree III · <a href="/notes/dsa/binary-tree/step-by-step-directions-from-a-binary-tree-node-to-another/">#2096 Step-By-Step Directions</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>if root is nil / p / q return it; l, r = recurse; both → root; else l ?? r.</p></div></div>
