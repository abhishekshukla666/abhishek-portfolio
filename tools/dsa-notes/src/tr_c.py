# Binary Tree · Basic BST Operations (7), Inorder Property (8), Navigation and Construction (7), Ordered Set Applications (3).
# Tested in /home/claude/tests/tr_ports_c.py.

INORDER_HELPER = """    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); vals.append(n.val); inorder(n.right)
    }"""

SEARCH_BST = {
 "id": "search-in-bst", "lc": 700, "title": "Search in a Binary Search Tree", "diff": "Easy",
 "tags": ["BST", "Walk down"], "tech": "Go left if smaller, right if bigger",
 "problem": ["Return the node whose value is val (its subtree), or nil.",
             "The BST rule (left &lt; node &lt; right) means every comparison rules out a whole subtree, so the search walks a single path."],
 "bullets": ["1 ≤ n ≤ 5000; values distinct."],
 "example": "[4,2,7,1,3], val = 2 → [2,1,3]\n[4,2,7,1,3], val = 5 → []",
 "example_note": "O(h): log n when balanced, n when skewed.",
 "approaches": [
  {"title": "Recursion", "time": "O(h)", "space": "O(h)",
   "intuition": "equal → found; otherwise recurse into the only side that can contain val.",
   "steps": ["nil → nil.", "val == root.val → root.", "Recurse left or right."],
   "note": "Tail recursion; easy to turn into a loop.",
   "code": """func searchBST(_ root: TreeNode?, _ val: Int) -> TreeNode? {
    guard let root = root else { return nil }
    if val == root.val { return root }
    return searchBST(val < root.val ? root.left : root.right, val)
}"""},
  {"title": "Loop", "time": "O(h)", "space": "O(1)",
   "intuition": "the same walk without the call stack.",
   "steps": ["While cur exists and isn't val: step left or right."],
   "note": "The building block of every BST operation.",
   "code": """func searchBST(_ root: TreeNode?, _ val: Int) -> TreeNode? {
    var cur = root
    while let n = cur, n.val != val {
        cur = val < n.val ? n.left : n.right
    }
    return cur
}"""},
 ],
 "dry": {"intro": "<code>[4,2,7,1,3]</code>, val = 3 · approach 2",
  "headers": ["At", "Compare", "Go"],
  "rows": [["4","3 &lt; 4","left"],["2","3 &gt; 2","right"],["3","equal","found ✓"]],
  "hit": 2},
 "side": [["Recursion", "O(h)", "O(h)", "Short"],
          ["Loop", "O(h)", "O(1)", "Default answer"]],
 "trigger": "Find in a BST → <b>one path down</b>, comparing at each node.",
 "edges": "Not present · root matches · skewed tree.",
 "related": "#701 Insert into a BST · #270 Closest BST Value · #450 Delete Node in a BST",
 "recall": "while cur.val != val: cur = val &lt; cur.val ? left : right.",
}

CLOSEST_BST = {
 "id": "closest-bst-value", "lc": 270, "title": "Closest Binary Search Tree Value", "diff": "Easy",
 "tags": ["BST", "Walk down", "Premium"], "tech": "Check each node on the search path",
 "problem": ["Given a Double target, return the BST value closest to it (the smaller one on a tie).",
             "The closest value is always on the path a search for target would take: anything off that path is farther than some node on it."],
 "bullets": ["1 ≤ n ≤ 10⁴.", "LeetCode Premium problem."],
 "example": "[4,2,5,1,3], target 3.714286 → 4\n[1], target 4.428571 → 1",
 "example_note": "On a tie such as 3.5 between 3 and 4, return 3.",
 "approaches": [
  {"title": "Inorder list, pick the closest", "time": "O(n)", "space": "O(n)",
   "intuition": "list all values (sorted) and take the minimum distance; the first minimum is the smaller value.",
   "steps": ["Inorder into vals.", "vals.min(by: distance)."],
   "note": "Ignores the BST shortcut.",
   "code": """func closestValue(_ root: TreeNode?, _ target: Double) -> Int {
    var vals: [Int] = []
""" + INORDER_HELPER + """
    inorder(root)
    return vals.min {  // the first minimum: smaller on ties
        abs(Double($0) - target) < abs(Double($1) - target)
    }!
}"""},
  {"title": "Walk the search path", "time": "O(h)", "space": "O(1)",
   "intuition": "walk toward target as if searching for it, keeping the best value seen.",
   "steps": ["Better distance, or equal and smaller → best = val.", "Go left if target &lt; val, else right."],
   "note": "Only one root-to-leaf path is examined.",
   "code": """func closestValue(_ root: TreeNode?, _ target: Double) -> Int {
    var cur = root, best = root!.val
    while let n = cur {
        let d = abs(Double(n.val) - target)
        let b = abs(Double(best) - target)
        if d < b || (d == b && n.val < best) { best = n.val }
        cur = target < Double(n.val) ? n.left : n.right
    }
    return best
}"""},
 ],
 "dry": {"intro": "<code>[4,2,5,1,3]</code>, target 3.71 · approach 2",
  "headers": ["At", "Distance", "best", "Go"],
  "rows": [["4","0.29","4","left"],["2","1.71","4","right"],["3","0.71","4","right → nil ✓"]],
  "hit": 2},
 "side": [["Inorder list", "O(n)", "O(n)", "Any tree"],
          ["Search path", "O(h)", "O(1)", "Default answer"]],
 "trigger": "Closest value / floor / ceiling in a BST → <b>walk the search path</b>, tracking the best.",
 "edges": "Ties (smaller wins) · target outside the range · single node.",
 "related": "#272 Closest BST Value II · #700 Search in a BST · #285 Inorder Successor in BST",
 "recall": "walk toward target; update best on a smaller distance (or equal and smaller value).",
}

RANGE_SUM_BST = {
 "id": "range-sum-of-bst", "lc": 938, "title": "Range Sum of BST", "diff": "Easy",
 "tags": ["BST", "Pruned DFS"], "tech": "Skip subtrees that can't be in range",
 "problem": ["Return the sum of values in [low, high].",
             "If a node is below low, its whole left subtree is too; if it's above high, so is its right subtree. Skip those."],
 "bullets": ["1 ≤ n ≤ 2 · 10⁴; values distinct."],
 "example": "[10,5,15,3,7,null,18], [7, 15] → 32\n[10,5,15,3,7,13,18,1,null,6], [6, 10] → 23",
 "example_note": "First: 7 + 10 + 15.",
 "approaches": [
  {"title": "Visit everything", "time": "O(n)", "space": "O(h)",
   "intuition": "plain DFS adding values that fall in range.",
   "steps": ["In range → add.", "Recurse both sides always."],
   "note": "Works for any binary tree.",
   "code": """func rangeSumBST(_ root: TreeNode?, _ low: Int,
                 _ high: Int) -> Int {
    guard let n = root else { return 0 }
    let here = (low...high).contains(n.val) ? n.val : 0
    return here + rangeSumBST(n.left, low, high)
                + rangeSumBST(n.right, low, high)
}"""},
  {"title": "Prune with the BST order", "time": "O(h + k)", "space": "O(h)",
   "intuition": "below low → only the right subtree can help; above high → only the left. Otherwise count it and go both ways.",
   "steps": ["val &lt; low → right only.", "val &gt; high → left only.", "Else val + both."],
   "note": "k = number of nodes in range.",
   "code": """func rangeSumBST(_ root: TreeNode?, _ low: Int,
                 _ high: Int) -> Int {
    guard let n = root else { return 0 }
    if n.val < low { return rangeSumBST(n.right, low, high) }
    if n.val > high { return rangeSumBST(n.left, low, high) }
    return n.val + rangeSumBST(n.left, low, high)
                 + rangeSumBST(n.right, low, high)
}"""},
 ],
 "dry": {"intro": "<code>[10,5,15,3,7,null,18]</code>, [7, 15] · approach 2",
  "headers": ["Node", "Decision", "Adds"],
  "rows": [["10","in range","10"],["5","&lt; 7 → right only",""],["7","in range","7"],["15","in range","15"],["18","&gt; 15 → left only (nil)","→ 32 ✓"]],
  "hit": 4},
 "side": [["Visit all", "O(n)", "O(h)", "Any tree"],
          ["Pruned", "O(h + k)", "O(h)", "Default answer"]],
 "trigger": "Range query on a BST → <b>prune</b> subtrees entirely outside the range.",
 "edges": "Range covers everything · empty range · bounds equal node values.",
 "related": "#669 Trim a Binary Search Tree · #700 Search in a BST",
 "recall": "&lt; low → right; &gt; high → left; else val + both.",
}

