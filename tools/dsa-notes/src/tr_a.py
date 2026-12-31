# Binary Tree · Traversals (3), Top-down DFS (10), Bottom-up DFS (11). Tested in /home/claude/tests/tr_ports.py.

PREORDER = {
 "id": "preorder-traversal", "lc": 144, "title": "Binary Tree Preorder Traversal", "diff": "Easy",
 "tags": ["DFS", "Stack", "Morris"], "tech": "Root, left, right",
 "problem": ["Return the node values in preorder: the node first, then its left subtree, then its right subtree.",
             "Preorder is the order you'd copy a tree in: you need the parent before you can attach its children."],
 "bullets": ["0 ≤ n ≤ 100.", "Follow-up: iteratively."],
 "example": "[1,null,2,3] → [1, 2, 3]\n[1,2,3,4,5,null,8,null,null,6,7,9]\n→ [1,2,4,5,6,7,3,8,9]",
 "example_note": "Trees are written in LeetCode's level order, with null for missing children.",
 "approaches": [
  {"title": "Recursion", "time": "O(n)", "space": "O(h) stack",
   "intuition": "visit the node, recurse left, recurse right.",
   "steps": ["nil → return.", "Append val; go left; go right."],
   "note": "h is the height: O(n) for a skewed tree.",
   "code": """func preorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = []
    func visit(_ node: TreeNode?) {
        guard let node = node else { return }
        out.append(node.val)  // root first
        visit(node.left)
        visit(node.right)
    }
    visit(root)
    return out
}"""},
  {"title": "Explicit stack", "time": "O(n)", "space": "O(h)",
   "intuition": "pop a node, record it, then push right before left so the left child is popped next.",
   "steps": ["Push root.", "Pop, append, push right, push left."],
   "note": "The simplest iterative traversal.",
   "code": """func preorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], stack: [TreeNode] = []
    if let root = root { stack.append(root) }
    while let node = stack.popLast() {
        out.append(node.val)
        if let r = node.right { stack.append(r) }  // right first,
        if let l = node.left { stack.append(l) }   // so left pops first
    }
    return out
}"""},
  {"title": "Morris traversal", "time": "O(n)", "space": "O(1)",
   "intuition": "temporarily point the rightmost node of the left subtree back to the current node (a thread), so you can return without a stack. Record a node the first time you reach it.",
   "steps": ["No left child → record, go right.", "Find pred = rightmost of left subtree.", "pred.right == nil → record, thread, go left.", "Thread exists → remove it, go right."],
   "note": "The tree is restored by the time the walk ends.",
   "code": """func preorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], cur = root
    while let node = cur {
        guard let left = node.left else {
            out.append(node.val); cur = node.right; continue
        }
        var pred = left  // rightmost node of the left subtree
        while let r = pred.right, r !== node { pred = r }
        if pred.right == nil {  // first visit
            out.append(node.val)
            pred.right = node  // thread back
            cur = left
        } else {  // back again: remove the thread
            pred.right = nil
            cur = node.right
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "<code>[1, 2, 3]</code> (2 left, 3 right) · approach 2",
  "headers": ["Pop", "Output", "Stack after"],
  "rows": [["1","1","3 2"],["2","1 2","3"],["3","1 2 3 ✓",""]],
  "hit": 2},
 "side": [["Recursion", "O(n)", "O(h)", "Clearest"],
          ["Stack", "O(n)", "O(h)", "Iterative follow-up"],
          ["Morris", "O(n)", "O(1)", "No extra memory"]],
 "trigger": "Need a parent before its children (copy, serialise) → <b>preorder</b>.",
 "edges": "Empty tree · single node · a left- or right-only chain.",
 "related": "#94 Inorder Traversal · #145 Postorder Traversal · #589 N-ary Tree Preorder Traversal",
 "recall": "Stack: pop, record, push right, push left.",
}

INORDER = {
 "id": "inorder-traversal", "lc": 94, "title": "Binary Tree Inorder Traversal", "diff": "Easy",
 "tags": ["DFS", "Stack", "Morris"], "tech": "Left, root, right",
 "problem": ["Return the node values in inorder: left subtree, then the node, then the right subtree.",
             "For a binary search tree, inorder visits the values in sorted order. That's why it underlies most BST problems."],
 "bullets": ["0 ≤ n ≤ 100.", "Follow-up: iteratively."],
 "example": "[1,null,2,3] → [1, 3, 2]\n[] → []\n[1] → [1]",
 "example_note": "3 is 2's left child, so it comes before 2.",
 "approaches": [
  {"title": "Recursion", "time": "O(n)", "space": "O(h)",
   "intuition": "recurse left, visit, recurse right.",
   "steps": ["nil → return.", "Left; append; right."],
   "note": "Three lines of real work.",
   "code": """func inorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = []
    func visit(_ node: TreeNode?) {
        guard let node = node else { return }
        visit(node.left)
        out.append(node.val)  // between the subtrees
        visit(node.right)
    }
    visit(root)
    return out
}"""},
  {"title": "Stack: go left, pop, go right", "time": "O(n)", "space": "O(h)",
   "intuition": "push nodes while walking left. When you can't go further, pop: that's the next node in order. Then do the same for its right subtree.",
   "steps": ["While cur: push, cur = left.", "Pop → record.", "cur = popped.right."],
   "note": "This loop is the basis of BST iterators and k-th smallest.",
   "code": """func inorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], stack: [TreeNode] = [], cur = root
    while cur != nil || !stack.isEmpty {
        while let node = cur {  // go left as far as possible
            stack.append(node); cur = node.left
        }
        let node = stack.removeLast()
        out.append(node.val)
        cur = node.right
    }
    return out
}"""},
  {"title": "Morris traversal", "time": "O(n)", "space": "O(1)",
   "intuition": "the same threads as Morris preorder, but record a node on the second visit (when the thread is found), which is after its left subtree.",
   "steps": ["No left → record, go right.", "Thread missing → create it, go left.", "Thread found → remove it, record, go right."],
   "note": "Only the moment of recording differs from preorder.",
   "code": """func inorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], cur = root
    while let node = cur {
        guard let left = node.left else {
            out.append(node.val); cur = node.right; continue
        }
        var pred = left
        while let r = pred.right, r !== node { pred = r }
        if pred.right == nil {
            pred.right = node  // thread back, then go left
            cur = left
        } else {
            pred.right = nil  // left side done
            out.append(node.val)
            cur = node.right
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "<code>[2, 1, 3]</code> · approach 2",
  "headers": ["Step", "Stack", "Output"],
  "rows": [["Go left from 2","2 1",""],["Pop 1","2","1"],["Pop 2, go right","3","1 2"],["Pop 3","","1 2 3 ✓"]],
  "hit": 3},
 "side": [["Recursion", "O(n)", "O(h)", "Clearest"],
          ["Stack", "O(n)", "O(h)", "Iterators, k-th"],
          ["Morris", "O(n)", "O(1)", "No extra memory"]],
 "trigger": "BST in sorted order, or \"previous / next\" in order → <b>inorder</b>.",
 "edges": "Empty · single node · skewed trees.",
 "related": "#144 Preorder · #230 Kth Smallest Element in a BST · #173 Binary Search Tree Iterator",
 "recall": "while cur || stack: push lefts; pop, record; cur = right.",
}

