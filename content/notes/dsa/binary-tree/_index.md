---
{
 "title": "Binary Tree",
 "layout": "dsa-chapter",
 "chapterNum": "17",
 "hue": "green",
 "lead": "Almost every tree problem is one of two DFS shapes. Top-down: pass state to the children (depth, path, running sum, bounds). Bottom-up: combine what the children return (height, size, best arm), often recording a global best on the side. Add BFS for anything per level, and the BST rule (left < node < right, inorder is sorted) for search trees. Swift's TreeNode is a class: compare nodes with === , key dictionaries by ObjectIdentifier .",
 "subtopics": [
  {
   "name": "Traversals",
   "id": "traversals",
   "count": 3
  },
  {
   "name": "Top-down DFS (pass state down)",
   "id": "top-down-dfs-pass-state-down",
   "count": 10
  },
  {
   "name": "Bottom-up DFS (return info up)",
   "id": "bottom-up-dfs-return-info-up",
   "count": 11
  },
  {
   "name": "BFS and level order",
   "id": "bfs-and-level-order",
   "count": 9
  },
  {
   "name": "Paths, views and LCA",
   "id": "paths-views-and-lca",
   "count": 4
  },
  {
   "name": "Construction and serialization",
   "id": "construction-and-serialization",
   "count": 5
  },
  {
   "name": "Basic BST operations",
   "id": "basic-bst-operations",
   "count": 7
  },
  {
   "name": "Inorder property",
   "id": "inorder-property",
   "count": 8
  },
  {
   "name": "Navigation and construction",
   "id": "navigation-and-construction",
   "count": 7
  },
  {
   "name": "Ordered set applications",
   "id": "ordered-set-applications",
   "count": 3
  }
 ],
 "count": 67,
 "description": "Almost every tree problem is one of two DFS shapes. Top-down: pass state to the children (depth, path, running sum, bounds). Bottom-up: combine what the ch",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Traversals" id="traversals" ids="binary-tree-preorder-traversal,binary-tree-inorder-traversal,binary-tree-postorder-traversal" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>visit every node in preorder, inorder or postorder.</p></div><div><span class="t-label">Core move</span><p>recursion, an explicit stack, or Morris threads for O(1) memory.</p></div></div>

```swift {title="Template"}
public class TreeNode {  // LeetCode's
    public var val: Int
    public var left: TreeNode?
    public var right: TreeNode?
    public init(_ val: Int) {
        self.val = val
    }
}
```
{{< /pattern >}}

{{< pattern n="2" name="Top-down DFS (pass state down)" id="top-down-dfs-pass-state-down" ids="maximum-depth-of-binary-tree,same-tree,symmetric-tree,binary-tree-paths,sum-of-left-leaves,path-sum-ii,sum-root-to-leaf-numbers,count-good-nodes-in-binary-tree,maximum-difference-between-node-and-ancestor,path-sum-iii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a node's answer depends on its ancestors: depth, the path so far, the max / min above it, a running sum.</p></div><div><span class="t-label">Core move</span><p>pass that state as parameters; act at leaves (or at every node); undo shared state when backtracking.</p></div></div>

```swift {title="Template"}
func dfs(_ n: TreeNode?, _ state: S) {
    guard let n = n else { return }
    let s = update(state, n.val)
    if isLeaf(n) { record(s) }
    dfs(n.left, s)
    dfs(n.right, s)
}
```
{{< /pattern >}}

{{< pattern n="3" name="Bottom-up DFS (return info up)" id="bottom-up-dfs-return-info-up" ids="invert-binary-tree,balanced-binary-tree,diameter-of-binary-tree,subtree-of-another-tree,count-complete-tree-nodes,longest-univalue-path,distribute-coins-in-binary-tree,find-duplicate-subtrees,delete-nodes-and-return-forest,flatten-binary-tree-to-linked-list,binary-tree-maximum-path-sum" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a node needs results from both children: heights, sizes, best arms, "is it valid?".</p></div><div><span class="t-label">Core move</span><p>return what the parent can use; record a global best (like left + right) on the side; use a sentinel for failure.</p></div></div>

```swift {title="Template"}
var best = 0
func dfs(_ n: TreeNode?) -> Int {
    guard let n = n else { return 0 }
    let l = dfs(n.left), r = dfs(n.right)
    best = max(best, l + r)  // through n
    return 1 + max(l, r)  // for parent
}
```
{{< /pattern >}}

{{< pattern n="4" name="BFS and level order" id="bfs-and-level-order" ids="average-of-levels-in-binary-tree,binary-tree-level-order-traversal,binary-tree-right-side-view,binary-tree-zigzag-level-order-traversal,populating-next-right-pointers-in-each-node,populating-next-right-pointers-in-each-node-ii,maximum-width-of-binary-tree,binary-tree-vertical-order-traversal,check-completeness-of-a-binary-tree" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>anything per level: averages, views, zigzag, links between neighbours, widths, completeness.</p></div><div><span class="t-label">Core move</span><p>keep the current level as an array and replace it with its children each round.</p></div></div>

```swift {title="Template"}
var level = root.map { [$0] } ?? []
while !level.isEmpty {
    process(level)
    level = level
        .flatMap { [$0.left, $0.right] }
        .compactMap { $0 }
}
```
{{< /pattern >}}

{{< pattern n="5" name="Paths, views and LCA" id="paths-views-and-lca" ids="lowest-common-ancestor-of-a-binary-tree,all-nodes-distance-k-in-binary-tree,step-by-step-directions-from-a-binary-tree-node-to-another,boundary-of-binary-tree" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>two nodes and the path between them, distances that go upward, or the outline of the tree.</p></div><div><span class="t-label">Core move</span><p>LCA by returning p / q upward; root paths with a common prefix; parent links to walk up.</p></div></div>

```swift {title="Template"}
func lca(_ n: TreeNode?) -> TreeNode? {
    guard let n = n, n !== p, n !== q
        else { return n }
    let l = lca(n.left), r = lca(n.right)
    if l != nil && r != nil { return n }
    return l ?? r
}
```
{{< /pattern >}}

{{< pattern n="6" name="Construction and serialization" id="construction-and-serialization" ids="construct-binary-tree-from-preorder-and-inorder-traversal,construct-binary-tree-from-inorder-and-postorder-traversal,maximum-binary-tree,construct-quad-tree,serialize-and-deserialize-binary-tree" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>rebuild a tree from traversals or a rule, or turn it into a string and back.</p></div><div><span class="t-label">Core move</span><p>the root comes from preorder (or the back of postorder, or the max); inorder positions split left from right; write markers for nil.</p></div></div>

```swift {title="Template"}
func build(_ lo: Int, _ hi: Int)
    -> TreeNode? {
    guard lo <= hi else { return nil }
    let root = TreeNode(pre[p]); p += 1
    let mid = index[root.val]!
    root.left = build(lo, mid - 1)
    root.right = build(mid + 1, hi)
    return root
}
```
{{< /pattern >}}

{{< pattern n="7" name="Basic BST operations" id="basic-bst-operations" ids="search-in-a-binary-search-tree,closest-binary-search-tree-value,range-sum-of-bst,two-sum-iv-input-is-a-bst,insert-into-a-binary-search-tree,delete-node-in-a-bst,trim-a-binary-search-tree" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>search, insert, delete or range work in a binary search tree.</p></div><div><span class="t-label">Core move</span><p>one comparison per level picks a side; out-of-range subtrees can be skipped whole.</p></div></div>

```swift {title="Template"}
var cur = root
while let n = cur, n.val != key {
    cur = key < n.val ? n.left : n.right
}
// insert: attach where cur became nil
```
{{< /pattern >}}

{{< pattern n="8" name="Inorder property" id="inorder-property" ids="minimum-distance-between-bst-nodes,minimum-absolute-difference-in-bst,validate-binary-search-tree,kth-smallest-element-in-a-bst,binary-search-tree-iterator,recover-binary-search-tree,inorder-successor-in-bst,inorder-successor-in-bst-ii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>sorted order in a BST: neighbours, k-th, validity, iterators, successors.</p></div><div><span class="t-label">Core move</span><p>inorder visits values in increasing order; compare with prev, count, or pause with a stack.</p></div></div>

```swift {title="Template"}
var prev: Int? = nil
func inorder(_ n: TreeNode?) {
    guard let n = n else { return }
    inorder(n.left)
    if let p = prev { use(p, n.val) }
    prev = n.val
    inorder(n.right)
}
```
{{< /pattern >}}

{{< pattern n="9" name="Navigation and construction" id="navigation-and-construction" ids="convert-sorted-array-to-binary-search-tree,lowest-common-ancestor-of-a-binary-search-tree,convert-sorted-list-to-binary-search-tree,construct-binary-search-tree-from-preorder-traversal,balance-a-binary-search-tree,convert-binary-search-tree-to-sorted-doubly-linked-list,largest-bst-subtree" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>build a balanced BST, walk to an LCA, or convert a BST into another shape.</p></div><div><span class="t-label">Core move</span><p>middle element as root; walk down until p and q split; build in inorder; return summaries bottom-up.</p></div></div>

```swift {title="Template"}
func build(_ lo: Int, _ hi: Int)
    -> TreeNode? {
    guard lo <= hi else { return nil }
    let mid = (lo + hi) / 2
    let n = TreeNode(a[mid])
    n.left = build(lo, mid - 1)
    n.right = build(mid + 1, hi)
    return n
}
```
{{< /pattern >}}

{{< pattern n="10" name="Ordered set applications" id="ordered-set-applications" ids="my-calendar-i,my-calendar-ii,stock-price-fluctuation" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>keep items sorted while inserting: intervals, prices, "the neighbour just before / after".</p></div><div><span class="t-label">Core move</span><p>Swift has no TreeMap: a sorted array + binary search (O(log n) find, O(n) insert), or a sweep over sorted keys.</p></div></div>

```swift {title="Template"}
func lowerBound(_ x: Int) -> Int {
    var lo = 0, hi = a.count
    while lo < hi {
        let mid = (lo + hi) / 2
        if a[mid] < x { lo = mid + 1 }
        else { hi = mid }
    }
    return lo  // insert(x, at: lo)
}
```
{{< /pattern >}}