TWO_SUM_BST = {
 "id": "two-sum-iv-bst", "lc": 653, "title": "Two Sum IV - Input is a BST", "diff": "Easy",
 "tags": ["BST", "Hash set", "Two pointers"], "tech": "Inorder is sorted → two pointers",
 "problem": ["Return whether two different nodes sum to k.",
             "Any traversal plus a Set works, as for Two Sum. Using the BST: inorder gives a sorted array, and two pointers from both ends finish it."],
 "bullets": ["1 ≤ n ≤ 10⁴."],
 "example": "[5,3,6,2,4,null,7], k = 9  → true\n[5,3,6,2,4,null,7], k = 28 → false",
 "example_note": "2 + 7 = 9.",
 "approaches": [
  {"title": "DFS with a Set of seen values", "time": "O(n)", "space": "O(n)",
   "intuition": "for each node, check whether k − val was seen; then add val.",
   "steps": ["seen.contains(k − val) → true.", "Insert; recurse."],
   "note": "Doesn't use the BST property at all.",
   "code": """func findTarget(_ root: TreeNode?, _ k: Int) -> Bool {
    var seen = Set<Int>()
    func dfs(_ n: TreeNode?) -> Bool {
        guard let n = n else { return false }
        if seen.contains(k - n.val) { return true }
        seen.insert(n.val)
        return dfs(n.left) || dfs(n.right)
    }
    return dfs(root)
}"""},
  {"title": "Inorder array + two pointers", "time": "O(n)", "space": "O(n)",
   "intuition": "inorder gives the values sorted; move i up when the sum is too small and j down when too big.",
   "steps": ["vals = inorder.", "i = 0, j = n − 1; compare vals[i] + vals[j] with k."],
   "note": "With two BST iterators (one forward, one backward) this needs only O(h) memory.",
   "code": """func findTarget(_ root: TreeNode?, _ k: Int) -> Bool {
    var vals: [Int] = []
""" + INORDER_HELPER + """
    inorder(root)
    var i = 0, j = vals.count - 1
    while i < j {
        let s = vals[i] + vals[j]
        if s == k { return true }
        if s < k { i += 1 } else { j -= 1 }
    }
    return false
}"""},
 ],
 "dry": {"intro": "inorder <code>[2,3,4,5,6,7]</code>, k = 9 · approach 2",
  "headers": ["i, j", "Sum", "Move"],
  "rows": [["2, 7","9","found ✓"]],
  "hit": 0},
 "side": [["Set", "O(n)", "O(n)", "Any tree"],
          ["Inorder + two pointers", "O(n)", "O(n)", "Uses BST order"]],
 "trigger": "Pair sum in a BST → <b>inorder (sorted)</b> + two pointers.",
 "edges": "Same node twice (not allowed) · single node · negatives.",
 "related": "#1 Two Sum · #167 Two Sum II · #173 BST Iterator",
 "recall": "inorder → sorted; i, j from both ends.",
}

INSERT_BST = {
 "id": "insert-into-bst", "lc": 701, "title": "Insert into a Binary Search Tree", "diff": "Medium",
 "tags": ["BST", "Walk down"], "tech": "Walk to the empty spot, attach",
 "problem": ["Insert val (not already present) and return the root. Any valid BST is accepted.",
             "Search for val: the search ends at an empty child pointer, which is exactly where val belongs as a new leaf."],
 "bullets": ["0 ≤ n ≤ 10⁴; val is new."],
 "example": "[4,2,7,1,3], val = 5 → [4,2,7,1,3,5]",
 "example_note": "5 becomes 7's left child.",
 "approaches": [
  {"title": "Recursion returning the subtree root", "time": "O(h)", "space": "O(h)",
   "intuition": "insert into the correct subtree and reattach what comes back; nil becomes the new node.",
   "steps": ["nil → TreeNode(val).", "Recurse left or right; reassign.", "Return root."],
   "note": "Reassigning the child handles the empty spot naturally.",
   "code": """func insertIntoBST(_ root: TreeNode?, _ val: Int) -> TreeNode? {
    guard let root = root else { return TreeNode(val) }
    if val < root.val { root.left = insertIntoBST(root.left, val) }
    else { root.right = insertIntoBST(root.right, val) }
    return root
}"""},
  {"title": "Loop to the parent of the empty spot", "time": "O(h)", "space": "O(1)",
   "intuition": "walk down; when the next child is nil, attach the new node there.",
   "steps": ["Empty tree → new node.", "Step until the chosen child is nil; attach."],
   "note": "No recursion.",
   "code": """func insertIntoBST(_ root: TreeNode?, _ val: Int) -> TreeNode? {
    guard let root = root else { return TreeNode(val) }
    var cur = root
    while true {
        if val < cur.val {
            guard let l = cur.left else {
                cur.left = TreeNode(val); break
            }
            cur = l
        } else {
            guard let r = cur.right else {
                cur.right = TreeNode(val); break
            }
            cur = r
        }
    }
    return root
}"""},
 ],
 "dry": {"intro": "<code>[4,2,7,1,3]</code>, val = 5 · approach 2",
  "headers": ["At", "Compare", "Action"],
  "rows": [["4","5 &gt; 4","right"],["7","5 &lt; 7","left is nil → attach ✓"]],
  "hit": 1},
 "side": [["Recursion", "O(h)", "O(h)", "Shortest"],
          ["Loop", "O(h)", "O(1)", "Default answer"]],
 "trigger": "Insert into a BST → <b>search until nil</b>, attach a leaf.",
 "edges": "Empty tree · new min or max · skewed tree.",
 "related": "#700 Search in a BST · #450 Delete Node in a BST",
 "recall": "nil → new node; else recurse into the side and reassign.",
}

DELETE_BST = {
 "id": "delete-node-in-bst", "lc": 450, "title": "Delete Node in a BST", "diff": "Medium",
 "tags": ["BST", "Successor"], "tech": "Two children → copy the successor, delete it",
 "problem": ["Delete the node with value key (if present) and return the root.",
             "Zero or one child: the child replaces the node. Two children: the inorder successor (smallest in the right subtree) can take its place, since it's bigger than everything on the left and smaller than everything else on the right."],
 "bullets": ["0 ≤ n ≤ 10⁴; values distinct.", "Follow-up: O(h)."],
 "example": "[5,3,6,2,4,null,7], key = 3\n→ [5,4,6,2,null,null,7]\nkey = 0 → unchanged",
 "example_note": "3's successor 4 moves up.",
 "approaches": [
  {"title": "Rebuild from the inorder values", "time": "O(n)", "space": "O(n)",
   "intuition": "list the values without key and build a balanced BST from them.",
   "steps": ["Inorder values; remove key.", "Build from the middle out."],
   "note": "Valid output, but rebuilds the whole tree.",
   "code": """func deleteNode(_ root: TreeNode?, _ key: Int) -> TreeNode? {
    var vals: [Int] = []
""" + INORDER_HELPER + """
    inorder(root)
    vals.removeAll { $0 == key }
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2, n = TreeNode(vals[mid])
        n.left = build(lo, mid - 1); n.right = build(mid + 1, hi)
        return n
    }
    return build(0, vals.count - 1)
}"""},
  {"title": "Recursive delete with the successor", "time": "O(h)", "space": "O(h)",
   "intuition": "find key. With one child or none, return the other child. With two, copy the successor's value into the node and delete the successor from the right subtree.",
   "steps": ["key &lt; val / &gt; val → recurse and reattach.", "No left → return right; no right → return left.", "Successor = leftmost of right; copy; delete it."],
   "note": "The successor has no left child, so its own deletion is the easy case.",
   "code": """func deleteNode(_ root: TreeNode?, _ key: Int) -> TreeNode? {
    guard let root = root else { return nil }
    if key < root.val {
        root.left = deleteNode(root.left, key); return root
    }
    if key > root.val {
        root.right = deleteNode(root.right, key); return root
    }
    guard let l = root.left else { return root.right }
    guard let r = root.right else { return l }
    var succ = r  // smallest value in the right subtree
    while let s = succ.left { succ = s }
    root.val = succ.val
    root.right = deleteNode(r, succ.val)
    return root
}"""},
 ],
 "dry": {"intro": "key = 3 · approach 2",
  "headers": ["Step", "Detail"],
  "rows": [["Find 3","5 → left"],["Two children","successor = 4"],["Copy","node becomes 4"],["Delete 4 from the right subtree","leaf → removed ✓"]],
  "hit": 3},
 "side": [["Rebuild", "O(n)", "O(n)", "Simple"],
          ["Successor swap", "O(h)", "O(h)", "Default answer"]],
 "trigger": "Delete from a BST → 0 / 1 child: splice; <b>2 children: replace with the successor</b>.",
 "edges": "Key missing · delete the root · leaf · node with one child.",
 "related": "#701 Insert into a BST · #285 Inorder Successor in BST · #1110 Delete Nodes And Return Forest",
 "recall": "find; no left → right; no right → left; else val = min(right); delete it from right.",
}

TRIM_BST = {
 "id": "trim-a-bst", "lc": 669, "title": "Trim a Binary Search Tree", "diff": "Medium",
 "tags": ["BST", "Recursion"], "tech": "Out-of-range node → replace by its trimmed inner side",
 "problem": ["Remove every value outside [low, high], keeping the relative structure of what remains. Return the new root.",
             "A node below low is gone along with its left subtree, but its right subtree may still have values in range: return the trimmed right subtree in its place. Mirror for above high."],
 "bullets": ["1 ≤ n ≤ 10⁴; values distinct."],
 "example": "[1,0,2], [1, 2] → [1,null,2]\n[3,0,4,null,2,null,null,1], [1, 3]\n→ [3,2,null,1]",
 "example_note": "0 is removed; its right subtree (2 → 1) moves up.",
 "approaches": [
  {"title": "Recursion", "time": "O(n)", "space": "O(h)",
   "intuition": "too small → trim(right); too big → trim(left); in range → trim both children and keep the node.",
   "steps": ["nil → nil.", "Out of range → return the trimmed inner side.", "Else fix both children."],
   "note": "Four lines that read like the rule.",
   "code": """func trimBST(_ root: TreeNode?, _ low: Int,
             _ high: Int) -> TreeNode? {
    guard let root = root else { return nil }
    if root.val < low { return trimBST(root.right, low, high) }
    if root.val > high { return trimBST(root.left, low, high) }
    root.left = trimBST(root.left, low, high)
    root.right = trimBST(root.right, low, high)
    return root
}"""},
  {"title": "Loop: find a valid root, then fix both edges", "time": "O(n)", "space": "O(1)",
   "intuition": "move the root until it's in range. Then walk down the left side: any left child below low is replaced by its right child. Do the mirror on the right side.",
   "steps": ["Step root right / left until in range.", "Left side: l.val &lt; low → cur.left = l.right; else go down.", "Right side mirrored."],
   "note": "Only the two edges can contain out-of-range nodes once the root is valid.",
   "code": """func trimBST(_ root: TreeNode?, _ low: Int,
             _ high: Int) -> TreeNode? {
    var root = root
    while let r = root, r.val < low || r.val > high {
        root = r.val < low ? r.right : r.left
    }
    guard let top = root else { return nil }
    var cur = top
    while let l = cur.left {  // drop values < low
        if l.val < low { cur.left = l.right } else { cur = l }
    }
    cur = top
    while let r = cur.right {  // drop values > high
        if r.val > high { cur.right = r.left } else { cur = r }
    }
    return top
}"""},
 ],
 "dry": {"intro": "<code>[3,0,4,null,2,null,null,1]</code>, [1, 3] · approach 1",
  "headers": ["Node", "Rule", "Returns"],
  "rows": [["4","&gt; 3","trim(left) = nil"],["0","&lt; 1","trim(right) = 2 → 1"],["3","in range","3 with left 2 → 1 ✓"]],
  "hit": 2},
 "side": [["Recursion", "O(n)", "O(h)", "Default answer"],
          ["Loop", "O(n)", "O(1)", "No stack"]],
 "trigger": "Remove a value range from a BST → an out-of-range node is <b>replaced by its trimmed inner subtree</b>.",
 "edges": "Everything trimmed · nothing trimmed · root out of range.",
 "related": "#938 Range Sum of BST · #450 Delete Node in a BST",
 "recall": "&lt; low → trim(right); &gt; high → trim(left); else trim children.",
}

