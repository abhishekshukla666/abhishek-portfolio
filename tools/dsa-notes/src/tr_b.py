# Binary Tree · BFS and Level Order (9), Paths, Views and LCA (4), Construction and Serialization (5).
# Tested in /home/claude/tests/tr_ports_b.py.

NEXT_LEVEL = """level = level.flatMap { [$0.left, $0.right] }
             .compactMap { $0 }  // next level"""
def nl(indent):  # the next-level line, indented
    return NEXT_LEVEL.replace("\n", "\n" + " " * indent)

AVG_LEVELS = {
 "id": "average-of-levels", "lc": 637, "title": "Average of Levels in Binary Tree", "diff": "Easy",
 "tags": ["BFS", "Level order"], "tech": "One level at a time",
 "problem": ["Return the average value of the nodes on each level.",
             "BFS hands you a whole level at once; DFS can also do it by keeping a running sum and count per depth."],
 "bullets": ["1 ≤ n ≤ 10⁴; values within 32-bit range (sum with Int)."],
 "example": "[3,9,20,null,null,15,7]\n→ [3.0, 14.5, 11.0]",
 "example_note": "Level 2: (9 + 20) / 2 = 14.5.",
 "approaches": [
  {"title": "DFS with sums and counts per depth", "time": "O(n)", "space": "O(h)",
   "intuition": "visit every node with its depth; add its value to sums[depth] and 1 to counts[depth].",
   "steps": ["New depth → append zeros.", "Divide at the end."],
   "note": "Works with any traversal order.",
   "code": """func averageOfLevels(_ root: TreeNode?) -> [Double] {
    var sums: [Int] = [], counts: [Int] = []
    func dfs(_ n: TreeNode?, _ d: Int) {
        guard let n = n else { return }
        if d == sums.count { sums.append(0); counts.append(0) }
        sums[d] += n.val; counts[d] += 1
        dfs(n.left, d + 1); dfs(n.right, d + 1)
    }
    dfs(root, 0)
    return zip(sums, counts).map { Double($0) / Double($1) }
}"""},
  {"title": "BFS level by level", "time": "O(n)", "space": "O(width)",
   "intuition": "the current level is an array; average it, then replace it with all its children.",
   "steps": ["level = [root].", "Append the average; level = children."],
   "note": "The level-array pattern used throughout this sub-topic.",
   "code": """func averageOfLevels(_ root: TreeNode?) -> [Double] {
    var result: [Double] = [], level = root.map { [$0] } ?? []
    while !level.isEmpty {
        let sum = level.reduce(0) { $0 + $1.val }
        result.append(Double(sum) / Double(level.count))
        """ + nl(8) + """
    }
    return result
}"""},
 ],
 "dry": {"intro": "<code>[3,9,20,null,null,15,7]</code> · approach 2",
  "headers": ["Level", "Values", "Average"],
  "rows": [["0","3","3.0"],["1","9, 20","14.5"],["2","15, 7","11.0 ✓"]],
  "hit": 2},
 "side": [["DFS per depth", "O(n)", "O(h)", "Any order"],
          ["BFS levels", "O(n)", "O(width)", "Default answer"]],
 "trigger": "Anything \"per level\" → <b>BFS with a level array</b>.",
 "edges": "Single node · large values (use Int sums) · skewed tree.",
 "related": "#102 Level Order Traversal · #515 Find Largest Value in Each Tree Row · #1161 Maximum Level Sum of a Binary Tree",
 "recall": "while level nonempty: record f(level); level = children.",
}

LEVEL_ORDER = {
 "id": "level-order-traversal", "lc": 102, "title": "Binary Tree Level Order Traversal", "diff": "Medium",
 "tags": ["BFS", "Level order"], "tech": "Group nodes by depth",
 "problem": ["Return the values level by level, left to right.",
             "BFS naturally visits one level after another. DFS can do it too if each node knows its depth."],
 "bullets": ["0 ≤ n ≤ 2000."],
 "example": "[3,9,20,null,null,15,7]\n→ [[3], [9, 20], [15, 7]]",
 "example_note": "Empty tree → [].",
 "approaches": [
  {"title": "DFS with depth", "time": "O(n)", "space": "O(h)",
   "intuition": "preorder visits each level's nodes left to right, so append each value to levels[depth].",
   "steps": ["New depth → append an empty level.", "levels[d].append(val)."],
   "note": "Left before right keeps the order within each level.",
   "code": """func levelOrder(_ root: TreeNode?) -> [[Int]] {
    var levels: [[Int]] = []
    func dfs(_ n: TreeNode?, _ d: Int) {
        guard let n = n else { return }
        if d == levels.count { levels.append([]) }
        levels[d].append(n.val)
        dfs(n.left, d + 1); dfs(n.right, d + 1)
    }
    dfs(root, 0)
    return levels
}"""},
  {"title": "BFS with a level array", "time": "O(n)", "space": "O(width)",
   "intuition": "record the values of the current level, then move to its children.",
   "steps": ["levels.append(level.map(val)).", "level = children."],
   "note": "The standard answer.",
   "code": """func levelOrder(_ root: TreeNode?) -> [[Int]] {
    var levels: [[Int]] = [], level = root.map { [$0] } ?? []
    while !level.isEmpty {
        levels.append(level.map { $0.val })
        """ + nl(8) + """
    }
    return levels
}"""},
 ],
 "dry": {"intro": "<code>[3,9,20,null,null,15,7]</code> · approach 2",
  "headers": ["Round", "level", "Recorded"],
  "rows": [["1","3","[3]"],["2","9 20","[9, 20]"],["3","15 7","[15, 7] ✓"]],
  "hit": 2},
 "side": [["DFS + depth", "O(n)", "O(h)", "Recursive"],
          ["BFS levels", "O(n)", "O(width)", "Default answer"]],
 "trigger": "Output grouped by level → <b>BFS</b> (or DFS keyed by depth).",
 "edges": "Empty · single node · one-sided tree.",
 "related": "#107 Level Order Traversal II · #103 Zigzag Level Order · #637 Average of Levels",
 "recall": "levels.append(level values); level = all children.",
}

RIGHT_VIEW = {
 "id": "right-side-view", "lc": 199, "title": "Binary Tree Right Side View", "diff": "Medium",
 "tags": ["BFS", "DFS"], "tech": "Last node of each level",
 "problem": ["Standing on the right of the tree, return the values you can see from top to bottom.",
             "You see exactly one node per level: the rightmost one. It may sit in the left subtree when the right side is shorter."],
 "bullets": ["0 ≤ n ≤ 100."],
 "example": "[1,2,3,null,5,null,4] → [1, 3, 4]\n[1,2,3,4]             → [1, 3, 4]",
 "example_note": "In the second, 4 is in the left subtree but nothing hides it.",
 "approaches": [
  {"title": "BFS: last of each level", "time": "O(n)", "space": "O(width)",
   "intuition": "the rightmost node of a level is the last element of the level array.",
   "steps": ["Append level.last.", "level = children."],
   "note": "Direct.",
   "code": """func rightSideView(_ root: TreeNode?) -> [Int] {
    var view: [Int] = [], level = root.map { [$0] } ?? []
    while let last = level.last {
        view.append(last.val)
        """ + nl(8) + """
    }
    return view
}"""},
  {"title": "DFS right-first: first node at each depth", "time": "O(n)", "space": "O(h)",
   "intuition": "visit right before left; the first node you reach at a new depth is the visible one.",
   "steps": ["depth == view.count → append.", "Recurse right, then left."],
   "note": "Swap the order for the left side view.",
   "code": """func rightSideView(_ root: TreeNode?) -> [Int] {
    var view: [Int] = []
    func dfs(_ n: TreeNode?, _ d: Int) {
        guard let n = n else { return }
        if d == view.count { view.append(n.val) }  // first here
        dfs(n.right, d + 1)
        dfs(n.left, d + 1)
    }
    dfs(root, 0)
    return view
}"""},
 ],
 "dry": {"intro": "<code>[1,2,3,4]</code> · approach 2",
  "headers": ["Visit", "Depth", "New depth?", "view"],
  "rows": [["1","0","yes","1"],["3","1","yes","1 3"],["2","1","no",""],["4","2","yes","1 3 4 ✓"]],
  "hit": 3},
 "side": [["BFS last", "O(n)", "O(width)", "Clearest"],
          ["DFS right-first", "O(n)", "O(h)", "Recursive"]],
 "trigger": "One node per level from a side → <b>last of each BFS level</b> (or first in a right-first DFS).",
 "edges": "Empty · left-only tree · uneven depths.",
 "related": "#102 Level Order Traversal · #545 Boundary of Binary Tree · #513 Find Bottom Left Tree Value",
 "recall": "BFS: append level.last; or DFS right-first, record the first node at each depth.",
}

