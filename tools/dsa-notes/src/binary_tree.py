# Topic 17 · Binary Tree — recovered. Overview text from the B5 book; problems from the tested part files.
import tr_a, tr_b, tr_c

TOPIC = {
 "num": "17",
 "name": "Binary Tree",
 "slug": "binarytree",
 "lead": "Almost every tree problem is one of two DFS shapes. Top-down: pass state to the children (depth, path, running sum, bounds). Bottom-up: combine what the children return (height, size, best arm), often recording a global best on the side. Add BFS for anything per level, and the BST rule (left < node < right, inorder is sorted) for search trees. Swift's TreeNode is a class: compare nodes with === , key dictionaries by ObjectIdentifier .",
 "subtopics": [
  {
   "name": "Traversals",
   "spot": "visit every node in preorder, inorder or postorder.",
   "move": "recursion, an explicit stack, or Morris threads for O(1) memory.",
   "template": "public class TreeNode {  // LeetCode's\n    public var val: Int\n    public var left: TreeNode?\n    public var right: TreeNode?\n    public init(_ val: Int) {\n        self.val = val\n    }\n}"
  },
  {
   "name": "Top-down DFS (Pass State Down)",
   "spot": "a node's answer depends on its ancestors: depth, the path so far, the max / min above it, a running sum.",
   "move": "pass that state as parameters; act at leaves (or at every node); undo shared state when backtracking.",
   "template": "func dfs(_ n: TreeNode?, _ state: S) {\n    guard let n = n else { return }\n    let s = update(state, n.val)\n    if isLeaf(n) { record(s) }\n    dfs(n.left, s)\n    dfs(n.right, s)\n}"
  },
  {
   "name": "Bottom-up DFS (Return Info Up)",
   "spot": "a node needs results from both children: heights, sizes, best arms, \"is it valid?\".",
   "move": "return what the parent can use; record a global best (like left + right) on the side; use a sentinel for failure.",
   "template": "var best = 0\nfunc dfs(_ n: TreeNode?) -> Int {\n    guard let n = n else { return 0 }\n    let l = dfs(n.left), r = dfs(n.right)\n    best = max(best, l + r)  // through n\n    return 1 + max(l, r)  // for parent\n}"
  },
  {
   "name": "BFS and Level Order",
   "spot": "anything per level: averages, views, zigzag, links between neighbours, widths, completeness.",
   "move": "keep the current level as an array and replace it with its children each round.",
   "template": "var level = root.map { [$0] } ?? []\nwhile !level.isEmpty {\n    process(level)\n    level = level\n        .flatMap { [$0.left, $0.right] }\n        .compactMap { $0 }\n}"
  },
  {
   "name": "Paths, Views and LCA",
   "spot": "two nodes and the path between them, distances that go upward, or the outline of the tree.",
   "move": "LCA by returning p / q upward; root paths with a common prefix; parent links to walk up.",
   "template": "func lca(_ n: TreeNode?) -> TreeNode? {\n    guard let n = n, n !== p, n !== q\n        else { return n }\n    let l = lca(n.left), r = lca(n.right)\n    if l != nil && r != nil { return n }\n    return l ?? r\n}"
  },
  {
   "name": "Construction and Serialization",
   "spot": "rebuild a tree from traversals or a rule, or turn it into a string and back.",
   "move": "the root comes from preorder (or the back of postorder, or the max); inorder positions split left from right; write markers for nil.",
   "template": "func build(_ lo: Int, _ hi: Int)\n    -> TreeNode? {\n    guard lo <= hi else { return nil }\n    let root = TreeNode(pre[p]); p += 1\n    let mid = index[root.val]!\n    root.left = build(lo, mid - 1)\n    root.right = build(mid + 1, hi)\n    return root\n}"
  },
  {
   "name": "Basic BST Operations",
   "spot": "search, insert, delete or range work in a binary search tree.",
   "move": "one comparison per level picks a side; out-of-range subtrees can be skipped whole.",
   "template": "var cur = root\nwhile let n = cur, n.val != key {\n    cur = key < n.val ? n.left : n.right\n}\n// insert: attach where cur became nil"
  },
  {
   "name": "Inorder Property",
   "spot": "sorted order in a BST: neighbours, k-th, validity, iterators, successors.",
   "move": "inorder visits values in increasing order; compare with prev, count, or pause with a stack.",
   "template": "var prev: Int? = nil\nfunc inorder(_ n: TreeNode?) {\n    guard let n = n else { return }\n    inorder(n.left)\n    if let p = prev { use(p, n.val) }\n    prev = n.val\n    inorder(n.right)\n}"
  },
  {
   "name": "Navigation and Construction",
   "spot": "build a balanced BST, walk to an LCA, or convert a BST into another shape.",
   "move": "middle element as root; walk down until p and q split; build in inorder; return summaries bottom-up.",
   "template": "func build(_ lo: Int, _ hi: Int)\n    -> TreeNode? {\n    guard lo <= hi else { return nil }\n    let mid = (lo + hi) / 2\n    let n = TreeNode(a[mid])\n    n.left = build(lo, mid - 1)\n    n.right = build(mid + 1, hi)\n    return n\n}"
  },
  {
   "name": "Ordered Set Applications",
   "spot": "keep items sorted while inserting: intervals, prices, \"the neighbour just before / after\".",
   "move": "Swift has no TreeMap: a sorted array + binary search (O(log n) find, O(n) insert), or a sweep over sorted keys.",
   "template": "func lowerBound(_ x: Int) -> Int {\n    var lo = 0, hi = a.count\n    while lo < hi {\n        let mid = (lo + hi) / 2\n        if a[mid] < x { lo = mid + 1 }\n        else { hi = mid }\n    }\n    return lo  // insert(x, at: lo)\n}"
  }
 ]
}

_GROUPS = [tr_a.TRAVERSALS, tr_a.TOP_DOWN, tr_a.BOTTOM_UP, tr_b.BFS, tr_b.PATHS, tr_b.BUILD, tr_c.BST_BASIC, tr_c.INORDER_PROP, tr_c.NAVIGATION, tr_c.ORDERED]
for _s, _g in zip(TOPIC["subtopics"], _GROUPS):
    _s["ids"] = [p["id"] for p in _g]
PROBLEMS = [p for g in _GROUPS for p in g]