POSTORDER = {
 "id": "postorder-traversal", "lc": 145, "title": "Binary Tree Postorder Traversal", "diff": "Easy",
 "tags": ["DFS", "Stack"], "tech": "Left, right, root",
 "problem": ["Return the node values in postorder: left subtree, right subtree, then the node.",
             "Postorder is the order you'd delete a tree in, or compute anything a node needs from both children first (heights, sizes, sums)."],
 "bullets": ["0 ≤ n ≤ 100.", "Follow-up: iteratively."],
 "example": "[1,null,2,3] → [3, 2, 1]\n[1,2,3,4,5,null,8,null,null,6,7,9]\n→ [4,6,7,5,2,9,8,3,1]",
 "example_note": "The root always comes last.",
 "approaches": [
  {"title": "Recursion", "time": "O(n)", "space": "O(h)",
   "intuition": "recurse left, recurse right, then visit.",
   "steps": ["Left; right; append."],
   "note": "The shape of every bottom-up tree computation.",
   "code": """func postorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = []
    func visit(_ node: TreeNode?) {
        guard let node = node else { return }
        visit(node.left)
        visit(node.right)
        out.append(node.val)  // after both children
    }
    visit(root)
    return out
}"""},
  {"title": "Reverse of root-right-left", "time": "O(n)", "space": "O(n)",
   "intuition": "a preorder that goes right before left yields root, right, left. Reversed, that's left, right, root.",
   "steps": ["Stack preorder pushing left then right.", "Reverse the output."],
   "note": "Easy trick; the output is built backwards.",
   "code": """func postorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], stack: [TreeNode] = []
    if let root = root { stack.append(root) }
    while let node = stack.popLast() {
        out.append(node.val)  // root, right, left
        if let l = node.left { stack.append(l) }
        if let r = node.right { stack.append(r) }
    }
    return out.reversed()  // left, right, root
}"""},
  {"title": "One stack + last visited", "time": "O(n)", "space": "O(h)",
   "intuition": "walk left as in inorder. Look at the top: if it has a right child you haven't finished, go there; otherwise the top is done, so record and pop it.",
   "steps": ["Push lefts.", "top.right exists and isn't last → cur = right.", "Else record top; last = pop."],
   "note": "A true streaming postorder: values come out in final order.",
   "code": """func postorderTraversal(_ root: TreeNode?) -> [Int] {
    var out: [Int] = [], stack: [TreeNode] = [], cur = root
    var last: TreeNode? = nil  // most recently finished node
    while cur != nil || !stack.isEmpty {
        while let node = cur { stack.append(node); cur = node.left }
        let top = stack.last!
        if let r = top.right, r !== last {
            cur = r  // right subtree not done yet
        } else {
            out.append(top.val)
            last = stack.removeLast()
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "<code>[1, 2, 3]</code> · approach 3",
  "headers": ["Top", "Right done?", "Action", "Output"],
  "rows": [["2","no right","record","2"],["1","3 not done","go to 3",""],["3","no right","record","2 3"],["1","3 == last","record","2 3 1 ✓"]],
  "hit": 3},
 "side": [["Recursion", "O(n)", "O(h)", "Clearest"],
          ["Reversed trick", "O(n)", "O(n)", "Quick iterative"],
          ["Stack + last", "O(n)", "O(h)", "True postorder"]],
 "trigger": "A node needs results from <b>both children first</b> → postorder.",
 "edges": "Empty · single node · right-only chain.",
 "related": "#144 Preorder · #94 Inorder · #543 Diameter of Binary Tree",
 "recall": "Push lefts; if top.right unfinished go right, else record and pop (last = it).",
}

MAX_DEPTH = {
 "id": "maximum-depth-binary-tree", "lc": 104, "title": "Maximum Depth of Binary Tree", "diff": "Easy",
 "tags": ["DFS", "BFS"], "tech": "Pass depth down, or 1 + max(children)",
 "problem": ["Return the number of nodes on the longest root-to-leaf path.",
             "Top-down: carry the current depth and record the deepest leaf. Bottom-up: a node's depth is 1 + the deeper of its children."],
 "bullets": ["0 ≤ n ≤ 10⁴."],
 "example": "[3,9,20,null,null,15,7] → 3\n[1,null,2]              → 2",
 "example_note": "Depth counts nodes, not edges.",
 "approaches": [
  {"title": "BFS, count levels", "time": "O(n)", "space": "O(width)",
   "intuition": "process the tree level by level; the number of levels is the depth.",
   "steps": ["level = [root].", "Each round: depth += 1; next = all children."],
   "note": "Iterative; memory is the widest level.",
   "code": """func maxDepth(_ root: TreeNode?) -> Int {
    var level = root.map { [$0] } ?? [], depth = 0
    while !level.isEmpty {
        depth += 1
        level = level.flatMap { [$0.left, $0.right].compactMap { $0 } }
    }
    return depth
}"""},
  {"title": "Top-down: pass the depth", "time": "O(n)", "space": "O(h)",
   "intuition": "each call knows its own depth; leaves (and every node) update the best.",
   "steps": ["dfs(node, d): best = max(best, d).", "Recurse with d + 1."],
   "note": "The pattern of this sub-topic: state flows down as parameters.",
   "code": """func maxDepth(_ root: TreeNode?) -> Int {
    var best = 0
    func dfs(_ node: TreeNode?, _ depth: Int) {
        guard let node = node else { return }
        best = max(best, depth)
        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)
    }
    dfs(root, 1)
    return best
}"""},
  {"title": "Bottom-up: 1 + max(children)", "time": "O(n)", "space": "O(h)",
   "intuition": "an empty tree has depth 0; otherwise 1 + the deeper subtree.",
   "steps": ["nil → 0.", "1 + max(left, right)."],
   "note": "The shortest version; the template for Bottom-up DFS.",
   "code": """func maxDepth(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    return 1 + max(maxDepth(root.left), maxDepth(root.right))
}"""},
 ],
 "dry": {"intro": "<code>[3,9,20,null,null,15,7]</code> · approach 3",
  "headers": ["Node", "left, right", "Depth"],
  "rows": [["9","0, 0","1"],["15, 7","0, 0","1 each"],["20","1, 1","2"],["3","1, 2","3 ✓"]],
  "hit": 3},
 "side": [["BFS levels", "O(n)", "O(width)", "Iterative"],
          ["Top-down depth", "O(n)", "O(h)", "State down"],
          ["Bottom-up", "O(n)", "O(h)", "Shortest"]],
 "trigger": "Depth / height → <b>1 + max(children)</b>, or carry depth down.",
 "edges": "Empty (0) · single node (1) · skewed tree (n).",
 "related": "#111 Minimum Depth of Binary Tree · #110 Balanced Binary Tree · #543 Diameter of Binary Tree",
 "recall": "nil → 0; 1 + max(maxDepth(left), maxDepth(right)).",
}

SAME_TREE = {
 "id": "same-tree", "lc": 100, "title": "Same Tree", "diff": "Easy",
 "tags": ["DFS", "Structure"], "tech": "Compare in lockstep",
 "problem": ["Return whether two trees have the same shape and the same values.",
             "Walk both trees together: at every step the two nodes must both be missing, or both exist with equal values and equal subtrees."],
 "bullets": ["0 ≤ n ≤ 100."],
 "example": "[1,2,3], [1,2,3]       → true\n[1,2], [1,null,2]       → false\n[1,2,1], [1,1,2]        → false",
 "example_note": "The second pair has the same values in a different shape.",
 "approaches": [
  {"title": "Serialise both, compare strings", "time": "O(n)", "space": "O(n)",
   "intuition": "a preorder string with markers for missing children identifies a tree uniquely.",
   "steps": ["ser(node) = val, ser(left), ser(right); nil → \"#\".", "Compare."],
   "note": "Works, but builds two strings.",
   "code": """func isSameTree(_ p: TreeNode?, _ q: TreeNode?) -> Bool {
    func ser(_ n: TreeNode?) -> String {
        guard let n = n else { return "#" }
        return "\\(n.val),\\(ser(n.left)),\\(ser(n.right))"
    }
    return ser(p) == ser(q)
}"""},
  {"title": "Recursive lockstep", "time": "O(n)", "space": "O(h)",
   "intuition": "both nil → true; one nil → false; else equal values and both pairs of subtrees equal.",
   "steps": ["Handle nils.", "p.val == q.val && same(left) && same(right)."],
   "note": "Stops at the first difference.",
   "code": """func isSameTree(_ p: TreeNode?, _ q: TreeNode?) -> Bool {
    guard let p = p, let q = q else { return p == nil && q == nil }
    return p.val == q.val
        && isSameTree(p.left, q.left)
        && isSameTree(p.right, q.right)
}"""},
 ],
 "dry": {"intro": "<code>[1,2]</code> vs <code>[1,null,2]</code> · approach 2",
  "headers": ["Pair", "Check", "Result"],
  "rows": [["1, 1","equal values","go on"],["left: 2, nil","one is nil","false ✓"]],
  "hit": 1},
 "side": [["Serialise", "O(n)", "O(n)", "Hash / compare later"],
          ["Lockstep", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Compare two trees → <b>recurse on pairs</b> of nodes.",
 "edges": "Both empty · one empty · equal values, different shape.",
 "related": "#101 Symmetric Tree · #572 Subtree of Another Tree · #951 Flip Equivalent Binary Trees",
 "recall": "both nil → true; one nil → false; vals equal && same(lefts) && same(rights).",
}

SYMMETRIC = {
 "id": "symmetric-tree", "lc": 101, "title": "Symmetric Tree", "diff": "Easy",
 "tags": ["DFS", "Mirror"], "tech": "Compare left.left with right.right",
 "problem": ["Return whether the tree is a mirror image of itself around its centre.",
             "Same Tree, but crossed: the left subtree must equal the right subtree mirrored, so outer children are compared with outer, inner with inner."],
 "bullets": ["1 ≤ n ≤ 1000.", "Follow-up: both recursively and iteratively."],
 "example": "[1,2,2,3,4,4,3]         → true\n[1,2,2,null,3,null,3]   → false",
 "example_note": "In the second, both 3s are right children, so they don't mirror.",
 "approaches": [
  {"title": "Queue of mirrored pairs", "time": "O(n)", "space": "O(width)",
   "intuition": "start with (root.left, root.right). Each pair must match; then enqueue (a.left, b.right) and (a.right, b.left).",
   "steps": ["Pop a pair; both nil → continue; one nil or unequal → false.", "Push the outer and inner pairs."],
   "note": "The iterative follow-up.",
   "code": """func isSymmetric(_ root: TreeNode?) -> Bool {
    var pairs: [(TreeNode?, TreeNode?)] = [(root?.left, root?.right)]
    while let (a, b) = pairs.popLast() {
        if a == nil && b == nil { continue }
        guard let a = a, let b = b, a.val == b.val else { return false }
        pairs.append((a.left, b.right))  // outer pair
        pairs.append((a.right, b.left))  // inner pair
    }
    return true
}"""},
  {"title": "Recursive mirror check", "time": "O(n)", "space": "O(h)",
   "intuition": "mirror(a, b): both nil → true; one nil → false; else equal values and mirror(a.left, b.right) and mirror(a.right, b.left).",
   "steps": ["Start with mirror(root.left, root.right)."],
   "note": "Same Tree with the children crossed.",
   "code": """func isSymmetric(_ root: TreeNode?) -> Bool {
    func mirror(_ a: TreeNode?, _ b: TreeNode?) -> Bool {
        guard let a = a, let b = b else { return a == nil && b == nil }
        return a.val == b.val
            && mirror(a.left, b.right)  // outer
            && mirror(a.right, b.left)  // inner
    }
    return mirror(root?.left, root?.right)
}"""},
 ],
 "dry": {"intro": "<code>[1,2,2,3,4,4,3]</code> · approach 2",
  "headers": ["Pair", "Values", "Then"],
  "rows": [["2, 2","equal","outer (3, 3), inner (4, 4)"],["3, 3","equal","children nil ✓"],["4, 4","equal","children nil → true ✓"]],
  "hit": 2},
 "side": [["Pair queue", "O(n)", "O(width)", "Iterative"],
          ["Recursive mirror", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Mirror / symmetry → compare <b>outer with outer, inner with inner</b>.",
 "edges": "Single node (true) · equal values, different shape.",
 "related": "#100 Same Tree · #226 Invert Binary Tree",
 "recall": "mirror(a, b) = vals equal && mirror(a.left, b.right) && mirror(a.right, b.left).",
}

TREE_PATHS = {
 "id": "binary-tree-paths", "lc": 257, "title": "Binary Tree Paths", "diff": "Easy",
 "tags": ["DFS", "Backtracking"], "tech": "Carry the path down; record at leaves",
 "problem": ["Return every root-to-leaf path as a string like \"1->2->5\".",
             "Top-down: each call knows the path from the root to itself. A leaf turns that path into an answer."],
 "bullets": ["1 ≤ n ≤ 100."],
 "example": "[1,2,3,null,5]\n→ [\"1->2->5\", \"1->3\"]\n[1] → [\"1\"]",
 "example_note": "A node with one child is not a leaf.",
 "approaches": [
  {"title": "Pass a new string to each call", "time": "O(n · h)", "space": "O(n · h)",
   "intuition": "build path + \"->\" + val for the child call; at a leaf, record it.",
   "steps": ["path = parent's path + val.", "Leaf → record; else recurse into existing children."],
   "note": "Each call creates its own string copy.",
   "code": """func binaryTreePaths(_ root: TreeNode?) -> [String] {
    var result: [String] = []
    func dfs(_ node: TreeNode, _ path: String) {
        let path = path.isEmpty ? "\\(node.val)" : path + "->\\(node.val)"
        if node.left == nil && node.right == nil {
            result.append(path); return
        }
        if let l = node.left { dfs(l, path) }
        if let r = node.right { dfs(r, path) }
    }
    if let root = root { dfs(root, "") }
    return result
}"""},
  {"title": "Shared value path + backtracking", "time": "O(n · h)", "space": "O(h)",
   "intuition": "keep one array of values; push on the way down, pop on the way back, and join only at leaves.",
   "steps": ["Append val.", "Leaf → join with \"->\".", "Recurse; removeLast."],
   "note": "Strings are built only for the answers.",
   "code": """func binaryTreePaths(_ root: TreeNode?) -> [String] {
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
}"""},
 ],
 "dry": {"intro": "<code>[1,2,3,null,5]</code> · approach 2",
  "headers": ["Visit", "path", "Recorded"],
  "rows": [["1","1",""],["2","1 2",""],["5 (leaf)","1 2 5","1->2->5"],["3 (leaf)","1 3","1->3 ✓"]],
  "hit": 3},
 "side": [["String per call", "O(n · h)", "O(n · h)", "Simple"],
          ["Shared path", "O(n · h)", "O(h)", "Default answer"]],
 "trigger": "Root-to-leaf paths → carry the path <b>down</b>, act at <b>leaves</b>, undo on the way back.",
 "edges": "Single node · nodes with one child · negative values.",
 "related": "#113 Path Sum II · #129 Sum Root to Leaf Numbers · #988 Smallest String Starting From Leaf",
 "recall": "append val; leaf → record joined path; recurse; removeLast.",
}

LEFT_LEAVES = {
 "id": "sum-of-left-leaves", "lc": 404, "title": "Sum of Left Leaves", "diff": "Easy",
 "tags": ["DFS", "Flag down"], "tech": "Pass isLeft to the child",
 "problem": ["Return the sum of all leaves that are the left child of their parent.",
             "A node can't tell on its own whether it's a left child, so the parent tells it: pass a flag down."],
 "bullets": ["1 ≤ n ≤ 1000."],
 "example": "[3,9,20,null,null,15,7] → 24\n[1] → 0",
 "example_note": "9 and 15 are left leaves; the root alone isn't a left leaf.",
 "approaches": [
  {"title": "BFS: check each node's left child", "time": "O(n)", "space": "O(width)",
   "intuition": "for each node, if its left child exists and is a leaf, add its value.",
   "steps": ["Level by level.", "left is a leaf → sum += left.val."],
   "note": "The parent does the checking.",
   "code": """func sumOfLeftLeaves(_ root: TreeNode?) -> Int {
    var level = root.map { [$0] } ?? [], sum = 0
    while !level.isEmpty {
        for node in level {
            if let l = node.left, l.left == nil, l.right == nil {
                sum += l.val
            }
        }
        level = level.flatMap { [$0.left, $0.right].compactMap { $0 } }
    }
    return sum
}"""},
  {"title": "DFS with an isLeft flag", "time": "O(n)", "space": "O(h)",
   "intuition": "dfs(node, isLeft): a leaf returns its value only if isLeft; others return the sum of their children's results.",
   "steps": ["Leaf → isLeft ? val : 0.", "dfs(left, true) + dfs(right, false)."],
   "note": "State passed down, answer summed up.",
   "code": """func sumOfLeftLeaves(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?, _ isLeft: Bool) -> Int {
        guard let node = node else { return 0 }
        if node.left == nil && node.right == nil {
            return isLeft ? node.val : 0
        }
        return dfs(node.left, true) + dfs(node.right, false)
    }
    return dfs(root, false)
}"""},
 ],
 "dry": {"intro": "<code>[3,9,20,null,null,15,7]</code> · approach 2",
  "headers": ["Node", "isLeft", "Leaf?", "Returns"],
  "rows": [["9","true","yes","9"],["15","true","yes","15"],["7","false","yes","0"],["3","","","9 + 15 + 0 = 24 ✓"]],
  "hit": 3},
 "side": [["BFS", "O(n)", "O(width)", "Parent checks"],
          ["DFS + flag", "O(n)", "O(h)", "Default answer"]],
 "trigger": "A node needs to know <b>how it was reached</b> (left / right, depth) → pass it down.",
 "edges": "Single node (0) · right leaves only · left child that isn't a leaf.",
 "related": "#257 Binary Tree Paths · #112 Path Sum",
 "recall": "dfs(node, isLeft): leaf → isLeft ? val : 0; else dfs(left, true) + dfs(right, false).",
}

PATH_SUM_II = {
 "id": "path-sum-ii", "lc": 113, "title": "Path Sum II", "diff": "Medium",
 "tags": ["DFS", "Backtracking"], "tech": "Remaining target down, path backtracked",
 "problem": ["Return every root-to-leaf path whose values sum to targetSum.",
             "Carry the remaining target down; at a leaf, the remainder must be exactly the leaf's value."],
 "bullets": ["0 ≤ n ≤ 5000; values may be negative."],
 "example": "[5,4,8,11,null,13,4,7,2,null,null,5,1]\ntarget 22\n→ [5,4,11,2] [5,8,4,5]",
 "example_note": "Negatives mean you can't stop early when the sum passes the target.",
 "approaches": [
  {"title": "Copy the path into each call", "time": "O(n · h)", "space": "O(n · h)",
   "intuition": "pass path + [val] down; a leaf with remaining == val records it.",
   "steps": ["path = path + [val].", "Leaf and remain == val → record.", "Recurse with remain − val."],
   "note": "Every call allocates a new array.",
   "code": """func pathSum(_ root: TreeNode?, _ targetSum: Int) -> [[Int]] {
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
}"""},
  {"title": "Shared path with backtracking", "time": "O(n · h)", "space": "O(h)",
   "intuition": "one path array: append on entry, remove on exit; copy only when recording.",
   "steps": ["Append; defer removeLast.", "Leaf check; recurse."],
   "note": "Output copies are the only big cost.",
   "code": """func pathSum(_ root: TreeNode?, _ targetSum: Int) -> [[Int]] {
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
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Path", "Remaining", "Leaf?"],
  "rows": [["5 4 11","2","no"],["5 4 11 7","−5","yes ✗"],["5 4 11 2","0","yes ✓"],["5 8 4 5","0","yes ✓"]],
  "hit": 3},
 "side": [["Copy per call", "O(n · h)", "O(n · h)", "Simple"],
          ["Backtracking", "O(n · h)", "O(h)", "Default answer"]],
 "trigger": "Root-to-leaf paths with a sum → <b>remaining target down</b>, path backtracked.",
 "edges": "Empty tree · negative values · target at the root only (not a leaf).",
 "related": "#112 Path Sum · #437 Path Sum III · #257 Binary Tree Paths",
 "recall": "append; remain −= val; leaf with 0 → record copy; recurse; removeLast.",
}