ZIGZAG = {
 "id": "zigzag-level-order", "lc": 103, "title": "Binary Tree Zigzag Level Order Traversal", "diff": "Medium",
 "tags": ["BFS", "Level order"], "tech": "Reverse every other level",
 "problem": ["Return level order, but alternate direction: left to right, then right to left, and so on.",
             "Keep visiting children left to right as usual; just reverse the output of the odd levels."],
 "bullets": ["0 ≤ n ≤ 2000."],
 "example": "[3,9,20,null,null,15,7]\n→ [[3], [20, 9], [15, 7]]",
 "example_note": "Only the output order changes; the traversal doesn't.",
 "approaches": [
  {"title": "DFS by depth, reverse odd levels at the end", "time": "O(n)", "space": "O(h)",
   "intuition": "build normal level order with DFS, then reverse levels 1, 3, 5…",
   "steps": ["levels[d].append(val).", "Reverse odd indices."],
   "note": "Two simple steps.",
   "code": """func zigzagLevelOrder(_ root: TreeNode?) -> [[Int]] {
    var levels: [[Int]] = []
    func dfs(_ n: TreeNode?, _ d: Int) {
        guard let n = n else { return }
        if d == levels.count { levels.append([]) }
        levels[d].append(n.val)
        dfs(n.left, d + 1); dfs(n.right, d + 1)
    }
    dfs(root, 0)
    for d in stride(from: 1, to: levels.count, by: 2) {
        levels[d].reverse()
    }
    return levels
}"""},
  {"title": "BFS with a direction flag", "time": "O(n)", "space": "O(width)",
   "intuition": "take each level's values and reverse them when the flag says right to left; flip the flag each level.",
   "steps": ["vals = level values.", "leftToRight ? vals : reversed.", "Flip; next level."],
   "note": "Reversing a level is O(width), so the total stays O(n).",
   "code": """func zigzagLevelOrder(_ root: TreeNode?) -> [[Int]] {
    var result: [[Int]] = [], level = root.map { [$0] } ?? []
    var leftToRight = true
    while !level.isEmpty {
        let vals = level.map { $0.val }
        result.append(leftToRight ? vals : vals.reversed())
        leftToRight.toggle()
        """ + nl(8) + """
    }
    return result
}"""},
 ],
 "dry": {"intro": "<code>[3,9,20,null,null,15,7]</code> · approach 2",
  "headers": ["Level", "Values", "Direction", "Recorded"],
  "rows": [["0","3","→","[3]"],["1","9 20","←","[20, 9]"],["2","15 7","→","[15, 7] ✓"]],
  "hit": 2},
 "side": [["DFS + reverse", "O(n)", "O(h)", "Recursive"],
          ["BFS + flag", "O(n)", "O(width)", "Default answer"]],
 "trigger": "Alternating level directions → normal BFS, <b>reverse the output</b> of every other level.",
 "edges": "Empty · single node · one node per level.",
 "related": "#102 Level Order Traversal · #107 Level Order Traversal II",
 "recall": "BFS; append vals or vals.reversed(); toggle each level.",
}

NEXT_RIGHT = {
 "id": "populating-next-right", "lc": 116, "title": "Populating Next Right Pointers in Each Node", "diff": "Medium",
 "tags": ["BFS", "O(1) space", "Perfect tree"], "tech": "Use this level's next to wire the next level",
 "problem": ["In a perfect binary tree (all leaves on one level, every parent has two children), set each node's next to the node on its right in the same level, or nil.",
             "Once a level is wired, you can walk it like a linked list. While walking, wire the children: left → right, and right → the left child of the next parent."],
 "bullets": ["0 ≤ n ≤ 2¹² − 1; perfect tree.", "Follow-up: O(1) extra space."],
 "example": "[1,2,3,4,5,6,7]\n→ 1 → nil\n  2 → 3 → nil\n  4 → 5 → 6 → 7 → nil",
 "example_note": "5 → 6 crosses from one parent to the next.",
 "approaches": [
  {"title": "BFS level arrays", "time": "O(n)", "space": "O(width)",
   "intuition": "link each node in a level to the one after it.",
   "steps": ["level[i].next = level[i + 1].", "Next level."],
   "note": "Works for any tree, but uses O(width).",
   "code": """func connect(_ root: Node?) -> Node? {
    var level = root.map { [$0] } ?? []
    while !level.isEmpty {
        for i in 0..<(level.count - 1) { level[i].next = level[i + 1] }
        """ + nl(8) + """
    }
    return root
}"""},
  {"title": "Walk each level by next, wire the children", "time": "O(n)", "space": "O(1)",
   "intuition": "start at the leftmost node of a level. For each node: left.next = right, and right.next = node.next?.left. Then drop to the next level's leftmost node.",
   "steps": ["leftmost = root.", "Walk cur = cur.next across the level.", "leftmost = leftmost.left."],
   "note": "The tree's own next pointers replace the queue.",
   "code": """func connect(_ root: Node?) -> Node? {
    var leftmost = root
    while let start = leftmost, start.left != nil {
        var cur: Node? = start
        while let node = cur {
            node.left!.next = node.right  // same parent
            node.right!.next = node.next?.left  // next parent
            cur = node.next
        }
        leftmost = start.left
    }
    return root
}"""},
 ],
 "dry": {"intro": "<code>[1,2,3,4,5,6,7]</code> · approach 2",
  "headers": ["Level walked", "Wires"],
  "rows": [["1","2 → 3"],["2 → 3","4 → 5, 5 → 6 (via 2.next = 3), 6 → 7"],["4 … 7","no children → stop ✓"]],
  "hit": 1, "mono": [1]},
 "side": [["BFS arrays", "O(n)", "O(width)", "Any tree"],
          ["Walk by next", "O(n)", "O(1)", "Follow-up answer"]],
 "trigger": "Wire nodes on the same level in O(1) space → <b>walk the level above via next</b>.",
 "edges": "Empty · single node · rightmost nodes stay nil.",
 "related": "#117 Populating Next Right Pointers II · #199 Right Side View",
 "recall": "for each node on a level: left.next = right; right.next = next?.left; go down via leftmost.left.",
}