MIN_DIST_BST = {
 "id": "minimum-distance-bst-nodes", "lc": 783, "title": "Minimum Distance Between BST Nodes", "diff": "Easy",
 "tags": ["BST", "Inorder", "prev"], "tech": "Closest pair is adjacent in inorder",
 "problem": ["Return the minimum difference between any two values in the BST.",
             "Inorder lists the values in sorted order, and in a sorted list the closest pair is always adjacent."],
 "bullets": ["2 ≤ n ≤ 100.", "Same as #530."],
 "example": "[4,2,6,1,3] → 1\n[1,0,48,null,null,12,49] → 1",
 "example_note": "Many adjacent pairs differ by 1.",
 "approaches": [
  {"title": "Inorder array, compare neighbours", "time": "O(n)", "space": "O(n)",
   "intuition": "collect the sorted values, then scan adjacent pairs.",
   "steps": ["vals = inorder.", "min of vals[i + 1] − vals[i]."],
   "note": "Simple, with an O(n) array.",
   "code": """func minDiffInBST(_ root: TreeNode?) -> Int {
    var vals: [Int] = []
""" + INORDER_HELPER + """
    inorder(root)
    return zip(vals, vals.dropFirst()).map { $1 - $0 }.min()!
}"""},
  {"title": "Inorder with the previous value", "time": "O(n)", "space": "O(h)",
   "intuition": "during inorder, compare each value with the one visited just before it.",
   "steps": ["prev = nil.", "At each node: best = min(best, val − prev); prev = val."],
   "note": "The \"prev\" pattern behind validate, recover and many more.",
   "code": """func minDiffInBST(_ root: TreeNode?) -> Int {
    var prev: Int? = nil, best = Int.max
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left)
        if let p = prev { best = min(best, n.val - p) }
        prev = n.val
        inorder(n.right)
    }
    inorder(root)
    return best
}"""},
 ],
 "dry": {"intro": "<code>[4,2,6,1,3]</code> · approach 2",
  "headers": ["Visit", "prev", "Difference", "best"],
  "rows": [["1","—","","∞"],["2","1","1","1"],["3","2","1","1"],["4, 6","3, 4","1, 2","1 ✓"]],
  "hit": 3},
 "side": [["Array", "O(n)", "O(n)", "Simple"],
          ["prev", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Anything about <b>sorted neighbours</b> in a BST → inorder with prev.",
 "edges": "Two nodes · skewed tree · large gaps.",
 "related": "#530 Minimum Absolute Difference in BST · #98 Validate BST · #99 Recover BST",
 "recall": "inorder; best = min(best, val − prev); prev = val.",
}

MIN_ABS_BST = {
 "id": "minimum-absolute-difference-bst", "lc": 530, "title": "Minimum Absolute Difference in BST", "diff": "Easy",
 "tags": ["BST", "Inorder", "Morris"], "tech": "Iterative inorder, or Morris for O(1)",
 "problem": ["Return the minimum absolute difference between values of any two nodes.",
             "The same question as #783, so here are the two other ways to walk inorder: with an explicit stack, and with Morris threads in O(1) memory."],
 "bullets": ["2 ≤ n ≤ 10⁴."],
 "example": "[4,2,6,1,3] → 1\n[1,0,48,null,null,12,49] → 1",
 "example_note": "Inorder values are sorted, so check only neighbours.",
 "approaches": [
  {"title": "Iterative inorder with a stack", "time": "O(n)", "space": "O(h)",
   "intuition": "the stack loop from #94, comparing each popped value with the previous one.",
   "steps": ["Push lefts; pop; compare with prev; go right."],
   "note": "No recursion.",
   "code": """func getMinimumDifference(_ root: TreeNode?) -> Int {
    var stack: [TreeNode] = [], cur = root
    var prev: Int? = nil, best = Int.max
    while cur != nil || !stack.isEmpty {
        while let n = cur { stack.append(n); cur = n.left }
        let n = stack.removeLast()
        if let p = prev { best = min(best, n.val - p) }
        prev = n.val
        cur = n.right
    }
    return best
}"""},
  {"title": "Morris inorder", "time": "O(n)", "space": "O(1)",
   "intuition": "threaded inorder (#94, approach 3); \"visit\" means compare with prev.",
   "steps": ["Thread, go left; on return remove the thread and visit."],
   "note": "Restores the tree as it goes.",
   "code": """func getMinimumDifference(_ root: TreeNode?) -> Int {
    var cur = root, prev: Int? = nil, best = Int.max
    func visit(_ v: Int) {
        if let p = prev { best = min(best, v - p) }
        prev = v
    }
    while let n = cur {
        guard let left = n.left else {
            visit(n.val); cur = n.right; continue
        }
        var pred = left
        while let r = pred.right, r !== n { pred = r }
        if pred.right == nil { pred.right = n; cur = left }
        else { pred.right = nil; visit(n.val); cur = n.right }
    }
    return best
}"""},
 ],
 "dry": {"intro": "<code>[4,2,6,1,3]</code> · approach 1",
  "headers": ["Pop", "prev", "best"],
  "rows": [["1","—","∞"],["2","1","1"],["3","2","1"],["4","3","1"],["6","4","1 ✓"]],
  "hit": 4},
 "side": [["Stack inorder", "O(n)", "O(h)", "Iterative"],
          ["Morris", "O(n)", "O(1)", "No extra memory"]],
 "trigger": "Sorted-neighbour question with O(1) memory → <b>Morris inorder</b>.",
 "edges": "Two nodes · chain-shaped tree.",
 "related": "#783 Minimum Distance Between BST Nodes · #94 Inorder Traversal",
 "recall": "inorder (stack or Morris); best = min(best, val − prev).",
}

VALIDATE_BST = {
 "id": "validate-bst", "lc": 98, "title": "Validate Binary Search Tree", "diff": "Medium",
 "tags": ["BST", "Bounds", "Inorder"], "tech": "Each node has an allowed (lo, hi) range",
 "problem": ["Return whether the tree is a valid BST: every value in a left subtree is smaller than the node, every value in a right subtree is larger.",
             "Checking only a node against its children isn't enough: a deep right descendant of a left child must still be smaller than the root. Pass the allowed range down, or check that inorder is strictly increasing."],
 "bullets": ["1 ≤ n ≤ 10⁴; values can be Int32.min or Int32.max."],
 "example": "[2,1,3] → true\n[5,1,4,null,null,3,6] → false\n[5,4,6,null,null,3,7] → false",
 "example_note": "Third: 3 is under 6 (fine locally) but in 5's right subtree.",
 "approaches": [
  {"title": "Inorder must be strictly increasing", "time": "O(n)", "space": "O(h)",
   "intuition": "a BST's inorder is sorted; check each value against the previous one.",
   "steps": ["Inorder; val ≤ prev → false; prev = val."],
   "note": "Stops at the first violation.",
   "code": """func isValidBST(_ root: TreeNode?) -> Bool {
    var prev: Int? = nil
    func inorder(_ n: TreeNode?) -> Bool {
        guard let n = n else { return true }
        guard inorder(n.left) else { return false }
        if let p = prev, n.val <= p { return false }
        prev = n.val
        return inorder(n.right)
    }
    return inorder(root)
}"""},
  {"title": "Pass the allowed range down", "time": "O(n)", "space": "O(h)",
   "intuition": "the root may be anything. Going left caps the range at the node's value; going right raises the floor to it.",
   "steps": ["Outside (lo, hi) → false.", "left: (lo, val); right: (val, hi)."],
   "note": "Optional bounds avoid Int.min / Int.max sentinel edge cases.",
   "code": """func isValidBST(_ root: TreeNode?) -> Bool {
    func valid(_ n: TreeNode?, _ lo: Int?, _ hi: Int?) -> Bool {
        guard let n = n else { return true }
        if let lo = lo, n.val <= lo { return false }
        if let hi = hi, n.val >= hi { return false }
        return valid(n.left, lo, n.val) && valid(n.right, n.val, hi)
    }
    return valid(root, nil, nil)
}"""},
 ],
 "dry": {"intro": "<code>[5,4,6,null,null,3,7]</code> · approach 2",
  "headers": ["Node", "Range", "OK?"],
  "rows": [["5","(−∞, ∞)","yes"],["4","(−∞, 5)","yes"],["6","(5, ∞)","yes"],["3","(5, 6)","no → false ✓"]],
  "hit": 3},
 "side": [["Inorder increasing", "O(n)", "O(h)", "Sorted view"],
          ["Bounds", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Check a BST → <b>range per node</b> (or strictly increasing inorder), not just parent-child pairs.",
 "edges": "Duplicates (invalid) · Int32 extremes · single node.",
 "related": "#99 Recover BST · #333 Largest BST Subtree · #530 Minimum Absolute Difference in BST",
 "recall": "valid(n, lo, hi): lo &lt; val &lt; hi; left (lo, val), right (val, hi).",
}

KTH_SMALLEST_BST = {
 "id": "kth-smallest-bst", "lc": 230, "title": "Kth Smallest Element in a BST", "diff": "Medium",
 "tags": ["BST", "Inorder", "Early stop"], "tech": "Stop the inorder at the k-th pop",
 "problem": ["Return the k-th smallest value (1-indexed).",
             "Inorder visits values in increasing order, so the k-th node visited is the answer. An iterative inorder can stop right there."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁴.", "Follow-up: frequent inserts / deletes → store subtree sizes."],
 "example": "[3,1,4,null,2], k = 1 → 1\n[5,3,6,2,4,null,null,1], k = 3 → 3",
 "example_note": "The early stop makes it O(h + k).",
 "approaches": [
  {"title": "Full inorder, index k − 1", "time": "O(n)", "space": "O(n)",
   "intuition": "list everything in order, then index.",
   "steps": ["vals = inorder; return vals[k − 1]."],
   "note": "Visits the whole tree.",
   "code": """func kthSmallest(_ root: TreeNode?, _ k: Int) -> Int {
    var vals: [Int] = []
""" + INORDER_HELPER + """
    inorder(root)
    return vals[k - 1]
}"""},
  {"title": "Iterative inorder, stop at k", "time": "O(h + k)", "space": "O(h)",
   "intuition": "the stack loop from #94; count pops and return on the k-th.",
   "steps": ["Push lefts; pop; k −= 1; k == 0 → return.", "Go right."],
   "note": "For the follow-up, keep each node's subtree size and walk down by counts.",
   "code": """func kthSmallest(_ root: TreeNode?, _ k: Int) -> Int {
    var stack: [TreeNode] = [], cur = root, k = k
    while true {
        while let n = cur { stack.append(n); cur = n.left }
        let n = stack.removeLast()
        k -= 1
        if k == 0 { return n.val }
        cur = n.right
    }
}"""},
 ],
 "dry": {"intro": "<code>[5,3,6,2,4,null,null,1]</code>, k = 3 · approach 2",
  "headers": ["Pop", "k after"],
  "rows": [["1","2"],["2","1"],["3","0 → 3 ✓"]],
  "hit": 2},
 "side": [["Full inorder", "O(n)", "O(n)", "Simple"],
          ["Early stop", "O(h + k)", "O(h)", "Default answer"]],
 "trigger": "k-th in sorted order in a BST → <b>inorder, stop at k</b>.",
 "edges": "k = 1 (minimum) · k = n (maximum) · skewed tree.",
 "related": "#173 BST Iterator · #94 Inorder Traversal · #215 Kth Largest Element",
 "recall": "push lefts; pop; if --k == 0 return; cur = right.",
}

BST_ITERATOR = {
 "id": "bst-iterator", "lc": 173, "title": "Binary Search Tree Iterator", "diff": "Medium",
 "tags": ["Design", "Inorder", "Stack"], "tech": "The inorder loop, paused between calls",
 "problem": ["Build an iterator over a BST in ascending order: next() returns the next value, hasNext() whether one remains.",
             "Take the iterative inorder loop and pause it between calls: the stack holds the path of nodes still waiting to be visited."],
 "bullets": ["Up to 10⁵ nodes and calls.", "Follow-up: O(1) average time and O(h) memory."],
 "example": "[7,3,15,null,null,9,20]\nnext → 3, next → 7, hasNext → true\nnext → 9, 15, 20; hasNext → false",
 "example_note": "Values come out sorted.",
 "approaches": [
  {"title": "Flatten into an array", "time": "O(n) init, O(1) calls", "space": "O(n)",
   "intuition": "do a full inorder up front, then walk an index.",
   "steps": ["init: inorder into vals.", "next: vals[i]; i += 1."],
   "note": "Fast calls, but O(n) memory.",
   "code": """class BSTIterator {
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
}"""},
  {"title": "Controlled stack of the left spine", "time": "O(1) amortised", "space": "O(h)",
   "intuition": "the stack holds nodes whose left side is done. next() pops one, then pushes the left spine of its right child.",
   "steps": ["init: pushLeft(root).", "next: pop n; pushLeft(n.right); return n.val.", "hasNext: stack not empty."],
   "note": "Each node is pushed and popped once over the whole iteration.",
   "code": """class BSTIterator {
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
}"""},
 ],
 "dry": {"intro": "<code>[7,3,15,null,null,9,20]</code> · approach 2",
  "headers": ["Call", "Returns", "Stack after"],
  "rows": [["init","","7 3"],["next","3","7"],["next","7","15 9"],["next","9","15"],["next","15","20"],["next","20","empty ✓"]],
  "hit": 2},
 "side": [["Flatten", "O(1) / call", "O(n)", "Simple"],
          ["Left-spine stack", "O(1) amortised", "O(h)", "Default answer"]],
 "trigger": "Lazy / step-by-step inorder → keep the <b>left spine</b> on a stack.",
 "edges": "Single node · right-only chain · many hasNext calls.",
 "related": "#94 Inorder Traversal · #230 Kth Smallest Element in a BST · #653 Two Sum IV",
 "recall": "pushLeft(root); next: pop, pushLeft(popped.right).",
}

RECOVER_BST = {
 "id": "recover-bst", "lc": 99, "title": "Recover Binary Search Tree", "diff": "Medium",
 "tags": ["BST", "Inorder", "prev"], "tech": "Find the two inorder drops",
 "problem": ["Exactly two nodes of a BST had their values swapped. Fix the tree without changing its structure.",
             "Inorder should be sorted. A swap creates one or two \"drops\" (prev &gt; current): the first swapped node is prev at the first drop, the second is current at the last drop."],
 "bullets": ["2 ≤ n ≤ 1000.", "Follow-up: O(1) space (Morris)."],
 "example": "[1,3,null,null,2] → [3,1,null,null,2]\n[3,1,4,null,null,2] → [2,1,4,null,null,3]",
 "example_note": "Adjacent swaps give one drop; others give two.",
 "approaches": [
  {"title": "Sort the inorder values, write them back", "time": "O(n log n)", "space": "O(n)",
   "intuition": "collect the nodes in inorder, sort their values, and assign them back in order.",
   "steps": ["nodes = inorder.", "Assign sorted values."],
   "note": "Correct, but heavier than needed.",
   "code": """func recoverTree(_ root: TreeNode?) {
    var nodes: [TreeNode] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); nodes.append(n); inorder(n.right)
    }
    inorder(root)
    let sorted = nodes.map { $0.val }.sorted()
    for (n, v) in zip(nodes, sorted) { n.val = v }
}"""},
  {"title": "Inorder with prev: first and last drop", "time": "O(n)", "space": "O(h)",
   "intuition": "at each drop, the first time record first = prev; every time record second = current. Swap their values at the end.",
   "steps": ["prev.val &gt; n.val → drop.", "first = prev (once); second = n.", "Swap values."],
   "note": "With Morris inorder the same logic runs in O(1) space.",
   "code": """func recoverTree(_ root: TreeNode?) {
    var first: TreeNode? = nil, second: TreeNode? = nil
    var prev: TreeNode? = nil
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left)
        if let p = prev, p.val > n.val {  // order broken here
            if first == nil { first = p }
            second = n
        }
        prev = n
        inorder(n.right)
    }
    inorder(root)
    (first!.val, second!.val) = (second!.val, first!.val)
}"""},
 ],
 "dry": {"intro": "<code>[3,1,4,null,null,2]</code> (inorder 1 3 2 4) · approach 2",
  "headers": ["prev → n", "Drop?", "first, second"],
  "rows": [["1 → 3","no",""],["3 → 2","yes","3, 2"],["2 → 4","no","→ swap 3 and 2 ✓"]],
  "hit": 2},
 "side": [["Sort values", "O(n log n)", "O(n)", "Simple"],
          ["Two drops", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Two elements swapped in a sorted sequence → <b>first drop's left, last drop's right</b>.",
 "edges": "Adjacent swap (one drop) · swap involving the root · n = 2.",
 "related": "#98 Validate BST · #783 Minimum Distance Between BST Nodes",
 "recall": "inorder with prev; at a drop: first = first ?? prev, second = cur; swap values.",
}

SUCCESSOR = {
 "id": "inorder-successor-bst", "lc": 285, "title": "Inorder Successor in BST", "diff": "Medium",
 "tags": ["BST", "Walk down", "Premium"], "tech": "Smallest value greater than p",
 "problem": ["Given the root and a node p, return p's inorder successor: the node with the smallest value greater than p.val, or nil.",
             "Walk down from the root: whenever a node is bigger than p, it's a candidate; look left for a smaller one. Otherwise go right."],
 "bullets": ["1 ≤ n ≤ 10⁴; values distinct.", "LeetCode Premium problem."],
 "example": "[2,1,3], p = 1 → 2\n[5,3,6,2,4,null,null,1], p = 6 → nil",
 "example_note": "6 is the largest value, so it has no successor.",
 "approaches": [
  {"title": "Full inorder, take the next node", "time": "O(n)", "space": "O(n)",
   "intuition": "list the nodes in order and return the one after p.",
   "steps": ["nodes = inorder.", "i = index of p; return nodes[i + 1]."],
   "note": "Ignores the BST shortcut.",
   "code": """func inorderSuccessor(_ root: TreeNode?,
                      _ p: TreeNode?) -> TreeNode? {
    var nodes: [TreeNode] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); nodes.append(n); inorder(n.right)
    }
    inorder(root)
    guard let i = nodes.firstIndex(where: { $0 === p }),
          i + 1 < nodes.count else { return nil }
    return nodes[i + 1]
}"""},
  {"title": "Walk down keeping the best candidate", "time": "O(h)", "space": "O(1)",
   "intuition": "n.val &gt; p.val → n could be the successor; something smaller but still &gt; p would be in its left subtree. Otherwise the successor must be to the right.",
   "steps": ["p.val &lt; n.val → succ = n; go left.", "Else go right."],
   "note": "The same walk with the inequality flipped gives the predecessor.",
   "code": """func inorderSuccessor(_ root: TreeNode?,
                      _ p: TreeNode?) -> TreeNode? {
    var cur = root, succ: TreeNode? = nil
    while let n = cur {
        if p!.val < n.val {
            succ = n  // bigger than p: candidate
            cur = n.left  // try for a smaller one
        } else {
            cur = n.right
        }
    }
    return succ
}"""},
 ],
 "dry": {"intro": "<code>[5,3,6,2,4,null,null,1]</code>, p = 4 · approach 2",
  "headers": ["At", "Compare", "succ", "Go"],
  "rows": [["5","4 &lt; 5","5","left"],["3","4 ≥ 3","5","right"],["4","4 ≥ 4","5","right → nil ✓"]],
  "hit": 2},
 "side": [["Inorder list", "O(n)", "O(n)", "Any tree"],
          ["Walk down", "O(h)", "O(1)", "Default answer"]],
 "trigger": "Next larger value in a BST → <b>walk down</b>, remembering the last node bigger than p.",
 "edges": "p is the maximum (nil) · p has a right subtree · p is the root.",
 "related": "#510 Inorder Successor in BST II · #270 Closest BST Value · #173 BST Iterator",
 "recall": "if p.val &lt; n.val { succ = n; go left } else go right.",
}

SUCCESSOR_II = {
 "id": "inorder-successor-bst-ii", "lc": 510, "title": "Inorder Successor in BST II", "diff": "Medium",
 "tags": ["BST", "Parent pointers", "Premium"], "tech": "Right subtree's leftmost, or climb up from a left child",
 "problem": ["Nodes have a parent pointer and you get only the node (no root). Return its inorder successor.",
             "Two cases. With a right subtree, the successor is that subtree's leftmost node. Without one, climb until you come up from a left child: that parent is next."],
 "bullets": ["1 ≤ n ≤ 10⁴; values distinct.", "LeetCode Premium problem."],
 "example": "[2,1,3], node = 1 → 2\n[5,3,6,2,4,null,null,1], node = 4 → 5",
 "example_note": "4 has no right child; climbing from 4 → 3 (a right child) → 5 (from the left).",
 "approaches": [
  {"title": "Climb to the root, inorder everything", "time": "O(n)", "space": "O(n)",
   "intuition": "find the root through parents, list the inorder, return the next node.",
   "steps": ["root = climb.", "Inorder; index of node; next."],
   "note": "Throws away the parent pointers' advantage.",
   "code": """func inorderSuccessor(_ node: Node?) -> Node? {
    var root = node!
    while let p = root.parent { root = p }
    var order: [Node] = []
    func inorder(_ n: Node?) {
        guard let n = n else { return }
        inorder(n.left); order.append(n); inorder(n.right)
    }
    inorder(root)
    let i = order.firstIndex { $0 === node }!
    return i + 1 < order.count ? order[i + 1] : nil
}"""},
  {"title": "Two cases with parent pointers", "time": "O(h)", "space": "O(1)",
   "intuition": "right subtree → its leftmost. No right subtree → move up while you're a right child; the first parent you reach from a left child is the successor (nil at the root).",
   "steps": ["node.right → go left as far as possible.", "Else climb while cur is its parent's right child.", "Return cur.parent."],
   "note": "Never looks at nodes outside the path.",
   "code": """func inorderSuccessor(_ node: Node?) -> Node? {
    guard let node = node else { return nil }
    if var cur = node.right {  // leftmost of the right subtree
        while let l = cur.left { cur = l }
        return cur
    }
    var cur = node  // climb until coming up from a left child
    while let p = cur.parent, p.right === cur { cur = p }
    return cur.parent
}"""},
 ],
 "dry": {"intro": "node = 4 in <code>[5,3,6,2,4,null,null,1]</code> · approach 2",
  "headers": ["Step", "Detail"],
  "rows": [["Right subtree?","no"],["4 is 3's right child","climb to 3"],["3 is 5's left child","stop → 5 ✓"]],
  "hit": 2},
 "side": [["Inorder all", "O(n)", "O(n)", "Brute force"],
          ["Two cases", "O(h)", "O(1)", "Default answer"]],
 "trigger": "Successor with parent pointers → <b>leftmost of right subtree</b>, or climb to the first left-child ancestor.",
 "edges": "The maximum (nil) · the root · a leaf that's a left child.",
 "related": "#285 Inorder Successor in BST · #173 BST Iterator",
 "recall": "right? leftmost(right) : climb while cur is a right child; return parent.",
}

SORTED_ARRAY_BST = {
 "id": "sorted-array-to-bst", "lc": 108, "title": "Convert Sorted Array to Binary Search Tree", "diff": "Easy",
 "tags": ["Divide and conquer", "Balanced"], "tech": "Middle element is the root",
 "problem": ["Build a height-balanced BST from a sorted array.",
             "Choose the middle element as the root: half the values go left, half go right, and the same rule builds each half."],
 "bullets": ["1 ≤ n ≤ 10⁴; strictly increasing."],
 "example": "[-10,-3,0,5,9] → [0,-3,9,-10,null,5]\n[1,3] → [3,1] or [1,null,3]",
 "example_note": "Several balanced answers are accepted.",
 "approaches": [
  {"title": "Recursion on slices", "time": "O(n log n)", "space": "O(n)",
   "intuition": "root = middle; recurse on the left and right slices (copied).",
   "steps": ["Empty → nil.", "mid = count / 2.", "Build both halves."],
   "note": "Array(…) copies each half.",
   "code": """func sortedArrayToBST(_ nums: [Int]) -> TreeNode? {
    guard !nums.isEmpty else { return nil }
    let mid = nums.count / 2
    let root = TreeNode(nums[mid])
    root.left = sortedArrayToBST(Array(nums[..<mid]))
    root.right = sortedArrayToBST(Array(nums[(mid + 1)...]))
    return root
}"""},
  {"title": "Recursion on index ranges", "time": "O(n)", "space": "O(log n)",
   "intuition": "the same split, passing lo and hi instead of copying.",
   "steps": ["build(lo, hi): lo &gt; hi → nil.", "mid = (lo + hi) / 2."],
   "note": "Each element becomes one node; no copying.",
   "code": """func sortedArrayToBST(_ nums: [Int]) -> TreeNode? {
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2
        let root = TreeNode(nums[mid])
        root.left = build(lo, mid - 1)
        root.right = build(mid + 1, hi)
        return root
    }
    return build(0, nums.count - 1)
}"""},
 ],
 "dry": {"intro": "<code>[-10,-3,0,5,9]</code> · approach 2",
  "headers": ["Range", "mid", "Root"],
  "rows": [["0…4","2","0"],["0…1","0","−10 (right child −3)"],["3…4","3","5 (right child 9) ✓"]],
  "hit": 2},
 "side": [["Slices", "O(n log n)", "O(n)", "Short"],
          ["Index ranges", "O(n)", "O(log n)", "Default answer"]],
 "trigger": "Balanced BST from sorted data → <b>middle as root</b>, recurse on halves.",
 "edges": "One element · two elements · large n.",
 "related": "#109 Convert Sorted List to BST · #1382 Balance a BST",
 "recall": "build(lo, hi): mid root; left build(lo, mid − 1); right build(mid + 1, hi).",
}

LCA_BST = {
 "id": "lca-of-bst", "lc": 235, "title": "Lowest Common Ancestor of a Binary Search Tree", "diff": "Medium",
 "tags": ["BST", "Walk down"], "tech": "First node between p and q",
 "problem": ["Return the lowest common ancestor of p and q in a BST.",
             "Walk from the root: if both values are smaller, the LCA is to the left; if both are bigger, to the right. The first node where they split (or that equals one of them) is the LCA."],
 "bullets": ["2 ≤ n ≤ 10⁵; p ≠ q; both exist."],
 "example": "[6,2,8,0,4,7,9,null,null,3,5]\np = 2, q = 8 → 6\np = 2, q = 4 → 2",
 "example_note": "No parent maps or full searches needed.",
 "approaches": [
  {"title": "Recursion", "time": "O(h)", "space": "O(h)",
   "intuition": "both smaller → recurse left; both bigger → right; otherwise this node.",
   "steps": ["Compare with p.val and q.val.", "Split → return root."],
   "note": "Same decision as the loop.",
   "code": """func lowestCommonAncestor(_ root: TreeNode?, _ p: TreeNode?,
                          _ q: TreeNode?) -> TreeNode? {
    guard let root = root, let p = p, let q = q else { return nil }
    if p.val < root.val && q.val < root.val {
        return lowestCommonAncestor(root.left, p, q)
    }
    if p.val > root.val && q.val > root.val {
        return lowestCommonAncestor(root.right, p, q)
    }
    return root  // they split here (or one is root)
}"""},
  {"title": "Loop", "time": "O(h)", "space": "O(1)",
   "intuition": "keep stepping toward the side that holds both values.",
   "steps": ["hi &lt; val → left; lo &gt; val → right; else return."],
   "note": "Much simpler than #236 thanks to the ordering.",
   "code": """func lowestCommonAncestor(_ root: TreeNode?, _ p: TreeNode?,
                          _ q: TreeNode?) -> TreeNode? {
    let lo = min(p!.val, q!.val), hi = max(p!.val, q!.val)
    var cur = root
    while let n = cur {
        if hi < n.val { cur = n.left }  // both smaller
        else if lo > n.val { cur = n.right }  // both bigger
        else { return n }
    }
    return nil
}"""},
 ],
 "dry": {"intro": "p = 3, q = 5 · approach 2",
  "headers": ["At", "Compare", "Go"],
  "rows": [["6","both &lt; 6","left"],["2","both &gt; 2","right"],["4","3 &lt; 4 &lt; 5","return 4 ✓"]],
  "hit": 2},
 "side": [["Recursion", "O(h)", "O(h)", "Short"],
          ["Loop", "O(h)", "O(1)", "Default answer"]],
 "trigger": "LCA in a BST → <b>walk down until p and q are on different sides</b>.",
 "edges": "p ancestor of q · p and q in different subtrees of the root.",
 "related": "#236 LCA of a Binary Tree · #700 Search in a BST",
 "recall": "both &lt; val → left; both &gt; val → right; else this node.",
}

SORTED_LIST_BST = {
 "id": "sorted-list-to-bst", "lc": 109, "title": "Convert Sorted List to Binary Search Tree", "diff": "Medium",
 "tags": ["Divide and conquer", "Inorder simulation"], "tech": "Build in inorder, consuming the list",
 "problem": ["Build a height-balanced BST from a sorted linked list.",
             "Copy to an array and use #108, or notice that an inorder walk visits nodes in list order: build the left subtree first (it consumes the first half of the list), then the root from the current list node, then the right."],
 "bullets": ["0 ≤ n ≤ 2 · 10⁴."],
 "example": "-10 → -3 → 0 → 5 → 9\n→ [0,-3,9,-10,null,5]",
 "example_note": "Any balanced BST is accepted.",
 "approaches": [
  {"title": "Copy to an array, then #108", "time": "O(n)", "space": "O(n)",
   "intuition": "random access makes the middle easy.",
   "steps": ["vals = list values.", "build(lo, hi) with the middle as root."],
   "note": "Simple; O(n) extra for the array.",
   "code": """func sortedListToBST(_ head: ListNode?) -> TreeNode? {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2, root = TreeNode(vals[mid])
        root.left = build(lo, mid - 1)
        root.right = build(mid + 1, hi)
        return root
    }
    return build(0, vals.count - 1)
}"""},
  {"title": "Inorder simulation", "time": "O(n)", "space": "O(log n)",
   "intuition": "build(lo, hi) creates the subtree for list positions lo…hi in inorder: left part first, then the root takes the current list node and advances it, then the right part.",
   "steps": ["n = length; cur = head.", "build(lo, hi): left = build(lo, mid − 1).", "root = cur; cur = cur.next; right = build(mid + 1, hi)."],
   "note": "The list is read exactly once, in order.",
   "code": """func sortedListToBST(_ head: ListNode?) -> TreeNode? {
    var n = 0, cur = head
    while let x = cur { n += 1; cur = x.next }
    cur = head
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2
        let left = build(lo, mid - 1)  // uses the first half
        let root = TreeNode(cur!.val)
        cur = cur!.next
        root.left = left
        root.right = build(mid + 1, hi)
        return root
    }
    return build(0, n - 1)
}"""},
 ],
 "dry": {"intro": "<code>-10 → -3 → 0 → 5 → 9</code> · approach 2",
  "headers": ["Call (lo…hi)", "Root takes", "List now at"],
  "rows": [["0…1 → 0…−1, then","−10","−3"],["1…1","−3","0"],["0…4 (root)","0","5"],["3…4","5, then 9","end ✓"]],
  "hit": 2},
 "side": [["Array + #108", "O(n)", "O(n)", "Simple"],
          ["Inorder simulation", "O(n)", "O(log n)", "Default answer"]],
 "trigger": "Balanced BST from a sorted <b>stream / list</b> → build in inorder, consuming one item per node.",
 "edges": "Empty · one node · two nodes.",
 "related": "#108 Sorted Array to BST · #876 Middle of the Linked List",
 "recall": "left = build(lo, mid − 1); root = cur; cur = next; right = build(mid + 1, hi).",
}

BST_FROM_PREORDER = {
 "id": "bst-from-preorder", "lc": 1008, "title": "Construct Binary Search Tree from Preorder Traversal", "diff": "Medium",
 "tags": ["BST", "Bounds", "Preorder"], "tech": "Each subtree has an upper bound",
 "problem": ["Rebuild a BST from its preorder traversal.",
             "In preorder, a root is followed by its left subtree (values below it) and then its right subtree. Build recursively: keep taking values while they're below the current bound."],
 "bullets": ["1 ≤ n ≤ 100; values distinct."],
 "example": "[8,5,1,7,10,12]\n→ [8,5,10,1,7,null,12]",
 "example_note": "After 8: 5, 1, 7 are below 8 (left); 10, 12 go right.",
 "approaches": [
  {"title": "Insert each value", "time": "O(n²) worst", "space": "O(h)",
   "intuition": "inserting values in preorder into an empty BST reproduces the same tree.",
   "steps": ["root = first; insert the rest one by one."],
   "note": "A sorted input makes each insert O(n).",
   "code": """func bstFromPreorder(_ preorder: [Int]) -> TreeNode? {
    func insert(_ n: TreeNode?, _ v: Int) -> TreeNode {
        guard let n = n else { return TreeNode(v) }
        if v < n.val { n.left = insert(n.left, v) }
        else { n.right = insert(n.right, v) }
        return n
    }
    var root: TreeNode? = nil
    for v in preorder { root = insert(root, v) }
    return root
}"""},
  {"title": "One pass with an upper bound", "time": "O(n)", "space": "O(h)",
   "intuition": "build(bound) takes the next value only if it's below bound. The left child's bound is the node's value; the right child keeps the parent's bound.",
   "steps": ["i = 0; build(Int.max).", "preorder[i] ≥ bound → nil.", "Node; left = build(val); right = build(bound)."],
   "note": "Each value is read once.",
   "code": """func bstFromPreorder(_ preorder: [Int]) -> TreeNode? {
    var i = 0
    func build(_ bound: Int) -> TreeNode? {  // values < bound
        guard i < preorder.count, preorder[i] < bound else {
            return nil
        }
        let root = TreeNode(preorder[i]); i += 1
        root.left = build(root.val)
        root.right = build(bound)
        return root
    }
    return build(Int.max)
}"""},
 ],
 "dry": {"intro": "<code>[8,5,1,7,10,12]</code> · approach 2",
  "headers": ["Value", "Bound", "Placed as"],
  "rows": [["8","∞","root"],["5","8","8.left"],["1","5","5.left"],["7","8 (5's right)","5.right"],["10","∞ (8's right)","8.right"],["12","∞","10.right ✓"]],
  "hit": 4},
 "side": [["Insert each", "O(n²)", "O(h)", "Simple"],
          ["Upper bound", "O(n)", "O(h)", "Default answer"]],
 "trigger": "BST from preorder → recurse with an <b>upper bound</b>; stop when the next value exceeds it.",
 "edges": "Increasing (right chain) · decreasing (left chain) · single value.",
 "related": "#105 Construct from Preorder and Inorder · #449 Serialize and Deserialize BST · #654 Maximum Binary Tree",
 "recall": "build(bound): take next if &lt; bound; left = build(val); right = build(bound).",
}

BALANCE_BST = {
 "id": "balance-a-bst", "lc": 1382, "title": "Balance a Binary Search Tree", "diff": "Medium",
 "tags": ["Inorder", "Divide and conquer"], "tech": "Inorder, then middle-out rebuild",
 "problem": ["Return a balanced BST with the same values.",
             "Inorder gives the values sorted; building middle-out from a sorted list gives a balanced tree (#108). The nodes themselves can be reused."],
 "bullets": ["1 ≤ n ≤ 10⁴."],
 "example": "[1,null,2,null,3,null,4]\n→ [2,1,3,null,null,null,4]",
 "example_note": "Any balanced answer is accepted.",
 "approaches": [
  {"title": "Inorder values, build new nodes", "time": "O(n)", "space": "O(n)",
   "intuition": "collect the sorted values and build a fresh balanced tree.",
   "steps": ["vals = inorder.", "#108 on vals."],
   "note": "Allocates n new nodes.",
   "code": """func balanceBST(_ root: TreeNode?) -> TreeNode? {
    var vals: [Int] = []
""" + INORDER_HELPER + """
    inorder(root)
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2, n = TreeNode(vals[mid])
        n.left = build(lo, mid - 1); n.right = build(mid + 1, hi)
        return n
    }
    return build(0, vals.count - 1)
}"""},
  {"title": "Inorder nodes, relink them", "time": "O(n)", "space": "O(n)",
   "intuition": "collect the nodes themselves in inorder and rewire their children middle-out.",
   "steps": ["nodes = inorder.", "build: mid node; set its left and right."],
   "note": "No allocation; every child pointer is overwritten.",
   "code": """func balanceBST(_ root: TreeNode?) -> TreeNode? {
    var nodes: [TreeNode] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); nodes.append(n); inorder(n.right)
    }
    inorder(root)
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2, n = nodes[mid]
        n.left = build(lo, mid - 1)
        n.right = build(mid + 1, hi)
        return n
    }
    return build(0, nodes.count - 1)
}""",
   "why": "<b>O(1) extra space:</b> the Day–Stout–Warren algorithm rotates the tree into a right chain (a \"vine\") and then back into a balanced tree with left rotations."},
 ],
 "dry": {"intro": "<code>[1,null,2,null,3,null,4]</code> · approach 2",
  "headers": ["Range", "mid node", "Children"],
  "rows": [["0…3","2 (index 1)","1, and 3…4"],["2…3","3","right 4 ✓"]],
  "hit": 1},
 "side": [["New nodes", "O(n)", "O(n)", "Simplest"],
          ["Reuse nodes", "O(n)", "O(n)", "No allocation"]],
 "trigger": "Rebalance a BST → <b>inorder + middle-out rebuild</b>.",
 "edges": "Already balanced · chain · single node.",
 "related": "#108 Sorted Array to BST · #110 Balanced Binary Tree",
 "recall": "inorder nodes; build(lo, hi) with nodes[mid] as root.",
}

BST_TO_DLL = {
 "id": "bst-to-sorted-dll", "lc": 426, "title": "Convert Binary Search Tree to Sorted Doubly Linked List", "diff": "Medium",
 "tags": ["Inorder", "In place", "Premium"], "tech": "Inorder with prev; close the circle",
 "problem": ["Convert the BST in place into a sorted circular doubly linked list: left = previous, right = next, and the first and last nodes linked to each other. Return the smallest node.",
             "Inorder visits nodes in sorted order; link each node to the one visited just before it. At the end, connect the last back to the first."],
 "bullets": ["0 ≤ n ≤ 2000; values distinct.", "LeetCode Premium problem."],
 "example": "[4,2,5,1,3]\n→ 1 ⇄ 2 ⇄ 3 ⇄ 4 ⇄ 5 ⇄ (back to 1)",
 "example_note": "Return the node holding 1.",
 "approaches": [
  {"title": "Collect nodes, link in order", "time": "O(n)", "space": "O(n)",
   "intuition": "list the nodes in inorder, then link each to its neighbours, wrapping at both ends.",
   "steps": ["nodes = inorder.", "nodes[i].right = nodes[(i + 1) % n]; left mirrors."],
   "note": "Clear; O(n) extra.",
   "code": """func treeToDoublyList(_ root: Node?) -> Node? {
    var nodes: [Node] = []
    func inorder(_ n: Node?) {
        guard let n = n else { return }
        inorder(n.left); nodes.append(n); inorder(n.right)
    }
    inorder(root)
    let n = nodes.count
    for (i, node) in nodes.enumerated() {
        node.right = nodes[(i + 1) % n]
        node.left = nodes[(i + n - 1) % n]
    }
    return nodes.first
}"""},
  {"title": "Inorder with first and prev", "time": "O(n)", "space": "O(h)",
   "intuition": "visiting a node: if there's a prev, link prev ⇄ node; else this is the first node. Finally link last ⇄ first.",
   "steps": ["Inorder.", "prev.right = n; n.left = prev (or first = n).", "first.left = prev; prev.right = first."],
   "note": "Safe because a node's left subtree is finished before its left pointer is changed.",
   "code": """func treeToDoublyList(_ root: Node?) -> Node? {
    var first: Node? = nil, prev: Node? = nil
    func inorder(_ n: Node?) {
        guard let n = n else { return }
        inorder(n.left)
        if let p = prev { p.right = n; n.left = p }
        else { first = n }  // the smallest node
        prev = n
        inorder(n.right)
    }
    inorder(root)
    first?.left = prev  // close the circle
    prev?.right = first
    return first
}"""},
 ],
 "dry": {"intro": "<code>[4,2,5,1,3]</code> · approach 2",
  "headers": ["Visit", "Link", "prev"],
  "rows": [["1","first = 1","1"],["2","1 ⇄ 2","2"],["3, 4, 5","2 ⇄ 3 ⇄ 4 ⇄ 5","5"],["End","5 ⇄ 1 ✓",""]],
  "hit": 3},
 "side": [["Array", "O(n)", "O(n)", "Simplest"],
          ["first + prev", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Thread a BST into sorted order in place → <b>inorder with prev</b>.",
 "edges": "Empty (nil) · single node (points to itself) · skewed tree.",
 "related": "#114 Flatten Binary Tree to Linked List · #897 Increasing Order Search Tree",
 "recall": "inorder: prev ⇄ n (or first = n); prev = n; finally first ⇄ prev.",
}

LARGEST_BST = {
 "id": "largest-bst-subtree", "lc": 333, "title": "Largest BST Subtree", "diff": "Medium",
 "tags": ["Bottom-up DFS", "Premium"], "tech": "Return (size, min, max) or nil",
 "problem": ["Return the size of the largest subtree (a node with all its descendants) that is a valid BST.",
             "A node's subtree is a BST when both children's subtrees are BSTs and left max &lt; node &lt; right min. Return that summary from each subtree instead of re-validating."],
 "bullets": ["0 ≤ n ≤ 10⁴.", "LeetCode Premium problem. Follow-up: O(n)."],
 "example": "[10,5,15,1,8,null,7] → 3\n[4,2,7,2,3,5,null,2,null,null,null,null,null,1] → 2",
 "example_note": "First: the subtree 5 → (1, 8).",
 "approaches": [
  {"title": "Validate and count at every node", "time": "O(n²)", "space": "O(h)",
   "intuition": "for each node, check whether its subtree is a BST (with bounds); if so, count it.",
   "steps": ["valid(root) → size; else max of the children's answers."],
   "note": "Each check walks the whole subtree.",
   "code": """func largestBSTSubtree(_ root: TreeNode?) -> Int {
    func valid(_ n: TreeNode?, _ lo: Int, _ hi: Int) -> Bool {
        guard let n = n else { return true }
        return lo < n.val && n.val < hi
            && valid(n.left, lo, n.val) && valid(n.right, n.val, hi)
    }
    func size(_ n: TreeNode?) -> Int {
        n.map { 1 + size($0.left) + size($0.right) } ?? 0
    }
    guard let root = root else { return 0 }
    if valid(root, Int.min, Int.max) { return size(root) }
    return max(largestBSTSubtree(root.left),
               largestBSTSubtree(root.right))
}"""},
  {"title": "Postorder returning (size, min, max)", "time": "O(n)", "space": "O(h)",
   "intuition": "each call returns its subtree's size, min and max if it's a BST, or nil. Empty trees return size 0 with min = +∞, max = −∞ so any value fits.",
   "steps": ["l, r = both children (always compute both).", "Both BSTs and l.hi &lt; val &lt; r.lo → BST; update best.", "Else nil."],
   "note": "Compute both children before checking, so best is updated everywhere.",
   "code": """func largestBSTSubtree(_ root: TreeNode?) -> Int {
    var best = 0
    // (size, min, max) if the subtree is a BST, else nil
    func dfs(_ n: TreeNode?) -> (size: Int, lo: Int, hi: Int)? {
        guard let n = n else { return (0, Int.max, Int.min) }
        let left = dfs(n.left), right = dfs(n.right)  // both!
        guard let l = left, let r = right,
              l.hi < n.val, n.val < r.lo else { return nil }
        let size = l.size + r.size + 1
        best = max(best, size)
        return (size, min(l.lo, n.val), max(r.hi, n.val))
    }
    _ = dfs(root)
    return best
}"""},
 ],
 "dry": {"intro": "<code>[10,5,15,1,8,null,7]</code> · approach 2",
  "headers": ["Node", "Children", "Returns"],
  "rows": [["1, 8","empty","(1, …) each"],["5","1 &lt; 5 &lt; 8","(3, 1, 8) → best 3"],["7","empty","(1, 7, 7)"],["15","right min 7 &lt; 15","nil"],["10","right nil","nil → 3 ✓"]],
  "hit": 1},
 "side": [["Validate each", "O(n²)", "O(h)", "Brute force"],
          ["(size, min, max)", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Largest subtree with a property → return a <b>summary tuple</b> bottom-up (or nil when it fails).",
 "edges": "Empty · whole tree is a BST · duplicates (not BST).",
 "related": "#98 Validate BST · #1373 Maximum Sum BST in Binary Tree",
 "recall": "dfs → (size, lo, hi)?; BST iff both children BST and l.hi &lt; val &lt; r.lo.",
}

CALENDAR_I = {
 "id": "my-calendar-i", "lc": 729, "title": "My Calendar I", "diff": "Medium",
 "tags": ["Ordered set", "Binary search"], "tech": "Only the neighbours in sorted order can clash",
 "problem": ["book(start, end) adds [start, end) if it doesn't overlap any existing booking; return whether it was added.",
             "Keep bookings sorted by start. A new interval can only clash with the booking just before it or just after it."],
 "bullets": ["0 ≤ start &lt; end ≤ 10⁹; up to 1000 calls.", "Swift has no TreeMap: use a sorted array + binary search."],
 "example": "book(10, 20) → true\nbook(15, 25) → false\nbook(20, 30) → true",
 "example_note": "[20, 30) touches [10, 20) but doesn't overlap.",
 "approaches": [
  {"title": "Check every booking", "time": "O(n) per book", "space": "O(n)",
   "intuition": "two half-open intervals overlap iff start &lt; e and s &lt; end.",
   "steps": ["Any overlap → false.", "Else append."],
   "note": "Fine at 1000 calls.",
   "code": """class MyCalendar {
    private var booked: [(Int, Int)] = []
    func book(_ start: Int, _ end: Int) -> Bool {
        for (s, e) in booked where start < e && s < end {
            return false  // overlaps [s, e)
        }
        booked.append((start, end))
        return true
    }
}"""},
  {"title": "Sorted array + binary search", "time": "O(log n) search + O(n) insert", "space": "O(n)",
   "intuition": "find the first booking whose start ≥ start. It must start at or after end; the booking before it must end at or before start.",
   "steps": ["lo = lower bound of start.", "starts[lo] &lt; end → false.", "ends[lo − 1] &gt; start → false.", "Insert at lo."],
   "note": "A balanced BST (TreeMap) would make the insert O(log n) too.",
   "code": """class MyCalendar {
    private var starts: [Int] = [], ends: [Int] = []  // sorted
    func book(_ start: Int, _ end: Int) -> Bool {
        var lo = 0, hi = starts.count  // first start >= start
        while lo < hi {
            let mid = (lo + hi) / 2
            if starts[mid] < start { lo = mid + 1 } else { hi = mid }
        }
        if lo < starts.count && starts[lo] < end { return false }
        if lo > 0 && ends[lo - 1] > start { return false }
        starts.insert(start, at: lo)
        ends.insert(end, at: lo)
        return true
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "lo", "Neighbours", "Result"],
  "rows": [["(10, 20)","0","none","true"],["(15, 25)","1","before ends 20 &gt; 15","false"],["(20, 30)","1","before ends 20 ≤ 20","true ✓"]],
  "hit": 2},
 "side": [["Scan all", "O(n) / call", "O(n)", "Simple"],
          ["Sorted + binary search", "O(log n) + insert", "O(n)", "Default answer"]],
 "trigger": "Insert intervals without overlap → keep them <b>sorted</b>; check only the <b>neighbours</b>.",
 "edges": "Touching intervals (allowed) · inside another · before everything.",
 "related": "#731 My Calendar II · #732 My Calendar III · #56 Merge Intervals",
 "recall": "lo = first start ≥ start; clash if starts[lo] &lt; end or ends[lo − 1] &gt; start.",
}

CALENDAR_II = {
 "id": "my-calendar-ii", "lc": 731, "title": "My Calendar II", "diff": "Medium",
 "tags": ["Sweep line", "Intervals"], "tech": "Refuse if anything would be booked three times",
 "problem": ["book(start, end) adds [start, end) unless it would create a triple booking (some time covered by three events). Double bookings are fine.",
             "Keep the double-booked parts separately: a new event is refused if it overlaps any of them. Or sweep over all boundaries counting how many events are active."],
 "bullets": ["0 ≤ start &lt; end ≤ 10⁹; up to 1000 calls."],
 "example": "book(10,20) → true\nbook(50,60) → true\nbook(10,40) → true\nbook(5,15)  → false\nbook(5,10)  → true\nbook(25,55) → true",
 "example_note": "[5, 15) would triple-book [10, 15).",
 "approaches": [
  {"title": "Sweep line over boundary counts", "time": "O(n log n) per book", "space": "O(n)",
   "intuition": "+1 at each start, −1 at each end. Add the new event, sweep the boundaries in order, and if the running count ever reaches 3, undo and refuse.",
   "steps": ["delta[start] += 1; delta[end] −= 1.", "Sweep sorted keys; active ≥ 3 → undo, false."],
   "note": "Generalises to \"at most k overlaps\" (and to #732).",
   "code": """class MyCalendarTwo {
    private var delta: [Int: Int] = [:]
    func book(_ start: Int, _ end: Int) -> Bool {
        delta[start, default: 0] += 1
        delta[end, default: 0] -= 1
        var active = 0
        for key in delta.keys.sorted() {
            active += delta[key]!
            if active >= 3 {  // undo and refuse
                delta[start]! -= 1; delta[end]! += 1
                return false
            }
        }
        return true
    }
}"""},
  {"title": "Bookings + double-booked overlaps", "time": "O(n) per book", "space": "O(n)",
   "intuition": "overlaps holds every region booked twice. The new event may not touch any of them; otherwise record its overlaps with existing bookings as new double regions.",
   "steps": ["Overlaps an overlap → false.", "For each booking it overlaps: add the intersection to overlaps.", "Add the booking."],
   "note": "Linear per call, no sorting.",
   "code": """class MyCalendarTwo {
    private var booked: [(Int, Int)] = []
    private var overlaps: [(Int, Int)] = []  // booked twice
    func book(_ start: Int, _ end: Int) -> Bool {
        for (s, e) in overlaps where start < e && s < end {
            return false  // would be a triple booking
        }
        for (s, e) in booked where start < e && s < end {
            overlaps.append((max(s, start), min(e, end)))
        }
        booked.append((start, end))
        return true
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "Hits an overlap?", "New overlaps", "Result"],
  "rows": [["(10, 20), (50, 60)","no","","true, true"],["(10, 40)","no","[10, 20)","true"],["(5, 15)","[10, 20)","","false"],["(5, 10)","no","","true"],["(25, 55)","no","[25, 40), [50, 55)","true ✓"]],
  "hit": 3},
 "side": [["Sweep line", "O(n log n)", "O(n)", "Any k"],
          ["Overlap list", "O(n)", "O(n)", "Default for k = 2"]],
 "trigger": "Limit how many intervals may overlap → <b>sweep line</b> counts, or track the overlaps themselves.",
 "edges": "Touching endpoints · same interval three times · nested intervals.",
 "related": "#729 My Calendar I · #732 My Calendar III · #253 Meeting Rooms II",
 "recall": "Refuse if it hits a double region; else add its intersections with bookings as double regions.",
}

STOCK_PRICE = {
 "id": "stock-price-fluctuation", "lc": 2034, "title": "Stock Price Fluctuation", "diff": "Medium",
 "tags": ["Ordered multiset", "Hash map", "Design"], "tech": "Map for prices, sorted store for min / max",
 "problem": ["update(timestamp, price) records a price (or corrects an earlier one at that timestamp). current() returns the price at the latest timestamp; maximum() and minimum() the extremes over all current records.",
             "A dictionary handles updates and corrections. For max and min you need the current prices kept in order, with corrections removing the old price."],
 "bullets": ["1 ≤ timestamp, price ≤ 10⁹; up to 10⁵ calls.", "Swift has no sorted multiset or heap built in."],
 "example": "update(1, 10), update(2, 5)\ncurrent() → 5, maximum() → 10\nupdate(1, 3)  // correction\nmaximum() → 5\nupdate(4, 2), minimum() → 2",
 "example_note": "After the correction, 10 is gone.",
 "approaches": [
  {"title": "Dictionary + scan for min / max", "time": "O(n) for max / min", "space": "O(n)",
   "intuition": "store price per timestamp and the latest timestamp; scan the values when asked for an extreme.",
   "steps": ["update: price[t] = p; latest = max(latest, t).", "maximum / minimum: scan values."],
   "note": "Updates are O(1); queries are slow.",
   "code": """class StockPrice {
    private var price: [Int: Int] = [:], latest = 0
    func update(_ timestamp: Int, _ p: Int) {
        price[timestamp] = p
        latest = max(latest, timestamp)
    }
    func current() -> Int { price[latest]! }
    func maximum() -> Int { price.values.max()! }
    func minimum() -> Int { price.values.min()! }
}"""},
  {"title": "Dictionary + sorted array of prices", "time": "O(log n) search, O(n) shift", "space": "O(n)",
   "intuition": "keep every current price in a sorted array. A correction removes the old price (found by binary search) before inserting the new one. Max and min are the ends.",
   "steps": ["Old price at t → remove it.", "Insert p at its lower bound.", "first / last for min / max."],
   "note": "Two heaps with lazy deletion would give O(log n) updates; this keeps O(1) queries.",
   "code": """class StockPrice {
    private var price: [Int: Int] = [:], latest = 0
    private var sorted: [Int] = []  // current prices, ascending
    func update(_ timestamp: Int, _ p: Int) {
        if let old = price[timestamp] {  // a correction
            sorted.remove(at: lowerBound(old))
        }
        sorted.insert(p, at: lowerBound(p))
        price[timestamp] = p
        latest = max(latest, timestamp)
    }
    func current() -> Int { price[latest]! }
    func maximum() -> Int { sorted.last! }
    func minimum() -> Int { sorted.first! }
    private func lowerBound(_ x: Int) -> Int {  // first >= x
        var lo = 0, hi = sorted.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if sorted[mid] < x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "sorted", "Returns"],
  "rows": [["update 1 → 10, 2 → 5","5 10",""],["current, maximum","","5, 10"],["update 1 → 3","3 5 (10 removed)",""],["maximum","","5"],["update 4 → 2; minimum","2 3 5","2 ✓"]],
  "hit": 4},
 "side": [["Scan", "O(n) queries", "O(n)", "Few queries"],
          ["Sorted array", "O(1) queries", "O(n)", "Default here"]],
 "trigger": "Updates with corrections + min / max queries → <b>map + ordered multiset</b> (or heaps with lazy deletion).",
 "edges": "Correcting the latest timestamp · correcting to the same price · out-of-order timestamps.",
 "related": "#729 My Calendar I · #295 Find Median from Data Stream · #981 Time Based Key-Value Store",
 "recall": "price[t] = p (remove the old one from the sorted store first); max / min at the ends.",
}

BST_BASIC = [SEARCH_BST, CLOSEST_BST, RANGE_SUM_BST, TWO_SUM_BST, INSERT_BST, DELETE_BST, TRIM_BST]
INORDER_PROP = [MIN_DIST_BST, MIN_ABS_BST, VALIDATE_BST, KTH_SMALLEST_BST, BST_ITERATOR, RECOVER_BST, SUCCESSOR, SUCCESSOR_II]
NAVIGATION = [SORTED_ARRAY_BST, LCA_BST, SORTED_LIST_BST, BST_FROM_PREORDER, BALANCE_BST, BST_TO_DLL, LARGEST_BST]
ORDERED = [CALENDAR_I, CALENDAR_II, STOCK_PRICE]