ROOT_LEAF_NUMBERS = {
 "id": "sum-root-to-leaf-numbers", "lc": 129, "title": "Sum Root to Leaf Numbers", "diff": "Medium",
 "tags": ["DFS", "Number building"], "tech": "num = num · 10 + val going down",
 "problem": ["Each root-to-leaf path spells a number (digits 0–9). Return the sum of those numbers.",
             "Carry the number built so far: moving to a child appends its digit, num · 10 + val."],
 "bullets": ["1 ≤ n ≤ 1000; depth ≤ 10, so numbers fit in 32 bits."],
 "example": "[1,2,3]       → 12 + 13 = 25\n[4,9,0,5,1]   → 495 + 491 + 40 = 1026",
 "example_note": "The 0 child of 4 makes the number 40.",
 "approaches": [
  {"title": "Stack of (node, number)", "time": "O(n)", "space": "O(h)",
   "intuition": "iterative DFS carrying each node's number; leaves add theirs to the total.",
   "steps": ["Push (root, root.val).", "Leaf → total += num.", "Push children with num · 10 + child."],
   "note": "No recursion.",
   "code": """func sumNumbers(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    var stack = [(root, root.val)], total = 0
    while let (node, num) = stack.popLast() {
        if node.left == nil && node.right == nil { total += num }
        for child in [node.left, node.right].compactMap({ $0 }) {
            stack.append((child, num * 10 + child.val))
        }
    }
    return total
}"""},
  {"title": "Recursion returning the subtree's sum", "time": "O(n)", "space": "O(h)",
   "intuition": "dfs(node, num) returns the sum of all numbers in node's subtree, given the prefix num.",
   "steps": ["num = num · 10 + val.", "Leaf → num.", "Else dfs(left) + dfs(right)."],
   "note": "State goes down (num), the answer comes up (sum).",
   "code": """func sumNumbers(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?, _ num: Int) -> Int {
        guard let node = node else { return 0 }
        let num = num * 10 + node.val
        if node.left == nil && node.right == nil { return num }
        return dfs(node.left, num) + dfs(node.right, num)
    }
    return dfs(root, 0)
}"""},
 ],
 "dry": {"intro": "<code>[4,9,0,5,1]</code> · approach 2",
  "headers": ["Node", "num", "Returns"],
  "rows": [["5","495","495"],["1","491","491"],["9","49","986"],["0","40","40"],["4","4","1026 ✓"]],
  "hit": 4},
 "side": [["Stack", "O(n)", "O(h)", "Iterative"],
          ["Recursion", "O(n)", "O(h)", "Default answer"]],
 "trigger": "A value that <b>accumulates along the path</b> → pass it as a parameter.",
 "edges": "Single node · zeros on the path · one-sided trees.",
 "related": "#257 Binary Tree Paths · #112 Path Sum · #1022 Sum of Root To Leaf Binary Numbers",
 "recall": "num = num · 10 + val; leaf → num; else dfs(left, num) + dfs(right, num).",
}