NEXT_RIGHT_II = {
 "id": "populating-next-right-ii", "lc": 117, "title": "Populating Next Right Pointers in Each Node II", "diff": "Medium",
 "tags": ["Level linked list", "Dummy node", "O(1) space"], "tech": "Build the next level with a dummy + tail",
 "problem": ["Same as #116, but the tree can be any binary tree: children may be missing anywhere.",
             "Walk the current level via next, and append each child you meet to the tail of the next level's list. A dummy node in front makes the first append need no special case."],
 "bullets": ["0 ≤ n ≤ 6000.", "Follow-up: O(1) extra space."],
 "example": "[1,2,3,4,5,null,7]\n→ 1 → nil\n  2 → 3 → nil\n  4 → 5 → 7 → nil",
 "example_note": "5 → 7 skips the missing child of 3.",
 "approaches": [
  {"title": "BFS level arrays", "time": "O(n)", "space": "O(width)",
   "intuition": "the same as #116: link consecutive nodes in each level array.",
   "steps": ["level[i].next = level[i + 1]."],
   "note": "Missing children are simply not in the array.",
   "code": """func connect(_ root: Node?) -> Node? {
    var level = root.map { [$0] } ?? []
    while !level.isEmpty {
        for i in 0..<(level.count - 1) { level[i].next = level[i + 1] }
        """ + nl(8) + """
    }
    return root
}"""},
  {"title": "Dummy + tail for the next level", "time": "O(n)", "space": "O(1)",
   "intuition": "for each level: a fresh dummy; walk the level by next; every existing child is linked after tail. dummy.next is the next level's head.",
   "steps": ["dummy, tail = dummy.", "For node in level: append left, right.", "head = dummy.next."],
   "note": "Merging-with-a-tail from linked lists, applied to tree levels.",
   "code": """func connect(_ root: Node?) -> Node? {
    var head = root  // first node of the current level
    while head != nil {
        let dummy = Node(0)  // before the next level's head
        var tail = dummy, cur = head
        while let node = cur {
            if let l = node.left { tail.next = l; tail = l }
            if let r = node.right { tail.next = r; tail = r }
            cur = node.next
        }
        head = dummy.next
    }
    return root
}"""},
 ],
 "dry": {"intro": "<code>[1,2,3,4,5,null,7]</code> · approach 2",
  "headers": ["Level walked", "Next level built"],
  "rows": [["1","2 → 3"],["2 → 3","4 → 5 → 7"],["4 → 5 → 7","empty → stop ✓"]],
  "hit": 1},
 "side": [["BFS arrays", "O(n)", "O(width)", "Simplest"],
          ["Dummy + tail", "O(n)", "O(1)", "Follow-up answer"]],
 "trigger": "Level links in an arbitrary tree, O(1) space → <b>dummy + tail</b> per level.",
 "edges": "Empty · levels with gaps · single chain.",
 "related": "#116 Populating Next Right Pointers · #21 Merge Two Sorted Lists",
 "recall": "per level: dummy; walk via next appending children to tail; head = dummy.next.",
}

MAX_WIDTH = {
 "id": "maximum-width-binary-tree", "lc": 662, "title": "Maximum Width of Binary Tree", "diff": "Medium",
 "tags": ["BFS", "Heap indices"], "tech": "Index children 2i and 2i + 1",
 "problem": ["The width of a level is the distance between its leftmost and rightmost nodes, counting the missing positions in between. Return the maximum width.",
             "Number positions like a heap: children of position i are 2i and 2i + 1. Width = last − first + 1. Indices double each level, so subtract the level's first index to keep them small."],
 "bullets": ["1 ≤ n ≤ 3000; the answer fits in 32 bits.", "Raw indices would overflow on a deep tree."],
 "example": "[1,3,2,5,3,null,9]           → 4\n[1,3,2,5,null,null,9,6,null,7] → 7",
 "example_note": "First: positions 0 and 3 on the last level.",
 "approaches": [
  {"title": "DFS with per-depth first index", "time": "O(n)", "space": "O(h)",
   "intuition": "the first node DFS meets at each depth is the leftmost. Store its index; every node's width candidate is its index − first + 1, and its children use that relative index.",
   "steps": ["d == first.count → first.append(i).", "j = i − first[d]; best = max(best, j + 1).", "Children: 2j and 2j + 1."],
   "note": "Re-basing at every level stops the overflow.",
   "code": """func widthOfBinaryTree(_ root: TreeNode?) -> Int {
    var first: [Int] = [], best = 0  // leftmost index per depth
    func dfs(_ n: TreeNode?, _ d: Int, _ i: Int) {
        guard let n = n else { return }
        if d == first.count { first.append(i) }
        let j = i - first[d]  // position from the left edge
        best = max(best, j + 1)
        dfs(n.left, d + 1, 2 * j)
        dfs(n.right, d + 1, 2 * j + 1)
    }
    dfs(root, 0, 0)
    return best
}"""},
  {"title": "BFS with (node, index)", "time": "O(n)", "space": "O(width)",
   "intuition": "each level is a list of (node, index). Its width is last − first + 1. Children's indices are computed from index − first.",
   "steps": ["best = max(best, last.i − first + 1).", "j = i − first; children 2j, 2j + 1."],
   "note": "Same re-basing, level by level.",
   "code": """func widthOfBinaryTree(_ root: TreeNode?) -> Int {
    guard let root = root else { return 0 }
    var level = [(root, 0)], best = 0
    while !level.isEmpty {
        let first = level[0].1
        best = max(best, level.last!.1 - first + 1)
        var next: [(TreeNode, Int)] = []
        for (node, i) in level {
            let j = i - first  // keep indices small
            if let l = node.left { next.append((l, 2 * j)) }
            if let r = node.right { next.append((r, 2 * j + 1)) }
        }
        level = next
    }
    return best
}"""},
 ],
 "dry": {"intro": "<code>[1,3,2,5,3,null,9]</code> · approach 2",
  "headers": ["Level", "(value, index)", "Width"],
  "rows": [["0","(1, 0)","1"],["1","(3, 0) (2, 1)","2"],["2","(5, 0) (3, 1) (9, 3)","4 ✓"]],
  "hit": 2},
 "side": [["DFS first index", "O(n)", "O(h)", "Recursive"],
          ["BFS indices", "O(n)", "O(width)", "Default answer"]],
 "trigger": "Positions within a level, counting gaps → <b>heap indices</b> 2i / 2i + 1, re-based per level.",
 "edges": "Single node · one child per level (width 1) · very deep, sparse tree.",
 "related": "#958 Check Completeness of a Binary Tree · #102 Level Order Traversal",
 "recall": "j = i − first of level; children 2j, 2j + 1; width = last − first + 1.",
}