GOOD_NODES = {
 "id": "count-good-nodes", "lc": 1448, "title": "Count Good Nodes in Binary Tree", "diff": "Medium",
 "tags": ["DFS", "Max so far"], "tech": "Good if val ≥ max on the path",
 "problem": ["A node is good if no node on the path from the root to it has a greater value. Count the good nodes.",
             "All a node needs to know is the largest value above it, so pass that down."],
 "bullets": ["1 ≤ n ≤ 10⁵."],
 "example": "[3,1,4,3,null,1,5] → 4\n[3,3,null,4,2]     → 3\n[1]                → 1",
 "example_note": "Ties count: a 3 under a 3 is good.",
 "approaches": [
  {"title": "Pass the whole path, check its max", "time": "O(n · h)", "space": "O(h)",
   "intuition": "keep the path of values and compare each node against all of them.",
   "steps": ["Good if val ≥ every value on the path.", "Push, recurse, pop."],
   "note": "Recomputes the max at every node.",
   "code": """func goodNodes(_ root: TreeNode?) -> Int {
    var path: [Int] = [], count = 0
    func dfs(_ node: TreeNode?) {
        guard let node = node else { return }
        if path.allSatisfy({ $0 <= node.val }) { count += 1 }
        path.append(node.val)
        dfs(node.left); dfs(node.right)
        path.removeLast()
    }
    dfs(root)
    return count
}"""},
  {"title": "Pass the max so far", "time": "O(n)", "space": "O(h)",
   "intuition": "the only fact about the path that matters is its maximum.",
   "steps": ["good = val ≥ maxSoFar.", "Recurse with max(maxSoFar, val)."],
   "note": "Reduce the state you carry to what the decision needs.",
   "code": """func goodNodes(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?, _ maxSoFar: Int) -> Int {
        guard let node = node else { return 0 }
        let good = node.val >= maxSoFar ? 1 : 0
        let m = max(maxSoFar, node.val)
        return good + dfs(node.left, m) + dfs(node.right, m)
    }
    return dfs(root, Int.min)
}"""},
 ],
 "dry": {"intro": "<code>[3,1,4,3,null,1,5]</code> · approach 2",
  "headers": ["Node", "maxSoFar", "Good?"],
  "rows": [["3 (root)","−∞","yes"],["1","3","no"],["3 (under 1)","3","yes"],["4","3","yes"],["1 (under 4)","4","no"],["5","4","yes → 4 ✓"]],
  "hit": 5},
 "side": [["Whole path", "O(n · h)", "O(h)", "Brute force"],
          ["Max so far", "O(n)", "O(h)", "Default answer"]],
 "trigger": "A node's answer depends on an <b>aggregate of its ancestors</b> → pass that aggregate down.",
 "edges": "Single node · all equal (all good) · strictly decreasing path.",
 "related": "#1026 Maximum Difference Between Node and Ancestor · #129 Sum Root to Leaf Numbers",
 "recall": "dfs(node, m): (val ≥ m ? 1 : 0) + children with max(m, val).",
}

MAX_ANCESTOR_DIFF = {
 "id": "max-diff-node-ancestor", "lc": 1026, "title": "Maximum Difference Between Node and Ancestor", "diff": "Medium",
 "tags": ["DFS", "Min / max down"], "tech": "Carry the path's min and max",
 "problem": ["Return the maximum |a.val − b.val| where a is an ancestor of b.",
             "For any node, the best ancestor partner is the smallest or the largest value above it. So pass both down; at the leaves, max − min of the path is the best difference on it."],
 "bullets": ["2 ≤ n ≤ 5000."],
 "example": "[8,3,10,1,6,null,14,null,null,4,7,13]\n→ 7  (|8 − 1|)\n[1,null,2,null,0,3] → 3",
 "example_note": "Every path's best is its max minus its min.",
 "approaches": [
  {"title": "Compare every node with its whole subtree", "time": "O(n²)", "space": "O(h)",
   "intuition": "for each node as the ancestor, scan its subtree for the biggest difference.",
   "steps": ["For each node: walk its subtree comparing values."],
   "note": "Quadratic for a skewed tree.",
   "code": """func maxAncestorDiff(_ root: TreeNode?) -> Int {
    var best = 0
    func scan(_ node: TreeNode?, _ anc: Int) {
        guard let node = node else { return }
        best = max(best, abs(anc - node.val))
        scan(node.left, anc); scan(node.right, anc)
    }
    func each(_ node: TreeNode?) {
        guard let node = node else { return }
        scan(node.left, node.val); scan(node.right, node.val)
        each(node.left); each(node.right)
    }
    each(root)
    return best
}"""},
  {"title": "Pass the path's min and max down", "time": "O(n)", "space": "O(h)",
   "intuition": "update lo and hi with each node; at a nil child the path ends, and hi − lo is its best difference.",
   "steps": ["lo = min(lo, val), hi = max(hi, val).", "nil → return hi − lo.", "max of both children."],
   "note": "One pass, two numbers of state.",
   "code": """func maxAncestorDiff(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?, _ lo: Int, _ hi: Int) -> Int {
        guard let node = node else { return hi - lo }  // path ended
        let lo = min(lo, node.val), hi = max(hi, node.val)
        return max(dfs(node.left, lo, hi), dfs(node.right, lo, hi))
    }
    guard let root = root else { return 0 }
    return dfs(root, root.val, root.val)
}"""},
 ],
 "dry": {"intro": "the first example · approach 2",
  "headers": ["Path", "lo, hi", "hi − lo"],
  "rows": [["8 3 1","1, 8","7"],["8 3 6 4","3, 8","5"],["8 3 6 7","3, 8","5"],["8 10 14 13","8, 14","6 → max 7 ✓"]],
  "hit": 3},
 "side": [["Subtree scans", "O(n²)", "O(h)", "Brute force"],
          ["Min / max down", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Best pair along an <b>ancestor chain</b> → carry the chain's min and max.",
 "edges": "Two nodes · decreasing chain · all equal (0).",
 "related": "#1448 Count Good Nodes in Binary Tree · #121 Best Time to Buy and Sell Stock",
 "recall": "dfs(node, lo, hi): nil → hi − lo; update lo, hi; max of children.",
}

PATH_SUM_III = {
 "id": "path-sum-iii", "lc": 437, "title": "Path Sum III", "diff": "Medium",
 "tags": ["Prefix sum", "Hash map", "Backtracking"], "tech": "Subarray Sum Equals K on the root path",
 "problem": ["Count downward paths (any start, any end, going parent → child) whose values sum to targetSum.",
             "On the path from the root to the current node, a valid path ending here is a suffix whose sum is target. With prefix sums, that's \"how many earlier prefixes equal current − target?\" — Subarray Sum Equals K on a tree."],
 "bullets": ["0 ≤ n ≤ 1000; values may be negative; sums may exceed 32 bits."],
 "example": "[10,5,-3,3,2,null,11,3,-2,null,1]\ntarget 8 → 3",
 "example_note": "5→3, 5→2→1 and −3→11.",
 "approaches": [
  {"title": "Start a downward count at every node", "time": "O(n²)", "space": "O(h)",
   "intuition": "for each node, count paths starting there by walking down with a running sum.",
   "steps": ["from(node, sum): count if sum + val == target; recurse.", "Repeat from every node."],
   "note": "Quadratic for a skewed tree.",
   "code": """func pathSum(_ root: TreeNode?, _ targetSum: Int) -> Int {
    func from(_ node: TreeNode?, _ sum: Int) -> Int {
        guard let node = node else { return 0 }
        let s = sum + node.val
        return (s == targetSum ? 1 : 0)
            + from(node.left, s) + from(node.right, s)
    }
    guard let root = root else { return 0 }
    return from(root, 0) + pathSum(root.left, targetSum)
        + pathSum(root.right, targetSum)
}"""},
  {"title": "Prefix sums on the current root path", "time": "O(n)", "space": "O(h)",
   "intuition": "keep a count of prefix sums along the current root path. At a node with prefix s, paths ending here = count[s − target]. Add s before going down; remove it on the way back so other branches don't see it.",
   "steps": ["count[0] = 1.", "s += val; found += count[s − target].", "count[s] += 1; recurse; count[s] −= 1."],
   "note": "The removal step is what makes it a tree version of #560.",
   "code": """func pathSum(_ root: TreeNode?, _ targetSum: Int) -> Int {
    var count: [Int: Int] = [0: 1]  // prefix sums on the path
    func dfs(_ node: TreeNode?, _ sum: Int) -> Int {
        guard let node = node else { return 0 }
        let s = sum + node.val
        var found = count[s - targetSum, default: 0]
        count[s, default: 0] += 1
        found += dfs(node.left, s) + dfs(node.right, s)
        count[s]! -= 1  // leave this branch
        return found
    }
    return dfs(root, 0)
}"""},
 ],
 "dry": {"intro": "path 10 → 5 → 3, target 8 · approach 2",
  "headers": ["Node", "s", "Look up s − 8", "found"],
  "rows": [["10","10","2 → 0","0"],["5","15","7 → 0","0"],["3","18","10 → 1 (path 5→3)","1"],["…","","","total 3 ✓"]],
  "hit": 2},
 "side": [["From every node", "O(n²)", "O(h)", "Brute force"],
          ["Prefix sums", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Count downward paths with a sum → <b>prefix-sum counts</b> on the root path, removed when backtracking.",
 "edges": "Negative values · zero-sum segments · target equal to a single node.",
 "related": "#560 Subarray Sum Equals K · #112 Path Sum · #113 Path Sum II",
 "recall": "found = count[s − target]; count[s] += 1; recurse; count[s] −= 1.",
}

INVERT = {
 "id": "invert-binary-tree", "lc": 226, "title": "Invert Binary Tree", "diff": "Easy",
 "tags": ["DFS", "BFS", "Swap"], "tech": "Swap children at every node",
 "problem": ["Mirror the tree: swap every node's left and right children. Return the root.",
             "The mirror of a tree is the root with its mirrored right subtree on the left and mirrored left subtree on the right."],
 "bullets": ["0 ≤ n ≤ 100."],
 "example": "[4,2,7,1,3,6,9] → [4,7,2,9,6,3,1]\n[2,1,3] → [2,3,1]",
 "example_note": "Every level reads backwards.",
 "approaches": [
  {"title": "BFS, swap each node's children", "time": "O(n)", "space": "O(width)",
   "intuition": "visit every node in any order and swap its two children.",
   "steps": ["Queue of nodes.", "Swap; enqueue children."],
   "note": "Order doesn't matter; every node is swapped once.",
   "code": """func invertTree(_ root: TreeNode?) -> TreeNode? {
    var level = root.map { [$0] } ?? []
    while !level.isEmpty {
        for node in level { (node.left, node.right) = (node.right, node.left) }
        level = level.flatMap { [$0.left, $0.right].compactMap { $0 } }
    }
    return root
}"""},
  {"title": "Recursion", "time": "O(n)", "space": "O(h)",
   "intuition": "invert both subtrees, then attach them swapped.",
   "steps": ["nil → nil.", "(left, right) = (invert(right), invert(left))."],
   "note": "Bottom-up: the children are fully inverted before the node uses them.",
   "code": """func invertTree(_ root: TreeNode?) -> TreeNode? {
    guard let root = root else { return nil }
    (root.left, root.right) = (invertTree(root.right),
                               invertTree(root.left))
    return root
}"""},
 ],
 "dry": {"intro": "<code>[2, 1, 3]</code> · approach 2",
  "headers": ["Node", "Children before", "After"],
  "rows": [["1","none","none"],["3","none","none"],["2","1, 3","3, 1 ✓"]],
  "hit": 2},
 "side": [["BFS swap", "O(n)", "O(width)", "Iterative"],
          ["Recursion", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Mirror a tree → <b>swap children</b> everywhere.",
 "edges": "Empty · single node · skewed.",
 "related": "#101 Symmetric Tree · #100 Same Tree · #951 Flip Equivalent Binary Trees",
 "recall": "(left, right) = (invert(right), invert(left)).",
}

BALANCED = {
 "id": "balanced-binary-tree", "lc": 110, "title": "Balanced Binary Tree", "diff": "Easy",
 "tags": ["Bottom-up DFS", "Height"], "tech": "Return −1 as soon as unbalanced",
 "problem": ["Return whether every node's left and right subtree heights differ by at most 1.",
             "Checking heights from the top recomputes them again and again. Bottom-up, each node gets both heights from its children in one pass, and −1 can signal \"already unbalanced\"."],
 "bullets": ["0 ≤ n ≤ 5000."],
 "example": "[3,9,20,null,null,15,7] → true\n[1,2,2,3,3,null,null,4,4] → false",
 "example_note": "Balance must hold at every node, not just the root.",
 "approaches": [
  {"title": "Top-down: check heights at every node", "time": "O(n²) worst", "space": "O(h)",
   "intuition": "balanced if |height(left) − height(right)| ≤ 1 and both subtrees are balanced.",
   "steps": ["height(node) recomputed at each level."],
   "note": "A skewed tree recomputes heights n times.",
   "code": """func isBalanced(_ root: TreeNode?) -> Bool {
    func height(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        return 1 + max(height(n.left), height(n.right))
    }
    guard let root = root else { return true }
    return abs(height(root.left) - height(root.right)) <= 1
        && isBalanced(root.left) && isBalanced(root.right)
}"""},
  {"title": "Bottom-up height with −1 for \"unbalanced\"", "time": "O(n)", "space": "O(h)",
   "intuition": "check(node) returns its height, or −1 if anything below is unbalanced. −1 short-circuits all the way up.",
   "steps": ["nil → 0.", "Either child −1, or heights differ by &gt; 1 → −1.", "Else 1 + max."],
   "note": "One pass: each node's height is computed once.",
   "code": """func isBalanced(_ root: TreeNode?) -> Bool {
    func check(_ n: TreeNode?) -> Int {  // height, or -1
        guard let n = n else { return 0 }
        let l = check(n.left)
        if l == -1 { return -1 }
        let r = check(n.right)
        if r == -1 || abs(l - r) > 1 { return -1 }
        return 1 + max(l, r)
    }
    return check(root) != -1
}"""},
 ],
 "dry": {"intro": "<code>[1,2,2,3,3,null,null,4,4]</code> · approach 2",
  "headers": ["Node", "l, r", "Returns"],
  "rows": [["4, 4","0, 0","1"],["3 (left)","1, 1","2"],["3 (right)","0, 0","1"],["2 (left)","2, 1","3"],["2 (right)","0, 0","1"],["1","3, 1","−1 → false ✓"]],
  "hit": 5},
 "side": [["Top-down", "O(n²)", "O(h)", "Direct reading"],
          ["Bottom-up −1", "O(n)", "O(h)", "Default answer"]],
 "trigger": "A property needing <b>child heights at every node</b> → compute bottom-up once; use a sentinel for failure.",
 "edges": "Empty (true) · single node · long chain.",
 "related": "#104 Maximum Depth of Binary Tree · #543 Diameter of Binary Tree · #1382 Balance a Binary Search Tree",
 "recall": "check returns height or −1; −1 if a child is −1 or |l − r| &gt; 1.",
}

DIAMETER = {
 "id": "diameter-binary-tree", "lc": 543, "title": "Diameter of Binary Tree", "diff": "Easy",
 "tags": ["Bottom-up DFS", "Global best"], "tech": "Return height, update best with l + r",
 "problem": ["Return the length (in edges) of the longest path between any two nodes. It may not pass through the root.",
             "Every path has one highest node. Through that node, the path's length is height(left) + height(right). One DFS returns heights and updates the best on the way up."],
 "bullets": ["1 ≤ n ≤ 10⁴."],
 "example": "[1,2,3,4,5] → 3\n[1,2]       → 1",
 "example_note": "4 → 2 → 1 → 3 has 3 edges.",
 "approaches": [
  {"title": "Heights computed separately at every node", "time": "O(n²) worst", "space": "O(h)",
   "intuition": "diameter = max over nodes of height(left) + height(right), each computed from scratch.",
   "steps": ["For each node: through = h(left) + h(right).", "Max with the children's diameters."],
   "note": "Recomputes heights for every ancestor.",
   "code": """func diameterOfBinaryTree(_ root: TreeNode?) -> Int {
    func height(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        return 1 + max(height(n.left), height(n.right))
    }
    guard let root = root else { return 0 }
    return max(height(root.left) + height(root.right),
               diameterOfBinaryTree(root.left),
               diameterOfBinaryTree(root.right))
}"""},
  {"title": "One DFS: return height, record l + r", "time": "O(n)", "space": "O(h)",
   "intuition": "height(node) returns 1 + max(l, r) to its parent, and on the side updates best with l + r, the longest path through this node.",
   "steps": ["nil → 0.", "best = max(best, l + r).", "Return 1 + max(l, r)."],
   "note": "\"Return one thing, record another\" is the core bottom-up trick.",
   "code": """func diameterOfBinaryTree(_ root: TreeNode?) -> Int {
    var best = 0
    func height(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        let l = height(n.left), r = height(n.right)
        best = max(best, l + r)  // path through n
        return 1 + max(l, r)  // what the parent can extend
    }
    _ = height(root)
    return best
}"""},
 ],
 "dry": {"intro": "<code>[1,2,3,4,5]</code> · approach 2",
  "headers": ["Node", "l, r", "best", "Returns"],
  "rows": [["4, 5","0, 0","0","1"],["2","1, 1","2","2"],["3","0, 0","2","1"],["1","2, 1","3 ✓","3"]],
  "hit": 3},
 "side": [["Separate heights", "O(n²)", "O(h)", "Brute force"],
          ["One DFS", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Longest path anywhere in a tree → <b>return the best arm, record left + right</b>.",
 "edges": "Single node (0) · path not through the root · chain.",
 "related": "#124 Binary Tree Maximum Path Sum · #687 Longest Univalue Path · #1522 Diameter of N-Ary Tree",
 "recall": "l, r = heights; best = max(best, l + r); return 1 + max(l, r).",
}

SUBTREE = {
 "id": "subtree-of-another-tree", "lc": 572, "title": "Subtree of Another Tree", "diff": "Easy",
 "tags": ["DFS", "Serialisation"], "tech": "Same Tree at every node",
 "problem": ["Return whether subRoot appears in root as a full subtree: some node of root together with all its descendants, equal to subRoot.",
             "Try Same Tree at every node. Or serialise both trees with markers for missing children: subRoot is a subtree exactly when its string occurs in root's."],
 "bullets": ["1 ≤ root ≤ 2000 nodes; 1 ≤ subRoot ≤ 1000 nodes."],
 "example": "root [3,4,5,1,2], sub [4,1,2] → true\nroot [3,4,5,1,2,null,null,null,null,0]\nsub [4,1,2] → false",
 "example_note": "In the second, node 4's subtree has an extra 0.",
 "approaches": [
  {"title": "Same Tree check at every node", "time": "O(m · n)", "space": "O(h)",
   "intuition": "for each node of root, test whether the subtree there equals subRoot.",
   "steps": ["same(a, b) as in #100.", "isSubtree = same(root, sub) || in left || in right."],
   "note": "Simple; worst case compares many times.",
   "code": """func isSubtree(_ root: TreeNode?, _ subRoot: TreeNode?) -> Bool {
    func same(_ a: TreeNode?, _ b: TreeNode?) -> Bool {
        guard let a = a, let b = b else { return a == nil && b == nil }
        return a.val == b.val && same(a.left, b.left)
            && same(a.right, b.right)
    }
    guard let root = root else { return subRoot == nil }
    return same(root, subRoot) || isSubtree(root.left, subRoot)
        || isSubtree(root.right, subRoot)
}"""},
  {"title": "Serialise both, search for the substring", "time": "O(m + n) with KMP", "space": "O(m + n)",
   "intuition": "preorder with \"#\" for nil and a separator before every value makes the encoding unique, and stops \"12\" matching inside \"112\".",
   "steps": ["ser: \",val\" then left, right; nil → \",#\".", "Check whether ser(root) contains ser(sub)."],
   "note": "String.contains may be quadratic in the worst case; KMP guarantees linear.",
   "code": """func isSubtree(_ root: TreeNode?, _ subRoot: TreeNode?) -> Bool {
    func ser(_ n: TreeNode?, _ out: inout String) {
        guard let n = n else { out += ",#"; return }
        out += ",\\(n.val)"  // leading comma: whole numbers only
        ser(n.left, &out)
        ser(n.right, &out)
    }
    var a = "", b = ""
    ser(root, &a); ser(subRoot, &b)
    return a.contains(b)  // Foundation; or KMP for O(m + n)
}"""},
 ],
 "dry": {"intro": "root <code>[3,4,5,1,2]</code>, sub <code>[4,1,2]</code> · approach 2",
  "headers": ["Tree", "Encoding"],
  "rows": [["sub",",4,1,#,#,2,#,#"],["root",",3,4,1,#,#,2,#,#,5,#,#"],["contains?","yes → true ✓"]],
  "hit": 2, "mono": [1]},
 "side": [["Same Tree everywhere", "O(m · n)", "O(h)", "Simple"],
          ["Serialise + search", "O(m + n)", "O(m + n)", "Large trees"]],
 "trigger": "\"Does tree B appear inside tree A\" → Same Tree at each node, or <b>serialise and substring-search</b>.",
 "edges": "Equal values in different positions · sub equals root · single nodes.",
 "related": "#100 Same Tree · #652 Find Duplicate Subtrees · #28 Find the Index of the First Occurrence in a String",
 "recall": "same(root, sub) || isSubtree(left) || isSubtree(right); or ser(root).contains(ser(sub)).",
}

COMPLETE_COUNT = {
 "id": "count-complete-tree-nodes", "lc": 222, "title": "Count Complete Tree Nodes", "diff": "Easy",
 "tags": ["Bottom-up DFS", "Heights"], "tech": "Equal left / right depths → perfect: 2ʰ − 1",
 "problem": ["Count the nodes of a complete binary tree (every level full except possibly the last, which fills from the left) in less than O(n).",
             "If the leftmost depth equals the rightmost depth, the tree is perfect and has 2ʰ − 1 nodes. Otherwise recurse: at least one of the two subtrees is perfect."],
 "bullets": ["0 ≤ n ≤ 5 · 10⁴; the tree is complete."],
 "example": "[1,2,3,4,5,6] → 6\n[] → 0\n[1] → 1",
 "example_note": "Only one path down the tree is not perfect.",
 "approaches": [
  {"title": "Count every node", "time": "O(n)", "space": "O(h)",
   "intuition": "1 + count(left) + count(right).",
   "steps": ["nil → 0."],
   "note": "Ignores the completeness guarantee.",
   "code": """func countNodes(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    return 1 + countNodes(root.left) + countNodes(root.right)
}"""},
  {"title": "Use perfect subtrees", "time": "O(log² n)", "space": "O(log n)",
   "intuition": "walk the far-left and far-right edges. Equal depths h → 2ʰ − 1 nodes. Otherwise 1 + count(left) + count(right), where one of the two calls finishes immediately.",
   "steps": ["lh = depth along lefts, rh = depth along rights.", "lh == rh → (1 &lt;&lt; lh) − 1.", "Else recurse."],
   "note": "O(log n) levels, each with an O(log n) depth walk.",
   "code": """func countNodes(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    var lh = 0, rh = 0, l: TreeNode? = root, r: TreeNode? = root
    while let n = l { lh += 1; l = n.left }
    while let n = r { rh += 1; r = n.right }
    if lh == rh { return (1 << lh) - 1 }  // perfect tree
    return 1 + countNodes(root.left) + countNodes(root.right)
}"""},
 ],
 "dry": {"intro": "<code>[1,2,3,4,5,6]</code> · approach 2",
  "headers": ["Node", "lh, rh", "Result"],
  "rows": [["1","3, 2","recurse"],["2","2, 2","perfect: 3"],["3","2, 1","recurse: 1 + 1 (6) + 0 = 2"],["1","","1 + 3 + 2 = 6 ✓"]],
  "hit": 3},
 "side": [["Count all", "O(n)", "O(h)", "Any tree"],
          ["Perfect subtrees", "O(log² n)", "O(log n)", "Default answer"]],
 "trigger": "Complete tree + \"faster than O(n)\" → <b>compare edge depths</b>; perfect parts are 2ʰ − 1.",
 "edges": "Empty · perfect tree · last level with one node.",
 "related": "#958 Check Completeness of a Binary Tree · #104 Maximum Depth of Binary Tree",
 "recall": "lh == rh → 2^lh − 1; else 1 + count(left) + count(right).",
}

UNIVALUE_PATH = {
 "id": "longest-univalue-path", "lc": 687, "title": "Longest Univalue Path", "diff": "Medium",
 "tags": ["Bottom-up DFS", "Global best"], "tech": "Arm length if child has the same value",
 "problem": ["Return the length (in edges) of the longest path whose nodes all have the same value. It may not pass through the root.",
             "Diameter of Binary Tree with a condition: an arm only extends into a child that has the same value as the node."],
 "bullets": ["0 ≤ n ≤ 10⁴."],
 "example": "[5,4,5,1,1,null,5]  → 2\n[1,4,5,4,4,null,5]  → 2",
 "example_note": "First: 5 → 5 → 5 down the right side.",
 "approaches": [
  {"title": "Longest arms recomputed per node", "time": "O(n²) worst", "space": "O(h)",
   "intuition": "for each node, compute the longest same-value arm down each side from scratch.",
   "steps": ["arm(child, v): 0 unless child.val == v.", "best through node = arm(left) + arm(right)."],
   "note": "Arms are recomputed for every ancestor.",
   "code": """func longestUnivaluePath(_ root: TreeNode?) -> Int {
    func arm(_ n: TreeNode?, _ v: Int) -> Int {  // edges down
        guard let n = n, n.val == v else { return 0 }
        return 1 + max(arm(n.left, v), arm(n.right, v))
    }
    guard let root = root else { return 0 }
    let through = arm(root.left, root.val)
                + arm(root.right, root.val)
    return max(through, longestUnivaluePath(root.left),
               longestUnivaluePath(root.right))
}"""},
  {"title": "One DFS returning the arm", "time": "O(n)", "space": "O(h)",
   "intuition": "dfs returns the longest same-value arm starting at node. A child's arm counts (+1 edge) only if its value matches; best tracks left arm + right arm.",
   "steps": ["l, r = dfs(children).", "al = left matches ? l + 1 : 0; same for ar.", "best = max(best, al + ar); return max(al, ar)."],
   "note": "Same skeleton as Diameter.",
   "code": """func longestUnivaluePath(_ root: TreeNode?) -> Int {
    var best = 0
    func dfs(_ n: TreeNode?) -> Int {  // longest arm from n
        guard let n = n else { return 0 }
        let l = dfs(n.left), r = dfs(n.right)
        let al = n.left?.val == n.val ? l + 1 : 0
        let ar = n.right?.val == n.val ? r + 1 : 0
        best = max(best, al + ar)
        return max(al, ar)
    }
    _ = dfs(root)
    return best
}"""},
 ],
 "dry": {"intro": "<code>[5,4,5,1,1,null,5]</code> · approach 2",
  "headers": ["Node", "al, ar", "best", "Returns"],
  "rows": [["1, 1","0, 0","0","0"],["4","0, 0 (1 ≠ 4)","0","0"],["5 (right leaf)","0, 0","0","0"],["5 (right)","0, 1","1","1"],["5 (root)","0, 2","2 ✓","2"]],
  "hit": 4},
 "side": [["Arms per node", "O(n²)", "O(h)", "Brute force"],
          ["One DFS", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Longest path with a <b>per-edge condition</b> → Diameter template, zero the arm when the condition fails.",
 "edges": "Empty · all equal · no equal neighbours (0).",
 "related": "#543 Diameter of Binary Tree · #124 Binary Tree Maximum Path Sum · #2246 Longest Path With Different Adjacent Characters",
 "recall": "al = left.val == val ? l + 1 : 0; best = max(best, al + ar); return max(al, ar).",
}

DISTRIBUTE_COINS = {
 "id": "distribute-coins", "lc": 979, "title": "Distribute Coins in Binary Tree", "diff": "Medium",
 "tags": ["Bottom-up DFS", "Flow"], "tech": "Every edge carries |excess| coins",
 "problem": ["n nodes hold n coins in total. One move sends a coin along an edge. Return the fewest moves so every node has exactly one coin.",
             "Look at the edge above a subtree: the subtree has (coins − nodes) extra (or missing) coins, and exactly that many must cross this edge. Sum |excess| over all edges."],
 "bullets": ["1 ≤ n ≤ 100; total coins = n."],
 "example": "[3,0,0] → 2\n[0,3,0] → 3",
 "example_note": "Second: two coins go up from the left child, then one goes down to the right.",
 "approaches": [
  {"title": "Count nodes and coins per subtree", "time": "O(n)", "space": "O(h)",
   "intuition": "return (nodes, coins) for each subtree; the edge into a child subtree carries |coins − nodes| coins.",
   "steps": ["(n, c) = 1 + children's nodes, val + children's coins.", "moves += |c − n| for each child subtree."],
   "note": "The insight made explicit with two numbers.",
   "code": """func distributeCoins(_ root: TreeNode?) -> Int {
    var moves = 0
    func dfs(_ node: TreeNode?) -> (nodes: Int, coins: Int) {
        guard let node = node else { return (0, 0) }
        let l = dfs(node.left), r = dfs(node.right)
        moves += abs(l.coins - l.nodes) + abs(r.coins - r.nodes)
        return (1 + l.nodes + r.nodes,
                node.val + l.coins + r.coins)
    }
    _ = dfs(root)
    return moves
}"""},
  {"title": "Return the excess directly", "time": "O(n)", "space": "O(h)",
   "intuition": "excess = coins − nodes of a subtree = val − 1 + excess(left) + excess(right). The edge to each child carries |excess(child)|.",
   "steps": ["l, r = excess of children.", "moves += |l| + |r|.", "Return val − 1 + l + r."],
   "note": "Positive excess flows up, negative flows down; both cost one move per coin.",
   "code": """func distributeCoins(_ root: TreeNode?) -> Int {
    var moves = 0
    func excess(_ node: TreeNode?) -> Int {
        guard let node = node else { return 0 }
        let l = excess(node.left), r = excess(node.right)
        moves += abs(l) + abs(r)  // coins crossing each edge
        return node.val - 1 + l + r
    }
    _ = excess(root)
    return moves
}"""},
 ],
 "dry": {"intro": "<code>[0, 3, 0]</code> · approach 2",
  "headers": ["Node", "l, r", "moves", "Returns"],
  "rows": [["3 (left)","0, 0","0","+2"],["0 (right)","0, 0","0","−1"],["0 (root)","+2, −1","3 ✓","0"]],
  "hit": 2},
 "side": [["(nodes, coins)", "O(n)", "O(h)", "Explicit"],
          ["Excess", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Balance a quantity over a tree with unit moves → each edge costs <b>|subtree surplus|</b>.",
 "edges": "Already balanced (0) · all coins at one leaf.",
 "related": "#968 Binary Tree Cameras · #2049 Count Nodes With the Highest Score",
 "recall": "excess = val − 1 + l + r; moves += |l| + |r|.",
}

DUP_SUBTREES = {
 "id": "find-duplicate-subtrees", "lc": 652, "title": "Find Duplicate Subtrees", "diff": "Medium",
 "tags": ["Bottom-up DFS", "Hashing"], "tech": "Give each subtree shape an id",
 "problem": ["Return one root node for every subtree shape (structure + values) that appears more than once.",
             "Describe each subtree by a key built from its children's keys. Seeing a key the second time means a duplicate."],
 "bullets": ["1 ≤ n ≤ 5000."],
 "example": "[1,2,3,4,null,2,4,null,null,4]\n→ [[2,4], [4]]",
 "example_note": "Report each duplicate shape once, not once per extra copy.",
 "approaches": [
  {"title": "Serialise every subtree to a string", "time": "O(n²)", "space": "O(n²)",
   "intuition": "postorder string \"left,right,val\" for each node; count strings; report at count 2.",
   "steps": ["key = \"(\\(l),\\(r),\\(val))\".", "count[key] == 2 → record node."],
   "note": "Strings grow with subtree size, so building them costs O(n²) overall.",
   "code": """func findDuplicateSubtrees(_ root: TreeNode?) -> [TreeNode?] {
    var count: [String: Int] = [:], result: [TreeNode?] = []
    func ser(_ n: TreeNode?) -> String {
        guard let n = n else { return "#" }
        let key = "(\\(ser(n.left)),\\(ser(n.right)),\\(n.val))"
        count[key, default: 0] += 1
        if count[key] == 2 { result.append(n) }  // first repeat
        return key
    }
    _ = ser(root)
    return result
}"""},
  {"title": "Integer ids for (left id, val, right id)", "time": "O(n)", "space": "O(n)",
   "intuition": "a subtree's shape is determined by (id of left, val, id of right). Map each such triple to a small integer id; equal ids mean equal shapes.",
   "steps": ["nil → id 0.", "triple → existing id or a new one.", "Second time an id is seen → record."],
   "note": "Fixed-size keys: each node costs O(1) on average.",
   "code": """func findDuplicateSubtrees(_ root: TreeNode?) -> [TreeNode?] {
    struct Key: Hashable { let l: Int, v: Int, r: Int }
    var ids: [Key: Int] = [:], seen: [Int: Int] = [:]
    var result: [TreeNode?] = []
    func id(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        let key = Key(l: id(n.left), v: n.val, r: id(n.right))
        let k = ids[key] ?? { ids[key] = ids.count + 1
                              return ids.count }()
        seen[k, default: 0] += 1
        if seen[k] == 2 { result.append(n) }
        return k
    }
    _ = id(root)
    return result
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Subtree", "Key", "id", "Seen"],
  "rows": [["4 (leaf)","(0, 4, 0)","1","1, then 2 → record 4"],["2 → 4","(1, 2, 0)","2","1, then 2 → record [2,4]"],["4 (third)","(0, 4, 0)","1","3 (already recorded)"],["others","","","→ [[2,4], [4]] ✓"]],
  "hit": 3},
 "side": [["String keys", "O(n²)", "O(n²)", "Simple"],
          ["Integer ids", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Compare many subtrees for equality → <b>canonical id per subtree</b>, built bottom-up.",
 "edges": "No duplicates · many identical leaves · same values, different shapes.",
 "related": "#572 Subtree of Another Tree · #297 Serialize and Deserialize Binary Tree · #49 Group Anagrams",
 "recall": "id = ids[(id(left), val, id(right))]; record when its count reaches 2.",
}

DELETE_FOREST = {
 "id": "delete-nodes-return-forest", "lc": 1110, "title": "Delete Nodes And Return Forest", "diff": "Medium",
 "tags": ["DFS", "Postorder", "Forest"], "tech": "Children of a deleted node become roots",
 "problem": ["Delete every node whose value is in to_delete. Return the roots of the remaining trees.",
             "A surviving node is a new root when its parent was deleted (or it's the original root). Deleted nodes must also be cut off from their parents."],
 "bullets": ["1 ≤ n ≤ 1000; values distinct."],
 "example": "[1,2,3,4,5,6,7], delete [3, 5]\n→ [[1,2,null,4], [6], [7]]",
 "example_note": "6 and 7 lose their parent 3, so they become roots.",
 "approaches": [
  {"title": "Top-down with an isRoot flag", "time": "O(n)", "space": "O(n)",
   "intuition": "pass down whether the node would be a root (its parent was deleted). A kept node with isRoot joins the forest; a deleted node makes its children roots. The return value tells the parent whether to keep the link.",
   "steps": ["deleted = val in the set.", "isRoot && !deleted → add.", "Recurse with isRoot = deleted; relink children."],
   "note": "State down (isRoot), link decision up (nil or node).",
   "code": """func delNodes(_ root: TreeNode?, _ to_delete: [Int])
    -> [TreeNode?] {
    let del = Set(to_delete)
    var forest: [TreeNode?] = []
    func dfs(_ n: TreeNode?, _ isRoot: Bool) -> TreeNode? {
        guard let n = n else { return nil }
        let deleted = del.contains(n.val)
        if isRoot && !deleted { forest.append(n) }
        n.left = dfs(n.left, deleted)  // children of a deleted
        n.right = dfs(n.right, deleted)  // node become roots
        return deleted ? nil : n
    }
    _ = dfs(root, true)
    return forest
}"""},
  {"title": "Postorder: fix children first", "time": "O(n)", "space": "O(n)",
   "intuition": "process children before the node. If the node is deleted, its (already processed) children join the forest, and the node returns nil to its parent. The original root is added at the end if it survives.",
   "steps": ["n.left = dfs(left); n.right = dfs(right).", "Deleted → add surviving children; return nil.", "Add root if it survives."],
   "note": "No flag: the deletion is seen from below.",
   "code": """func delNodes(_ root: TreeNode?, _ to_delete: [Int])
    -> [TreeNode?] {
    let del = Set(to_delete)
    var forest: [TreeNode?] = []
    func dfs(_ n: TreeNode?) -> TreeNode? {
        guard let n = n else { return nil }
        n.left = dfs(n.left)
        n.right = dfs(n.right)
        guard del.contains(n.val) else { return n }
        if let l = n.left { forest.append(l) }
        if let r = n.right { forest.append(r) }
        return nil  // cut from the parent
    }
    if let r = dfs(root) { forest.append(r) }
    return forest
}"""},
 ],
 "dry": {"intro": "delete [3, 5] · approach 2",
  "headers": ["Node", "Deleted?", "Forest after"],
  "rows": [["4","no",""],["5","yes (no children)",""],["2","no",""],["6, 7","no",""],["3","yes","[6], [7]"],["1 (root)","no","[6], [7], [1,2,null,4] ✓"]],
  "hit": 5},
 "side": [["isRoot flag", "O(n)", "O(n)", "State down"],
          ["Postorder", "O(n)", "O(n)", "No flag"]],
 "trigger": "Remove nodes and keep the pieces → children of a removed node are <b>new roots</b>; return nil to cut the link.",
 "edges": "Delete the root · delete everything · delete leaves only.",
 "related": "#450 Delete Node in a BST · #669 Trim a Binary Search Tree · #814 Binary Tree Pruning",
 "recall": "n.left = dfs(left); n.right = dfs(right); deleted → add its children, return nil.",
}

FLATTEN_TREE = {
 "id": "flatten-binary-tree", "lc": 114, "title": "Flatten Binary Tree to Linked List", "diff": "Medium",
 "tags": ["DFS", "Preorder", "In place"], "tech": "Right pointers in preorder, lefts nil",
 "problem": ["Flatten the tree in place into a \"linked list\" that follows preorder, using right pointers as next and setting every left to nil.",
             "Reverse preorder (right, left, node) visits nodes from the end of the list backwards, so each node can simply point to the previously visited one."],
 "bullets": ["0 ≤ n ≤ 2000.", "Follow-up: O(1) extra space."],
 "example": "[1,2,5,3,4,null,6]\n→ 1 → 2 → 3 → 4 → 5 → 6",
 "example_note": "Everything ends up on the right; all lefts are nil.",
 "approaches": [
  {"title": "Preorder into an array, relink", "time": "O(n)", "space": "O(n)",
   "intuition": "list the nodes in preorder, then chain them.",
   "steps": ["Collect preorder.", "nodes[i].left = nil; nodes[i].right = nodes[i + 1]."],
   "note": "Simplest to get right.",
   "code": """func flatten(_ root: TreeNode?) {
    var nodes: [TreeNode] = []
    func pre(_ n: TreeNode?) {
        guard let n = n else { return }
        nodes.append(n); pre(n.left); pre(n.right)
    }
    pre(root)
    for (i, n) in nodes.enumerated() {
        n.left = nil
        n.right = i + 1 < nodes.count ? nodes[i + 1] : nil
    }
}"""},
  {"title": "Reverse preorder with prev", "time": "O(n)", "space": "O(h)",
   "intuition": "visit right, then left, then the node: the last list node first. Each node points right at prev (the node after it in the list).",
   "steps": ["dfs(right); dfs(left).", "node.right = prev; node.left = nil; prev = node."],
   "note": "Children are visited before the node changes their links.",
   "code": """func flatten(_ root: TreeNode?) {
    var prev: TreeNode? = nil  // next node in the list
    func dfs(_ n: TreeNode?) {
        guard let n = n else { return }
        dfs(n.right)
        dfs(n.left)
        n.right = prev
        n.left = nil
        prev = n
    }
    dfs(root)
}"""},
  {"title": "Morris-style splice", "time": "O(n)", "space": "O(1)",
   "intuition": "at each node with a left subtree: the left subtree's rightmost node should come just before node.right. Hook node.right onto it, move the left subtree to the right, and continue down the right.",
   "steps": ["pred = rightmost of node.left.", "pred.right = node.right.", "node.right = node.left; node.left = nil.", "Move to node.right."],
   "note": "No recursion and no stack.",
   "code": """func flatten(_ root: TreeNode?) {
    var cur = root
    while let node = cur {
        if let left = node.left {
            var pred = left  // last node of the left part
            while let r = pred.right { pred = r }
            pred.right = node.right
            node.right = left
            node.left = nil
        }
        cur = node.right
    }
}"""},
 ],
 "dry": {"intro": "<code>[1,2,5,3,4,null,6]</code> · approach 3",
  "headers": ["At", "pred", "After the splice"],
  "rows": [["1","4","1 → 2 → (3, 4) … 4 → 5 → 6"],["2","3","2 → 3 → 4 → 5 → 6"],["3, 4, 5, 6","no left","→ 1 2 3 4 5 6 ✓"]],
  "hit": 2},
 "side": [["Array relink", "O(n)", "O(n)", "Simplest"],
          ["Reverse preorder", "O(n)", "O(h)", "Elegant"],
          ["Splice", "O(n)", "O(1)", "Follow-up answer"]],
 "trigger": "Rewire a tree in place along a traversal → visit in <b>reverse order</b> with prev, or splice Morris-style.",
 "edges": "Empty · already a right chain · left-only chain.",
 "related": "#430 Flatten a Multilevel Doubly Linked List · #426 Convert BST to Sorted Doubly Linked List · #897 Increasing Order Search Tree",
 "recall": "pred = rightmost(left); pred.right = node.right; node.right = left; node.left = nil.",
}

MAX_PATH_SUM = {
 "id": "binary-tree-max-path-sum", "lc": 124, "title": "Binary Tree Maximum Path Sum", "diff": "Hard",
 "tags": ["Bottom-up DFS", "Global best"], "tech": "Return the best arm; drop negative arms",
 "problem": ["A path is any sequence of connected nodes (each used once), not necessarily through the root. Return the maximum sum of a non-empty path.",
             "Diameter with values: through its highest node, a path is node + best left arm + best right arm. An arm with a negative sum is better left out (use 0)."],
 "bullets": ["1 ≤ n ≤ 3 · 10⁴; −1000 ≤ val ≤ 1000."],
 "example": "[1,2,3]               → 6\n[-10,9,20,null,null,15,7] → 42\n[-3]                  → -3",
 "example_note": "15 → 20 → 7 skips the negative root.",
 "approaches": [
  {"title": "Best arms recomputed per node", "time": "O(n²) worst", "space": "O(h)",
   "intuition": "for every node, compute the best downward arm on each side from scratch and combine.",
   "steps": ["arm(n) = val + max(0, arm(left), arm(right)).", "best = max over nodes of val + max(0, armL) + max(0, armR)."],
   "note": "Arms are recomputed for each ancestor.",
   "code": """func maxPathSum(_ root: TreeNode?) -> Int {
    func arm(_ n: TreeNode?) -> Int {  // best downward sum
        guard let n = n else { return 0 }
        return n.val + max(0, arm(n.left), arm(n.right))
    }
    var best = Int.min
    func each(_ n: TreeNode?) {
        guard let n = n else { return }
        best = max(best, n.val + max(0, arm(n.left))
                               + max(0, arm(n.right)))
        each(n.left); each(n.right)
    }
    each(root)
    return best
}"""},
  {"title": "One DFS returning the best gain", "time": "O(n)", "space": "O(h)",
   "intuition": "gain(node) = val + max(0, gain(left), gain(right)) is what a parent can use. On the side, best = max(best, val + max(0, l) + max(0, r)), the best path peaking here.",
   "steps": ["l = max(0, gain(left)), r = max(0, gain(right)).", "best = max(best, val + l + r).", "Return val + max(l, r)."],
   "note": "best starts at Int.min so all-negative trees work.",
   "code": """func maxPathSum(_ root: TreeNode?) -> Int {
    var best = Int.min
    func gain(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        let l = max(0, gain(n.left))  // drop negative arms
        let r = max(0, gain(n.right))
        best = max(best, n.val + l + r)  // path peaks at n
        return n.val + max(l, r)  // one arm for the parent
    }
    _ = gain(root)
    return best
}"""},
 ],
 "dry": {"intro": "<code>[−10,9,20,null,null,15,7]</code> · approach 2",
  "headers": ["Node", "l, r", "best", "Returns"],
  "rows": [["9","0, 0","9","9"],["15","0, 0","15","15"],["7","0, 0","15","7"],["20","15, 7","42","35"],["−10","9, 35","42 ✓","25"]],
  "hit": 3},
 "side": [["Arms per node", "O(n²)", "O(h)", "Brute force"],
          ["One DFS", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Best path anywhere with values → <b>return one arm, record both arms + node</b>; clamp arms at 0.",
 "edges": "All negative (single best node) · single node · path through the root not optimal.",
 "related": "#543 Diameter of Binary Tree · #687 Longest Univalue Path · #2538 Difference Between Maximum and Minimum Price Sum",
 "recall": "l, r = max(0, gain(children)); best = max(best, val + l + r); return val + max(l, r).",
}

TRAVERSALS = [PREORDER, INORDER, POSTORDER]
TOP_DOWN = [MAX_DEPTH, SAME_TREE, SYMMETRIC, TREE_PATHS, LEFT_LEAVES, PATH_SUM_II, ROOT_LEAF_NUMBERS,
            GOOD_NODES, MAX_ANCESTOR_DIFF, PATH_SUM_III]
BOTTOM_UP = [INVERT, BALANCED, DIAMETER, SUBTREE, COMPLETE_COUNT, UNIVALUE_PATH, DISTRIBUTE_COINS,
             DUP_SUBTREES, DELETE_FOREST, FLATTEN_TREE, MAX_PATH_SUM]