VERTICAL = {
 "id": "vertical-order-traversal", "lc": 314, "title": "Binary Tree Vertical Order Traversal", "diff": "Medium",
 "tags": ["BFS", "Columns", "Premium"], "tech": "Column = parent ± 1; BFS gives row order",
 "problem": ["Return the values column by column from left to right; within a column, top to bottom, and left to right for nodes in the same row and column.",
             "Give the root column 0; a left child is column − 1, a right child column + 1. BFS visits nodes top to bottom and left to right, which is exactly the order wanted inside each column."],
 "bullets": ["0 ≤ n ≤ 100.", "LeetCode Premium problem (#987 is a variant that sorts ties by value)."],
 "example": "[3,9,20,null,null,15,7]\n→ [[9], [3, 15], [20], [7]]",
 "example_note": "3 and 15 share column 0.",
 "approaches": [
  {"title": "DFS collecting (column, row, order), then sort", "time": "O(n log n)", "space": "O(n)",
   "intuition": "record every node's column, row and visit order, then sort by column, then row, then order.",
   "steps": ["Preorder records (col, row, count, val).", "Sort; split into columns."],
   "note": "Preorder visits same-row-same-column nodes left before right, so the order tie-break is correct.",
   "code": """func verticalOrder(_ root: TreeNode?) -> [[Int]] {
    var cells: [(col: Int, row: Int, order: Int, val: Int)] = []
    func dfs(_ n: TreeNode?, _ r: Int, _ c: Int) {
        guard let n = n else { return }
        cells.append((c, r, cells.count, n.val))
        dfs(n.left, r + 1, c - 1); dfs(n.right, r + 1, c + 1)
    }
    dfs(root, 0, 0)
    cells.sort { ($0.col, $0.row, $0.order)
                 < ($1.col, $1.row, $1.order) }
    var result: [[Int]] = [], lastCol: Int? = nil
    for cell in cells {
        if cell.col != lastCol { result.append([]); lastCol = cell.col }
        result[result.count - 1].append(cell.val)
    }
    return result
}"""},
  {"title": "BFS with columns in a dictionary", "time": "O(n)", "space": "O(n)",
   "intuition": "BFS with (node, column); append each value to its column's list, and track the column range. Columns are contiguous, so read lo…hi at the end.",
   "steps": ["Queue (node, col).", "columns[col].append(val); update lo, hi.", "Return columns[lo…hi]."],
   "note": "No sorting needed: BFS order is already right.",
   "code": """func verticalOrder(_ root: TreeNode?) -> [[Int]] {
    guard let root = root else { return [] }
    var columns: [Int: [Int]] = [:], lo = 0, hi = 0
    var q = [(root, 0)], head = 0
    while head < q.count {
        let (node, c) = q[head]; head += 1
        columns[c, default: []].append(node.val)
        lo = min(lo, c); hi = max(hi, c)
        if let l = node.left { q.append((l, c - 1)) }
        if let r = node.right { q.append((r, c + 1)) }
    }
    return (lo...hi).map { columns[$0]! }
}"""},
 ],
 "dry": {"intro": "<code>[3,9,20,null,null,15,7]</code> · approach 2",
  "headers": ["Dequeued (val, col)", "columns"],
  "rows": [["(3, 0)","0: [3]"],["(9, −1), (20, 1)","−1: [9], 1: [20]"],["(15, 0), (7, 2)","0: [3, 15], 2: [7]"],["Read −1…2","[[9], [3, 15], [20], [7]] ✓"]],
  "hit": 3},
 "side": [["DFS + sort", "O(n log n)", "O(n)", "Flexible tie rules"],
          ["BFS + columns", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Group by horizontal position → <b>column = parent ± 1</b>; BFS for top-to-bottom order.",
 "edges": "Empty · nodes overlapping in one column and row · single node.",
 "related": "#987 Vertical Order Traversal of a Binary Tree · #199 Right Side View",
 "recall": "BFS (node, col); columns[col].append; output columns lo…hi.",
}

COMPLETENESS = {
 "id": "check-completeness", "lc": 958, "title": "Check Completeness of a Binary Tree", "diff": "Medium",
 "tags": ["BFS", "Heap indices"], "tech": "No node may come after a gap",
 "problem": ["Return whether the tree is complete: every level full except possibly the last, whose nodes are packed to the left.",
             "In BFS order (including empty children), a complete tree's nodes all come before its first gap. Equivalently, its heap indices are exactly 1…n."],
 "bullets": ["1 ≤ n ≤ 100."],
 "example": "[1,2,3,4,5,6]       → true\n[1,2,3,4,5,null,7]  → false",
 "example_note": "In the second, 7 appears after a gap.",
 "approaches": [
  {"title": "Heap indices must all be ≤ n", "time": "O(n)", "space": "O(h)",
   "intuition": "number nodes 1, 2, 3… as in a heap (children 2i, 2i + 1). A tree with n nodes is complete exactly when no index exceeds n.",
   "steps": ["n = count(root).", "fits(node, i): i ≤ n and both children fit."],
   "note": "Indices stop growing as soon as one exceeds n, so no overflow.",
   "code": """func isCompleteTree(_ root: TreeNode?) -> Bool {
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
}"""},
  {"title": "BFS: no node after the first gap", "time": "O(n)", "space": "O(width)",
   "intuition": "enqueue children even when nil. Once a nil has been dequeued, any later real node means the tree isn't complete.",
   "steps": ["Dequeue; nil → seenGap = true.", "Real node after a gap → false.", "Enqueue both children."],
   "note": "Reads like the definition.",
   "code": """func isCompleteTree(_ root: TreeNode?) -> Bool {
    var q: [TreeNode?] = [root], head = 0, seenGap = false
    while head < q.count {
        let node = q[head]; head += 1
        guard let n = node else { seenGap = true; continue }
        if seenGap { return false }  // a node after a gap
        q.append(n.left)
        q.append(n.right)
    }
    return true
}"""},
 ],
 "dry": {"intro": "<code>[1,2,3,4,5,null,7]</code> · approach 2",
  "headers": ["Dequeued", "seenGap", "Result"],
  "rows": [["1, 2, 3, 4, 5","false",""],["nil (3's left)","true",""],["7","true","false ✓"]],
  "hit": 2},
 "side": [["Heap indices", "O(n)", "O(h)", "Recursive"],
          ["BFS gap check", "O(n)", "O(width)", "Default answer"]],
 "trigger": "\"Complete\" (heap-shaped) → <b>BFS: nothing after a gap</b>, or indices 1…n.",
 "edges": "Single node · last level partly filled · perfect tree.",
 "related": "#222 Count Complete Tree Nodes · #662 Maximum Width of Binary Tree · #919 Complete Binary Tree Inserter",
 "recall": "BFS with nils; after the first nil, any real node → false.",
}

LCA = {
 "id": "lowest-common-ancestor", "lc": 236, "title": "Lowest Common Ancestor of a Binary Tree", "diff": "Medium",
 "tags": ["DFS", "Bottom-up"], "tech": "The node where p and q split sides",
 "problem": ["Return the lowest node that has both p and q as descendants (a node counts as its own descendant).",
             "Search both subtrees. If p is found on one side and q on the other, this node is where their paths split: the LCA. If both are on one side, the answer is down there."],
 "bullets": ["2 ≤ n ≤ 10⁵; p ≠ q; both exist; values distinct."],
 "example": "[3,5,1,6,2,0,8,null,null,7,4]\np = 5, q = 1 → 3\np = 5, q = 4 → 5",
 "example_note": "5 is an ancestor of 4, so it's the LCA itself.",
 "approaches": [
  {"title": "Parent pointers + ancestor set", "time": "O(n)", "space": "O(n)",
   "intuition": "record every node's parent; collect p's ancestors; walk up from q until you hit one.",
   "steps": ["DFS to fill parent.", "Ancestors of p into a Set.", "Climb from q until in the Set."],
   "note": "Classes are keyed by ObjectIdentifier.",
   "code": """func lowestCommonAncestor(_ root: TreeNode?, _ p: TreeNode?,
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
}"""},
  {"title": "Recursive split detection", "time": "O(n)", "space": "O(h)",
   "intuition": "return p or q when you reach them (or nil). If both sides return something, this node is the LCA; otherwise pass up whichever side found something.",
   "steps": ["nil, p or q → return it.", "l = left, r = right.", "Both non-nil → root; else l ?? r."],
   "note": "Stopping at p is right even if q is below it: p is then the LCA.",
   "code": """func lowestCommonAncestor(_ root: TreeNode?, _ p: TreeNode?,
                          _ q: TreeNode?) -> TreeNode? {
    guard let root = root, root !== p, root !== q else {
        return root  // nil, p or q
    }
    let l = lowestCommonAncestor(root.left, p, q)
    let r = lowestCommonAncestor(root.right, p, q)
    if l != nil && r != nil { return root }  // split here
    return l ?? r
}"""},
 ],
 "dry": {"intro": "p = 5, q = 1 · approach 2",
  "headers": ["Node", "l", "r", "Returns"],
  "rows": [["5","—","—","5 (it's p)"],["1","—","—","1 (it's q)"],["3","5","1","3 ✓"]],
  "hit": 2},
 "side": [["Parents + set", "O(n)", "O(n)", "Many queries"],
          ["Recursive split", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Lowest common ancestor → return p / q upward; <b>both sides non-nil</b> = LCA.",
 "edges": "p ancestor of q · p and q siblings · root is the LCA.",
 "related": "#235 LCA of a Binary Search Tree · #1650 LCA of a Binary Tree III · #2096 Step-By-Step Directions",
 "recall": "if root is nil / p / q return it; l, r = recurse; both → root; else l ?? r.",
}

DISTANCE_K = {
 "id": "all-nodes-distance-k", "lc": 863, "title": "All Nodes Distance K in Binary Tree", "diff": "Medium",
 "tags": ["Graph BFS", "Parent map", "DFS"], "tech": "Treat the tree as an undirected graph",
 "problem": ["Return the values of all nodes exactly k edges away from target.",
             "Distance can go up through parents as well as down. Add parent links and it's a plain BFS of k steps from target."],
 "bullets": ["1 ≤ n ≤ 500; values distinct; 0 ≤ k ≤ 1000."],
 "example": "[3,5,1,6,2,0,8,null,null,7,4]\ntarget = 5, k = 2\n→ [7, 4, 1]",
 "example_note": "1 is reached by going up to 3 and down again.",
 "approaches": [
  {"title": "Parent map + BFS from target", "time": "O(n)", "space": "O(n)",
   "intuition": "record each node's parent; BFS k levels from target over left, right and parent, never revisiting.",
   "steps": ["Fill parent.", "level = [target]; k rounds of neighbours not yet seen.", "Return the last level's values."],
   "note": "The standard way to reason about \"distance\" in a tree.",
   "code": """func distanceK(_ root: TreeNode?, _ target: TreeNode?,
               _ k: Int) -> [Int] {
    var parent: [ObjectIdentifier: TreeNode] = [:]
    func link(_ n: TreeNode?) {
        guard let n = n else { return }
        for c in [n.left, n.right].compactMap({ $0 }) {
            parent[ObjectIdentifier(c)] = n; link(c)
        }
    }
    link(root)
    var level = [target!], seen: Set = [ObjectIdentifier(target!)]
    for _ in 0..<k {
        var next: [TreeNode] = []
        for n in level {
            let around = [n.left, n.right, parent[ObjectIdentifier(n)]]
            for m in around.compactMap({ $0 })
            where seen.insert(ObjectIdentifier(m)).inserted {
                next.append(m)
            }
        }
        level = next
    }
    return level.map { $0.val }
}"""},
  {"title": "DFS returning the distance to target", "time": "O(n)", "space": "O(h)",
   "intuition": "dfs(node) returns how far target is below node (−1 if not there). At target, collect nodes k below. At an ancestor at distance d, that ancestor itself is at d, and nodes in its other subtree at k − d − 1 below that child.",
   "steps": ["collect(n, d) adds nodes d levels below n.", "Target → collect(target, k); return 0.", "Found on the left at l: l + 1 == k → add self; else collect(right, k − l − 2)."],
   "note": "No parent map: distances come back up the recursion.",
   "code": """func distanceK(_ root: TreeNode?, _ target: TreeNode?,
               _ k: Int) -> [Int] {
    var result: [Int] = []
    func collect(_ n: TreeNode?, _ d: Int) {  // d levels below n
        guard let n = n, d >= 0 else { return }
        if d == 0 { result.append(n.val); return }
        collect(n.left, d - 1); collect(n.right, d - 1)
    }
    func dfs(_ n: TreeNode?) -> Int {  // edges to target, or -1
        guard let n = n else { return -1 }
        if n === target { collect(n, k); return 0 }
        for (here, other) in [(n.left, n.right), (n.right, n.left)] {
            let d = dfs(here)
            guard d >= 0 else { continue }
            if d + 1 == k { result.append(n.val) }
            else { collect(other, k - d - 2) }
            return d + 1
        }
        return -1
    }
    _ = dfs(root)
    return result
}"""},
 ],
 "dry": {"intro": "target 5, k = 2 · approach 1",
  "headers": ["Round", "Level"],
  "rows": [["0","5"],["1","6, 2, 3"],["2","7, 4, 1 ✓"]],
  "hit": 2},
 "side": [["Parent map + BFS", "O(n)", "O(n)", "Default answer"],
          ["Distance DFS", "O(n)", "O(h)", "No extra map"]],
 "trigger": "Distances that may go <b>up</b> the tree → add parent links and BFS.",
 "edges": "k = 0 (target only) · k larger than the tree · target is the root.",
 "related": "#2385 Amount of Time for Binary Tree to Be Infected · #236 Lowest Common Ancestor",
 "recall": "parent map; BFS k rounds from target over left, right, parent with a seen set.",
}

DIRECTIONS = {
 "id": "step-by-step-directions", "lc": 2096, "title": "Step-By-Step Directions From a Binary Tree Node to Another", "diff": "Medium",
 "tags": ["LCA", "Root paths"], "tech": "Strip the common prefix of the two root paths",
 "problem": ["Nodes have unique values 1…n. Return the shortest path from startValue to destValue as a string of 'L' (go left), 'R' (go right) and 'U' (go to parent).",
             "Write both root-to-node paths as L/R strings. Their common prefix leads to the LCA. From start, go up once for each remaining step of its path, then follow the rest of dest's path."],
 "bullets": ["2 ≤ n ≤ 10⁵; start ≠ dest."],
 "example": "[5,1,2,3,null,6,4]\nstart 3, dest 6 → \"UURL\"\n[2,1], start 2, dest 1 → \"L\"",
 "example_note": "3 → 1 → 5 (UU), then 5 → 2 → 6 (RL).",
 "approaches": [
  {"title": "BFS over the tree as a graph", "time": "O(n)", "space": "O(n)",
   "intuition": "build an undirected graph whose edges are labelled L, R or U, BFS from start, then rebuild the moves from dest back.",
   "steps": ["Edges: parent → child (L/R), child → parent (U).", "BFS from start storing (previous, move).", "Walk back from dest; reverse."],
   "note": "General, but stores the whole graph.",
   "code": """func getDirections(_ root: TreeNode?, _ startValue: Int,
                   _ destValue: Int) -> String {
    var adj: [Int: [(Int, Character)]] = [:]  // (next, move)
    func build(_ n: TreeNode?) {
        guard let n = n else { return }
        for (c, move) in [(n.left, "L"), (n.right, "R")] as
            [(TreeNode?, Character)] {
            guard let c = c else { continue }
            adj[n.val, default: []].append((c.val, move))
            adj[c.val, default: []].append((n.val, "U"))
            build(c)
        }
    }
    build(root)
    var from: [Int: (Int, Character)] = [:]
    var q = [startValue], head = 0, seen: Set = [startValue]
    while head < q.count {
        let v = q[head]; head += 1
        if v == destValue { break }
        for (w, move) in adj[v, default: []]
        where seen.insert(w).inserted {
            from[w] = (v, move); q.append(w)
        }
    }
    var moves: [Character] = [], v = destValue
    while v != startValue {
        let (p, m) = from[v]!
        moves.append(m); v = p
    }
    return String(moves.reversed())
}"""},
  {"title": "Two root paths, drop the shared prefix", "time": "O(n)", "space": "O(h)",
   "intuition": "find the L/R path from the root to each node with backtracking. The shared prefix is the way to the LCA; replace start's remaining part with U's.",
   "steps": ["path(root, value) → [Character].", "i = length of the common prefix.", "\"U\" × (s.count − i) + d[i...]."],
   "note": "No graph; the LCA is implied by the prefix.",
   "code": """func getDirections(_ root: TreeNode?, _ startValue: Int,
                   _ destValue: Int) -> String {
    func path(_ n: TreeNode?, _ target: Int,
              _ p: inout [Character]) -> Bool {
        guard let n = n else { return false }
        if n.val == target { return true }
        p.append("L")
        if path(n.left, target, &p) { return true }
        p[p.count - 1] = "R"
        if path(n.right, target, &p) { return true }
        p.removeLast()
        return false
    }
    var s: [Character] = [], d: [Character] = []
    _ = path(root, startValue, &s)
    _ = path(root, destValue, &d)
    var i = 0  // common prefix = path to the LCA
    while i < s.count && i < d.count && s[i] == d[i] { i += 1 }
    return String(repeating: "U", count: s.count - i)
        + String(d[i...])
}"""},
 ],
 "dry": {"intro": "start 3, dest 6 · approach 2",
  "headers": ["Path", "From the root"],
  "rows": [["to 3","L L"],["to 6","R L"],["Common prefix","none (i = 0)"],["Answer","\"UU\" + \"RL\" = \"UURL\" ✓"]],
  "hit": 3},
 "side": [["Graph BFS", "O(n)", "O(n)", "General"],
          ["Root paths", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Path between two tree nodes → <b>root paths</b>, cut the common prefix (the LCA).",
 "edges": "One node is an ancestor of the other · root is involved · siblings.",
 "related": "#236 Lowest Common Ancestor · #863 All Nodes Distance K · #257 Binary Tree Paths",
 "recall": "s, d = root paths; i = common prefix; \"U\" × (s.count − i) + d[i...].",
}

BOUNDARY = {
 "id": "boundary-binary-tree", "lc": 545, "title": "Boundary of Binary Tree", "diff": "Medium",
 "tags": ["DFS", "Three parts", "Premium"], "tech": "Root + left edge + leaves + reversed right edge",
 "problem": ["Return the boundary anticlockwise: the root, the left boundary (top-down, without leaves), all leaves left to right, then the right boundary bottom-up (without leaves).",
             "The left boundary follows left children, or the right child when there's no left. The right boundary mirrors that. Leaves come from any DFS."],
 "bullets": ["1 ≤ n ≤ 10⁴.", "LeetCode Premium problem."],
 "example": "[1,null,2,3,4] → [1, 3, 4, 2]\n[1,2,3,4,5,6,null,null,null,7,8,9,10]\n→ [1,2,4,7,8,9,10,6,3]",
 "example_note": "In the first, the root has no left child, so the left boundary is empty.",
 "approaches": [
  {"title": "Three separate walks", "time": "O(n)", "space": "O(h)",
   "intuition": "walk down the left edge, collect leaves with DFS, walk down the right edge and reverse it.",
   "steps": ["Left edge: cur = left ?? right, stop at a leaf.", "Leaves: DFS.", "Right edge: cur = right ?? left; reverse."],
   "note": "Each part is simple on its own.",
   "code": """func boundaryOfBinaryTree(_ root: TreeNode?) -> [Int] {
    guard let root = root else { return [] }
    func isLeaf(_ n: TreeNode) -> Bool {
        n.left == nil && n.right == nil
    }
    if isLeaf(root) { return [root.val] }
    var result = [root.val], cur = root.left
    while let n = cur, !isLeaf(n) {  // left edge
        result.append(n.val); cur = n.left ?? n.right
    }
    func leaves(_ n: TreeNode?) {
        guard let n = n else { return }
        if isLeaf(n) { result.append(n.val); return }
        leaves(n.left); leaves(n.right)
    }
    leaves(root)
    var right: [Int] = []
    cur = root.right
    while let n = cur, !isLeaf(n) {  // right edge
        right.append(n.val); cur = n.right ?? n.left
    }
    return result + right.reversed()
}"""},
  {"title": "One DFS with edge flags", "time": "O(n)", "space": "O(h)",
   "intuition": "pass isLeft / isRight down. A left-edge node's left child stays on the edge; its right child only if there's no left child. Mirror for the right edge. Leaves go to their own list.",
   "steps": ["Leaf → leaves.", "isLeft → left; isRight → right.", "Children inherit the flags by the rule above."],
   "note": "Single pass; the three lists are joined at the end.",
   "code": """func boundaryOfBinaryTree(_ root: TreeNode?) -> [Int] {
    guard let root = root else { return [] }
    if root.left == nil && root.right == nil { return [root.val] }
    var left: [Int] = [], leaves: [Int] = [], right: [Int] = []
    func dfs(_ n: TreeNode?, _ isLeft: Bool, _ isRight: Bool) {
        guard let n = n else { return }
        if n.left == nil && n.right == nil {
            leaves.append(n.val); return
        }
        if isLeft { left.append(n.val) }
        else if isRight { right.append(n.val) }
        dfs(n.left, isLeft, isRight && n.right == nil)
        dfs(n.right, isLeft && n.left == nil, isRight)
    }
    dfs(root.left, true, false)
    dfs(root.right, false, true)
    return [root.val] + left + leaves + right.reversed()
}"""},
 ],
 "dry": {"intro": "<code>[1,null,2,3,4]</code> · approach 2",
  "headers": ["Node", "Flags", "Goes to"],
  "rows": [["1","root","result"],["2","isRight","right"],["3","(inherits nothing)","leaves"],["4","isRight","leaves"],["Join","","[1] + [] + [3, 4] + [2] ✓"]],
  "hit": 4},
 "side": [["Three walks", "O(n)", "O(h)", "Clearest"],
          ["One DFS + flags", "O(n)", "O(h)", "Single pass"]],
 "trigger": "Outline of a tree → <b>left edge + leaves + reversed right edge</b>, avoiding duplicates.",
 "edges": "Single node · missing left or right subtree · a leaf on the edge (count once).",
 "related": "#199 Right Side View · #257 Binary Tree Paths",
 "recall": "[root] + left edge (no leaves) + leaves + reversed right edge (no leaves).",
}

PRE_IN = {
 "id": "construct-pre-in", "lc": 105, "title": "Construct Binary Tree from Preorder and Inorder Traversal", "diff": "Medium",
 "tags": ["Divide and conquer", "Hash map"], "tech": "Preorder gives the root, inorder splits the sides",
 "problem": ["Rebuild the tree from its preorder and inorder traversals (values distinct).",
             "preorder[0] is the root. Its position in inorder splits inorder into the left subtree (before) and right subtree (after), and tells you how many preorder values belong to the left."],
 "bullets": ["1 ≤ n ≤ 3000; values distinct."],
 "example": "preorder [3,9,20,15,7]\ninorder  [9,3,15,20,7]\n→ [3,9,20,null,null,15,7]",
 "example_note": "3 is the root; [9] is left of it in inorder, [15, 20, 7] right.",
 "approaches": [
  {"title": "Recursion on array slices", "time": "O(n²)", "space": "O(n²)",
   "intuition": "find the root in inorder with firstIndex; k values go left. Recurse on the matching slices of both arrays.",
   "steps": ["root = preorder[0]; k = its inorder index.", "left: preorder[1...k], inorder[..&lt;k].", "right: the rest."],
   "note": "Searching and copying slices costs O(n) per call.",
   "code": """func buildTree(_ preorder: [Int], _ inorder: [Int]) -> TreeNode? {
    guard let rootVal = preorder.first else { return nil }
    let k = inorder.firstIndex(of: rootVal)!  // left size
    let root = TreeNode(rootVal)
    root.left = buildTree(Array(preorder[1..<(k + 1)]),
                          Array(inorder[..<k]))
    root.right = buildTree(Array(preorder[(k + 1)...]),
                           Array(inorder[(k + 1)...]))
    return root
}"""},
  {"title": "Index map + a moving preorder pointer", "time": "O(n)", "space": "O(n)",
   "intuition": "store each value's inorder index. Build recursively over an inorder range, taking roots from preorder in order: the root, then its whole left subtree, then its right.",
   "steps": ["index[v] = position in inorder.", "build(lo, hi): root = preorder[p]; p += 1.", "Left = build(lo, mid − 1); right = build(mid + 1, hi)."],
   "note": "Building left before right is what keeps the preorder pointer in sync.",
   "code": """func buildTree(_ preorder: [Int], _ inorder: [Int]) -> TreeNode? {
    var index: [Int: Int] = [:]
    for (i, v) in inorder.enumerated() { index[v] = i }
    var p = 0  // next root in preorder
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {  // inorder lo...hi
        guard lo <= hi else { return nil }
        let root = TreeNode(preorder[p]); p += 1
        let mid = index[root.val]!
        root.left = build(lo, mid - 1)  // left first: matches preorder
        root.right = build(mid + 1, hi)
        return root
    }
    return build(0, inorder.count - 1)
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["p", "Root", "inorder range", "Split at"],
  "rows": [["0","3","0…4","1"],["1","9","0…0","0 (leaf)"],["2","20","2…4","3"],["3, 4","15, 7","leaves","→ tree ✓"]],
  "hit": 3},
 "side": [["Slices", "O(n²)", "O(n²)", "Short code"],
          ["Index map", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Rebuild from two traversals → the <b>root comes from pre/post</b>, <b>inorder splits</b> left from right.",
 "edges": "Single node · skewed trees · n = 3000 (avoid slices).",
 "related": "#106 Inorder and Postorder · #889 Preorder and Postorder · #1008 BST from Preorder",
 "recall": "map inorder indices; build(lo, hi): root = preorder[p++]; left = build(lo, mid − 1); right = build(mid + 1, hi).",
}

IN_POST = {
 "id": "construct-in-post", "lc": 106, "title": "Construct Binary Tree from Inorder and Postorder Traversal", "diff": "Medium",
 "tags": ["Divide and conquer", "Hash map"], "tech": "Postorder's last is the root; build right first",
 "problem": ["Rebuild the tree from its inorder and postorder traversals (values distinct).",
             "Postorder ends with the root. Reading postorder from the back gives root, right subtree, left subtree, so build the right side first."],
 "bullets": ["1 ≤ n ≤ 3000; values distinct."],
 "example": "inorder   [9,3,15,20,7]\npostorder [9,15,7,20,3]\n→ [3,9,20,null,null,15,7]",
 "example_note": "3 is last in postorder, so it's the root.",
 "approaches": [
  {"title": "Recursion on array slices", "time": "O(n²)", "space": "O(n²)",
   "intuition": "root = postorder.last; k = its inorder index. The first k postorder values are the left subtree, the next ones (before the root) the right.",
   "steps": ["left: inorder[..&lt;k], postorder[..&lt;k].", "right: inorder[(k + 1)...], postorder[k..&lt;n − 1]."],
   "note": "Same slicing cost as #105.",
   "code": """func buildTree(_ inorder: [Int], _ postorder: [Int]) -> TreeNode? {
    guard let rootVal = postorder.last else { return nil }
    let k = inorder.firstIndex(of: rootVal)!  // left size
    let root = TreeNode(rootVal)
    root.left = buildTree(Array(inorder[..<k]),
                          Array(postorder[..<k]))
    root.right = buildTree(Array(inorder[(k + 1)...]),
                           Array(postorder[k..<(postorder.count - 1)]))
    return root
}"""},
  {"title": "Index map + pointer from the end", "time": "O(n)", "space": "O(n)",
   "intuition": "take roots from the end of postorder; after a root comes its right subtree (reading backwards), so recurse right before left.",
   "steps": ["p = n − 1.", "root = postorder[p]; p −= 1.", "Right = build(mid + 1, hi) first, then left."],
   "note": "The only change from #105 is the direction and the order of the two calls.",
   "code": """func buildTree(_ inorder: [Int], _ postorder: [Int]) -> TreeNode? {
    var index: [Int: Int] = [:]
    for (i, v) in inorder.enumerated() { index[v] = i }
    var p = postorder.count - 1  // next root, from the back
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let root = TreeNode(postorder[p]); p -= 1
        let mid = index[root.val]!
        root.right = build(mid + 1, hi)  // right first
        root.left = build(lo, mid - 1)
        return root
    }
    return build(0, inorder.count - 1)
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["p", "Root", "inorder range", "Builds next"],
  "rows": [["4","3","0…4","right 2…4"],["3","20","2…4","right 4…4 (7), left 2…2 (15)"],["0","9","0…0","→ tree ✓"]],
  "hit": 2},
 "side": [["Slices", "O(n²)", "O(n²)", "Short code"],
          ["Index map", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Inorder + postorder → roots from the <b>back</b> of postorder, <b>right subtree first</b>.",
 "edges": "Single node · left-only / right-only chains.",
 "related": "#105 Preorder and Inorder · #889 Preorder and Postorder",
 "recall": "p from the end; root = post[p--]; right = build(mid + 1, hi); left = build(lo, mid − 1).",
}

MAX_BINARY_TREE = {
 "id": "maximum-binary-tree", "lc": 654, "title": "Maximum Binary Tree", "diff": "Medium",
 "tags": ["Divide and conquer", "Monotonic stack"], "tech": "Max is the root; or a decreasing stack",
 "problem": ["Build a tree from distinct numbers: the root is the maximum, its left subtree is built from the values to its left, its right subtree from the values to its right, recursively.",
             "Recursion follows the definition. A decreasing stack builds it in one pass: a new value adopts the largest smaller node it pops as its left child, and becomes the right child of the node left on the stack."],
 "bullets": ["1 ≤ n ≤ 1000; values distinct."],
 "example": "[3,2,1,6,0,5]\n→ [6,3,5,null,2,0,null,null,1]",
 "example_note": "6 is the root; [3, 2, 1] builds its left subtree.",
 "approaches": [
  {"title": "Recursion: find the max, split", "time": "O(n²) worst", "space": "O(n)",
   "intuition": "exactly the definition.",
   "steps": ["m = index of the max in [lo, hi).", "left = build(lo, m), right = build(m + 1, hi)."],
   "note": "Sorted input makes every split one-sided.",
   "code": """func constructMaximumBinaryTree(_ nums: [Int]) -> TreeNode? {
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {  // lo..<hi
        guard lo < hi else { return nil }
        let m = (lo..<hi).max { nums[$0] < nums[$1] }!
        let root = TreeNode(nums[m])
        root.left = build(lo, m)
        root.right = build(m + 1, hi)
        return root
    }
    return build(0, nums.count)
}"""},
  {"title": "Decreasing stack of nodes", "time": "O(n)", "space": "O(n)",
   "intuition": "the stack holds the right spine (values decreasing). A new node pops every smaller node; the last one popped (the largest of them) becomes its left child. Then it becomes the right child of whatever is left on top.",
   "steps": ["Pop smaller; last popped → node.left.", "stack.last?.right = node.", "Push node; answer = stack.first."],
   "note": "Each node is pushed and popped once.",
   "code": """func constructMaximumBinaryTree(_ nums: [Int]) -> TreeNode? {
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
}"""},
 ],
 "dry": {"intro": "<code>[3,2,1,6,0,5]</code> · approach 2",
  "headers": ["x", "Popped → left", "Becomes right of", "Stack"],
  "rows": [["3","","","3"],["2","","3","3 2"],["1","","2","3 2 1"],["6","1, 2, 3 → left = 3","","6"],["0","","6","6 0"],["5","0 → left = 0","6","6 5 ✓"]],
  "hit": 3},
 "side": [["Recursion", "O(n²)", "O(n)", "Definition"],
          ["Monotonic stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Tree defined by \"the max is the root\" (a Cartesian tree) → <b>decreasing stack</b> of nodes.",
 "edges": "Sorted ascending (left chain) · descending (right chain) · single value.",
 "related": "#998 Maximum Binary Tree II · #84 Largest Rectangle in Histogram · #1008 BST from Preorder",
 "recall": "Pop smaller (last popped → left); stack.last?.right = node; push.",
}

QUAD_TREE = {
 "id": "construct-quad-tree", "lc": 427, "title": "Construct Quad Tree", "diff": "Medium",
 "tags": ["Divide and conquer", "Grid"], "tech": "Split into four; merge four equal leaves",
 "problem": ["Represent an n × n grid of 0s and 1s (n a power of 2) as a quad tree: a region whose values are all equal is a leaf; otherwise it has four children for its quarters.",
             "Either check whether a region is uniform before splitting, or build the four quarters first and merge them when all four are leaves with the same value."],
 "bullets": ["n = 2ˣ, 0 ≤ x ≤ 6.", "Node(val, isLeaf) with topLeft, topRight, bottomLeft, bottomRight."],
 "example": "[[0,1],\n [1,0]]\n→ root (not a leaf) with four leaves\n   0, 1, 1, 0",
 "example_note": "For a non-leaf node, val can be anything.",
 "approaches": [
  {"title": "Check uniform first, then split", "time": "O(n² log n)", "space": "O(log n)",
   "intuition": "scan the region; if every cell matches, it's a leaf; otherwise recurse on the four quarters.",
   "steps": ["uniform → leaf.", "h = size / 2; four recursive calls."],
   "note": "Cells are rescanned at every level.",
   "code": """func construct(_ grid: [[Int]]) -> Node? {
    func build(_ r: Int, _ c: Int, _ size: Int) -> Node {
        let v = grid[r][c]
        let uniform = (r..<(r + size)).allSatisfy { i in
            (c..<(c + size)).allSatisfy { grid[i][$0] == v }
        }
        if uniform { return Node(v == 1, true) }
        let h = size / 2, node = Node(true, false)
        node.topLeft = build(r, c, h)
        node.topRight = build(r, c + h, h)
        node.bottomLeft = build(r + h, c, h)
        node.bottomRight = build(r + h, c + h, h)
        return node
    }
    return build(0, 0, grid.count)
}"""},
  {"title": "Build the quarters, then merge", "time": "O(n²)", "space": "O(log n)",
   "intuition": "a single cell is a leaf. After building four quarters, if all are leaves with the same value, return one leaf instead.",
   "steps": ["size 1 → leaf.", "kids = four quarters.", "All leaves, same val → merged leaf; else internal node."],
   "note": "Each cell is looked at once.",
   "code": """func construct(_ grid: [[Int]]) -> Node? {
    func build(_ r: Int, _ c: Int, _ size: Int) -> Node {
        if size == 1 { return Node(grid[r][c] == 1, true) }
        let h = size / 2
        let kids = [build(r, c, h), build(r, c + h, h),
                    build(r + h, c, h), build(r + h, c + h, h)]
        if kids.allSatisfy({ $0.isLeaf && $0.val == kids[0].val }) {
            return Node(kids[0].val, true)  // merge
        }
        let node = Node(true, false)
        node.topLeft = kids[0]; node.topRight = kids[1]
        node.bottomLeft = kids[2]; node.bottomRight = kids[3]
        return node
    }
    return build(0, 0, grid.count)
}"""},
 ],
 "dry": {"intro": "<code>[[0,1],[1,0]]</code> · approach 2",
  "headers": ["Region", "Result"],
  "rows": [["4 single cells","leaves 0, 1, 1, 0"],["2 × 2","values differ → internal node ✓"]],
  "hit": 1},
 "side": [["Check then split", "O(n² log n)", "O(log n)", "Direct"],
          ["Build then merge", "O(n²)", "O(log n)", "Default answer"]],
 "trigger": "Recursive 2-D subdivision → <b>build the four quarters</b>, merge when they're identical leaves.",
 "edges": "1 × 1 grid · all zeros (one leaf) · checkerboard.",
 "related": "#558 Logical OR of Two Binary Grids Represented as Quad-Trees · #912 Sort an Array",
 "recall": "size 1 → leaf; build 4; all leaves with equal val → one leaf; else internal.",
}

SERIALIZE = {
 "id": "serialize-deserialize", "lc": 297, "title": "Serialize and Deserialize Binary Tree", "diff": "Hard",
 "tags": ["Design", "Preorder", "BFS"], "tech": "Preorder with markers for missing children",
 "problem": ["Design serialize (tree → String) and deserialize (String → identical tree).",
             "A traversal alone loses the shape, but a traversal that also writes a marker for every missing child is enough to rebuild it exactly."],
 "bullets": ["0 ≤ n ≤ 10⁴; −1000 ≤ val ≤ 1000.", "Any format works if it round-trips."],
 "example": "[1,2,3,null,null,4,5]\npreorder: 1,2,#,#,3,4,#,#,5,#,#\nlevel:    1,2,3,#,#,4,5,#,#,#,#",
 "example_note": "Both strings rebuild the same tree.",
 "approaches": [
  {"title": "Level order with markers", "time": "O(n)", "space": "O(n)",
   "intuition": "BFS writes each node's value (or # for nil), enqueuing children of real nodes. Reading back, each real node takes the next two tokens as its children.",
   "steps": ["serialize: BFS including nils.", "deserialize: queue of built nodes; assign two tokens each."],
   "note": "The same format LeetCode uses to display trees.",
   "code": """class Codec {
    func serialize(_ root: TreeNode?) -> String {
        var out: [String] = [], q: [TreeNode?] = [root], head = 0
        while head < q.count {
            let node = q[head]; head += 1
            guard let n = node else { out.append("#"); continue }
            out.append(String(n.val))
            q.append(n.left); q.append(n.right)
        }
        return out.joined(separator: ",")
    }
    func deserialize(_ data: String) -> TreeNode? {
        let t = data.split(separator: ",")
        guard let first = t.first, first != "#" else { return nil }
        let root = TreeNode(Int(first)!)
        var q = [root], head = 0, i = 1
        func make(_ s: Substring) -> TreeNode? {
            s == "#" ? nil : TreeNode(Int(s)!)
        }
        while head < q.count {
            let n = q[head]; head += 1
            n.left = make(t[i]); n.right = make(t[i + 1])
            i += 2
            q += [n.left, n.right].compactMap { $0 }
        }
        return root
    }
}"""},
  {"title": "Preorder with markers", "time": "O(n)", "space": "O(n)",
   "intuition": "write val, left, right recursively, with # for nil. Reading back is the same recursion: take a token; # → nil; else a node whose left and right are read next.",
   "steps": ["serialize: preorder, # for nil.", "deserialize: shared index; go() builds node, left, right."],
   "note": "Shortest code; recursion depth is the tree height.",
   "code": """class Codec {
    func serialize(_ root: TreeNode?) -> String {
        var out: [String] = []
        func go(_ n: TreeNode?) {
            guard let n = n else { out.append("#"); return }
            out.append(String(n.val))
            go(n.left); go(n.right)
        }
        go(root)
        return out.joined(separator: ",")
    }
    func deserialize(_ data: String) -> TreeNode? {
        let tokens = data.split(separator: ",")
        var i = 0
        func go() -> TreeNode? {
            let t = tokens[i]; i += 1
            guard t != "#" else { return nil }
            let n = TreeNode(Int(t)!)
            n.left = go()
            n.right = go()
            return n
        }
        return go()
    }
}"""},
 ],
 "dry": {"intro": "deserialize <code>1,2,#,#,3,4,#,#,5,#,#</code> · approach 2",
  "headers": ["Token", "Action"],
  "rows": [["1","root 1; read its left"],["2, #, #","left = 2 (a leaf)"],["3","right = 3; read its children"],["4 # #, 5 # #","3's children 4 and 5 ✓"]],
  "hit": 3},
 "side": [["Level order", "O(n)", "O(n)", "LeetCode format"],
          ["Preorder", "O(n)", "O(n)", "Shortest code"]],
 "trigger": "Encode a tree's shape → any traversal <b>plus a marker for every nil</b>.",
 "edges": "Empty tree · negative values · deep chain (recursion depth).",
 "related": "#449 Serialize and Deserialize BST · #652 Find Duplicate Subtrees · #331 Verify Preorder Serialization",
 "recall": "preorder with #; deserialize: token # → nil, else node(left = go(), right = go()).",
}

BFS = [AVG_LEVELS, LEVEL_ORDER, RIGHT_VIEW, ZIGZAG, NEXT_RIGHT, NEXT_RIGHT_II, MAX_WIDTH, VERTICAL, COMPLETENESS]
PATHS = [LCA, DISTANCE_K, DIRECTIONS, BOUNDARY]
BUILD = [PRE_IN, IN_POST, MAX_BINARY_TREE, QUAD_TREE, SERIALIZE]
