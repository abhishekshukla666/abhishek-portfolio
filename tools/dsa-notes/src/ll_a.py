# Linked List · Implementation + Pointer Rewiring and Dummy Node (12). Tested in /home/claude/tests/ll_ports.py.

DESIGN = {
 "id": "design-linked-list", "lc": 707, "title": "Design Linked List", "diff": "Medium",
 "tags": ["Design", "Sentinel", "Doubly linked"], "tech": "Sentinel node + size counter",
 "problem": ["Implement <code>get(index)</code>, <code>addAtHead</code>, <code>addAtTail</code>, <code>addAtIndex(index, val)</code> and <code>deleteAtIndex(index)</code>. Invalid indexes are ignored (get returns −1). Adding at index == length appends.",
             "The point is the plumbing every later problem relies on: a sentinel (dummy) node removes the \"is this the head?\" special case."],
 "bullets": ["0 ≤ index, val ≤ 1000; up to 2000 calls.", "Don't use the built-in list."],
 "example": "addAtHead(1)     1\naddAtTail(3)     1 → 3\naddAtIndex(1, 2) 1 → 2 → 3\nget(1)           → 2\ndeleteAtIndex(1) 1 → 3\nget(1)           → 3",
 "example_note": "addAtIndex(length, v) appends; addAtIndex(length + 1, v) does nothing.",
 "approaches": [
  {"title": "Wrap a Swift array", "time": "O(n) insert / delete", "space": "O(n)",
   "intuition": "an array already supports every operation; inserting at the front shifts everything.",
   "steps": ["Check bounds, then call insert / remove."],
   "note": "Passes, but it isn't a linked list: worth saying out loud in an interview, then moving on.",
   "code": """class MyLinkedList {
    private var a: [Int] = []

    func get(_ index: Int) -> Int {
        a.indices.contains(index) ? a[index] : -1
    }
    func addAtHead(_ val: Int) { a.insert(val, at: 0) }
    func addAtTail(_ val: Int) { a.append(val) }
    func addAtIndex(_ index: Int, _ val: Int) {
        if index <= a.count { a.insert(val, at: index) }
    }
    func deleteAtIndex(_ index: Int) {
        if a.indices.contains(index) { a.remove(at: index) }
    }
}"""},
  {"title": "Singly linked with a sentinel", "time": "O(index)", "space": "O(n)",
   "intuition": "a dummy node sits before index 0, so \"the node before index i\" always exists. Every operation finds that node, then rewires one link.",
   "steps": ["node(before: i): walk i steps from the dummy.", "Insert: prev.next = Node(val, prev.next).", "Delete: prev.next = prev.next?.next.", "Keep size for O(1) bounds checks."],
   "note": "Head and tail operations reuse addAtIndex, so there's one code path to get right.",
   "code": """class MyLinkedList {
    private final class Node {
        var val: Int, next: Node?
        init(_ val: Int, _ next: Node? = nil) {
            self.val = val; self.next = next
        }
    }
    private let dummy = Node(0)  // sits before index 0
    private var size = 0

    func get(_ index: Int) -> Int {
        guard index < size else { return -1 }
        return node(before: index).next!.val
    }
    func addAtHead(_ val: Int) { addAtIndex(0, val) }
    func addAtTail(_ val: Int) { addAtIndex(size, val) }
    func addAtIndex(_ index: Int, _ val: Int) {
        guard index <= size else { return }
        let prev = node(before: index)
        prev.next = Node(val, prev.next)
        size += 1
    }
    func deleteAtIndex(_ index: Int) {
        guard index < size else { return }
        let prev = node(before: index)
        prev.next = prev.next?.next
        size -= 1
    }
    private func node(before index: Int) -> Node {
        var cur = dummy
        for _ in 0..<index { cur = cur.next! }
        return cur
    }
}"""},
  {"title": "Doubly linked, walk from the nearer end", "time": "O(min(i, n − i))", "space": "O(n)",
   "intuition": "head and tail sentinels plus prev links let you walk from whichever end is closer, and add at the tail in O(1).",
   "steps": ["node(at: i): i &lt; size / 2 → forward from head; else back from tail (i == size gives tail).", "Insert before node(at: i); delete node(at: i)."],
   "note": "Twice the links to update, half the walking.",
   "code": """class MyLinkedList {
    private final class Node {
        var val: Int
        var next: Node?
        weak var prev: Node?  // weak: no retain cycle
        init(_ val: Int) { self.val = val }
    }
    private let head = Node(0), tail = Node(0)
    private var size = 0
    init() { head.next = tail; tail.prev = head }

    private func node(at i: Int) -> Node {  // i == size → tail
        var cur: Node
        if i < size / 2 {
            cur = head.next!
            for _ in 0..<i { cur = cur.next! }
        } else {
            cur = tail
            for _ in 0..<(size - i) { cur = cur.prev! }
        }
        return cur
    }
    func get(_ index: Int) -> Int {
        index < size ? node(at: index).val : -1
    }
    func addAtHead(_ val: Int) { addAtIndex(0, val) }
    func addAtTail(_ val: Int) { addAtIndex(size, val) }
    func addAtIndex(_ index: Int, _ val: Int) {
        guard index <= size else { return }
        let after = node(at: index), before = after.prev!
        let n = Node(val)
        n.prev = before; n.next = after
        before.next = n; after.prev = n
        size += 1
    }
    func deleteAtIndex(_ index: Int) {
        guard index < size else { return }
        let n = node(at: index)
        n.prev!.next = n.next; n.next!.prev = n.prev
        size -= 1
    }
}""",
   "why": "<b>Swift note:</b> with strong <code>prev</code> and <code>next</code>, every pair of neighbours keeps the other alive, so the list is never freed. Make one direction <code>weak</code>. (Indexes are never negative here, so only the upper bound is checked.)"},
 ],
 "dry": {"intro": "the example calls · approach 2",
  "headers": ["Call", "node(before:)", "Rewire", "List"],
  "rows": [["addAtHead(1)","dummy","dummy.next = 1","1"],["addAtTail(3)","node 1","1.next = 3","1 → 3"],["addAtIndex(1, 2)","node 1","1.next = 2 → 3","1 → 2 → 3"],["deleteAtIndex(1)","node 1","1.next = 1.next.next","1 → 3 ✓"]],
  "hit": 3, "mono": [1, 2, 3]},
 "side": [["Array", "O(n) insert", "O(n)", "Not really a list"],
          ["Singly + sentinel", "O(index)", "O(n)", "Default answer"],
          ["Doubly + 2 sentinels", "O(min(i, n − i))", "O(n)", "Fast tail ops"]],
 "trigger": "Any list edit that might touch the head → start from a <b>dummy node</b> and find the node <i>before</i> the target.",
 "edges": "Index == size (append) · index &gt; size (ignore) · delete the only node · get on empty.",
 "related": "#641 Design Circular Deque · #146 LRU Cache · #1206 Design Skiplist",
 "recall": "dummy before index 0; node(before: i); insert prev.next = Node(v, prev.next); delete prev.next = prev.next?.next; track size.",
}

DEDUP = {
 "id": "remove-duplicates-sorted-list", "lc": 83, "title": "Remove Duplicates from Sorted List", "diff": "Easy",
 "tags": ["Linked list", "Sorted", "Skip node"], "tech": "Same as next → skip next",
 "problem": ["A sorted list; delete duplicates so every value appears once. Return the head.",
             "Sorted means copies sit next to each other, so each node only needs to look at its neighbour."],
 "bullets": ["0 ≤ n ≤ 300; sorted ascending."],
 "example": "1 → 1 → 2          → 1 → 2\n1 → 1 → 2 → 3 → 3  → 1 → 2 → 3",
 "example_note": "The first copy stays; later copies are unlinked.",
 "approaches": [
  {"title": "Collect distinct values, rebuild", "time": "O(n)", "space": "O(n)",
   "intuition": "read the values, keep one of each run, and build a new list.",
   "steps": ["Append a value only if it differs from the last kept one.", "Build a fresh list with a dummy tail."],
   "note": "Correct, but allocates a second list for no reason.",
   "code": """func deleteDuplicates(_ head: ListNode?) -> ListNode? {
    var vals: [Int] = [], cur = head
    while let node = cur {
        if vals.last != node.val { vals.append(node.val) }
        cur = node.next
    }
    let dummy = ListNode(0)
    var tail = dummy
    for v in vals { tail.next = ListNode(v); tail = tail.next! }
    return dummy.next
}"""},
  {"title": "Skip the next node while it's a copy", "time": "O(n)", "space": "O(1)",
   "intuition": "stand on a node; while its next has the same value, cut that next out. Only move on when the next value differs.",
   "steps": ["next.val == node.val → node.next = next.next (stay).", "Else move to next."],
   "note": "Not moving after a skip is what handles runs of three or more.",
   "code": """func deleteDuplicates(_ head: ListNode?) -> ListNode? {
    var cur = head
    while let node = cur, let next = node.next {
        if next.val == node.val {
            node.next = next.next  // skip the copy, stay here
        } else {
            cur = next
        }
    }
    return head
}""",
   "why": "<b>Swift note:</b> <code>while let a = x, let b = a.next</code> unwraps both in one condition and stops when either is nil."},
 ],
 "dry": {"intro": "<code>1 → 1 → 1 → 2</code> · approach 2",
  "headers": ["At", "Next", "Action", "List"],
  "rows": [["1 (first)","1","skip","1 → 1 → 2"],["1 (first)","1","skip","1 → 2"],["1 (first)","2","move on","1 → 2"],["2","nil","stop","1 → 2 ✓"]],
  "hit": 3},
 "side": [["Rebuild", "O(n)", "O(n)", "Never needed"],
          ["Skip copies", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Sorted list + duplicates → copies are <b>adjacent</b>: compare each node with its next.",
 "edges": "Empty list · one node · all equal · no duplicates.",
 "related": "#82 Remove Duplicates from Sorted List II · #26 Remove Duplicates from Sorted Array",
 "recall": "While node.next has the same value, node.next = node.next.next; else advance. O(n), O(1).",
}

DEDUP2 = {
 "id": "remove-duplicates-sorted-list-ii", "lc": 82, "title": "Remove Duplicates from Sorted List II", "diff": "Medium",
 "tags": ["Linked list", "Dummy node", "Runs"], "tech": "prev = last node that stays",
 "problem": ["A sorted list; delete <b>every</b> node whose value appears more than once, keeping only values that were unique.",
             "Unlike #83, the first copy goes too, and the head itself may be deleted. That's the classic signal for a dummy node."],
 "bullets": ["0 ≤ n ≤ 300; sorted ascending."],
 "example": "1 → 2 → 3 → 3 → 4 → 4 → 5\n→ 1 → 2 → 5\n\n1 → 1 → 1 → 2 → 3  → 2 → 3",
 "example_note": "In the second list the head is removed, so return dummy.next, not head.",
 "approaches": [
  {"title": "Count values, relink the unique nodes", "time": "O(n)", "space": "O(n)",
   "intuition": "count every value in a dictionary, then walk again and chain together only the nodes whose count is 1.",
   "steps": ["count[v] += 1 for every node.", "Second pass: count == 1 → append to the new tail.", "tail.next = nil."],
   "note": "Doesn't even need the list to be sorted.",
   "code": """func deleteDuplicates(_ head: ListNode?) -> ListNode? {
    var count: [Int: Int] = [:], cur = head
    while let n = cur { count[n.val, default: 0] += 1; cur = n.next }
    let dummy = ListNode(0)
    var tail = dummy
    cur = head
    while let n = cur {
        if count[n.val] == 1 { tail.next = n; tail = n }
        cur = n.next
    }
    tail.next = nil  // cut whatever followed the last kept node
    return dummy.next
}"""},
  {"title": "Dummy + skip whole runs", "time": "O(n)", "space": "O(1)",
   "intuition": "prev is the last node certain to stay (starting at the dummy). Look at prev.next: if it starts a run of equal values, jump prev.next past the entire run; otherwise it's unique, so advance prev.",
   "steps": ["cur = prev.next.", "cur.next has cur's value → find the first node with another value; prev.next = it.", "Else prev = cur."],
   "note": "prev doesn't move after a deletion, because the node now after it hasn't been checked yet.",
   "code": """func deleteDuplicates(_ head: ListNode?) -> ListNode? {
    let dummy = ListNode(0, head)
    var prev = dummy  // last node known to stay
    while let cur = prev.next {
        if let nxt = cur.next, nxt.val == cur.val {
            var end: ListNode? = nxt
            while let e = end, e.val == cur.val { end = e.next }
            prev.next = end  // drop the whole run
        } else {
            prev = cur
        }
    }
    return dummy.next
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3 → 3 → 4 → 4 → 5</code> · approach 2",
  "headers": ["prev", "cur", "Run?", "Action"],
  "rows": [["dummy","1","no","prev = 1"],["1","2","no","prev = 2"],["2","3","3 3","2.next = 4"],["2","4","4 4","2.next = 5"],["2","5","no","prev = 5 → 1 → 2 → 5 ✓"]],
  "hit": 4},
 "side": [["Count + relink", "O(n)", "O(n)", "Unsorted input too"],
          ["Dummy + skip runs", "O(n)", "O(1)", "Default answer"]],
 "trigger": "The head itself may be deleted → <b>dummy node</b>; delete whole groups by jumping prev.next past them.",
 "edges": "Head run deleted · everything deleted (return nil) · run at the tail · no duplicates.",
 "related": "#83 Remove Duplicates from Sorted List · #1836 Remove Duplicates From an Unsorted Linked List",
 "recall": "prev = dummy; if prev.next starts a run, prev.next = first node after the run; else prev = prev.next.",
}

DELETE_NODE = {
 "id": "delete-node-linked-list", "lc": 237, "title": "Delete Node in a Linked List", "diff": "Medium",
 "tags": ["Linked list", "Trick", "Copy value"], "tech": "Become your successor",
 "problem": ["You're given only the node to delete (never the tail), not the head. Remove its value from the list.",
             "You can't reach the previous node, so you can't unlink this one. Instead, copy the next node's value into it and unlink the next node."],
 "bullets": ["2 ≤ n ≤ 1000; all values unique.", "node is not the last node."],
 "example": "4 → 5 → 1 → 9, node = 5\n→ 4 → 1 → 9\n\n4 → 5 → 1 → 9, node = 1\n→ 4 → 5 → 9",
 "example_note": "The node object for 5 survives; it now holds 1.",
 "approaches": [
  {"title": "Shift every later value left", "time": "O(n)", "space": "O(1)",
   "intuition": "copy each next value one step back, then drop the last node.",
   "steps": ["cur.val = cur.next.val.", "If cur.next is the last node, cut it; else move on."],
   "note": "Works, but rewrites the whole rest of the list.",
   "code": """func deleteNode(_ node: ListNode?) {
    var cur = node!
    while let next = cur.next {
        cur.val = next.val
        if next.next == nil { cur.next = nil; break }  // drop last
        cur = next
    }
}"""},
  {"title": "Copy the next value, skip the next node", "time": "O(1)", "space": "O(1)",
   "intuition": "after copying next's value, this node looks exactly like next. Unlink next and the list reads as if this node were deleted.",
   "steps": ["node.val = next.val.", "node.next = next.next."],
   "note": "This is why the tail is excluded: it has no successor to copy.",
   "code": """func deleteNode(_ node: ListNode?) {
    guard let node = node, let next = node.next else { return }
    node.val = next.val
    node.next = next.next
}"""},
 ],
 "dry": {"intro": "<code>4 → 5 → 1 → 9</code>, node = 5 · approach 2",
  "headers": ["Step", "Node", "List"],
  "rows": [["Copy","5 becomes 1","4 → 1 → 1 → 9"],["Skip","node.next = 9","4 → 1 → 9 ✓"]],
  "hit": 1},
 "side": [["Shift values", "O(n)", "O(1)", "First idea"],
          ["Copy + skip", "O(1)", "O(1)", "Default answer"]],
 "trigger": "No access to the previous node → <b>copy the successor into this node</b> and delete the successor.",
 "edges": "Second-to-last node · the head · (tail excluded by the problem).",
 "related": "#203 Remove Linked List Elements · #19 Remove Nth Node From End of List",
 "recall": "node.val = node.next.val; node.next = node.next.next. O(1).",
}

PARTITION = {
 "id": "partition-list", "lc": 86, "title": "Partition List", "diff": "Medium",
 "tags": ["Linked list", "Two dummies", "Stable"], "tech": "Two lists, then join",
 "problem": ["Rearrange the list so all nodes with value &lt; x come before nodes with value ≥ x, keeping the original order inside each group.",
             "Like sorting people into two queues without letting anyone cut ahead in their own queue, then joining the queues."],
 "bullets": ["0 ≤ n ≤ 200; −100 ≤ values, x ≤ 200."],
 "example": "1 → 4 → 3 → 2 → 5 → 2, x = 3\n→ 1 → 2 → 2 → 4 → 3 → 5\n\n2 → 1, x = 2 → 1 → 2",
 "example_note": "4 still comes before 3 and 5: the order within the group is kept.",
 "approaches": [
  {"title": "Split values into two arrays, rebuild", "time": "O(n)", "space": "O(n)",
   "intuition": "collect small and big values in order, then build small + big.",
   "steps": ["v &lt; x → small, else big.", "Build a new list from small + big."],
   "note": "Allocates n new nodes.",
   "code": """func partition(_ head: ListNode?, _ x: Int) -> ListNode? {
    var small: [Int] = [], big: [Int] = [], cur = head
    while let n = cur {
        if n.val < x { small.append(n.val) } else { big.append(n.val) }
        cur = n.next
    }
    let dummy = ListNode(0)
    var tail = dummy
    for v in small + big { tail.next = ListNode(v); tail = tail.next! }
    return dummy.next
}"""},
  {"title": "Two dummy lists, then join", "time": "O(n)", "space": "O(1)",
   "intuition": "walk once and append each node to the end of a \"less\" list or a \"more\" list. Join less → more at the end.",
   "steps": ["Two dummies, two tails.", "Append each node to the right tail.", "more.next = nil; less.next = moreHead.next."],
   "note": "Cutting more's tail matters: it may still point into the less list, which would make a cycle.",
   "code": """func partition(_ head: ListNode?, _ x: Int) -> ListNode? {
    let lessHead = ListNode(0), moreHead = ListNode(0)
    var less = lessHead, more = moreHead, cur = head
    while let n = cur {
        if n.val < x { less.next = n; less = n }
        else { more.next = n; more = n }
        cur = n.next
    }
    more.next = nil  // old link may point back: cycle
    less.next = moreHead.next
    return lessHead.next
}"""},
 ],
 "dry": {"intro": "<code>1 → 4 → 3 → 2 → 5 → 2</code>, x = 3 · approach 2",
  "headers": ["Node", "&lt; 3?", "less", "more"],
  "rows": [["1","yes","1",""],["4","no","1","4"],["3","no","1","4 3"],["2","yes","1 2","4 3"],["5","no","1 2","4 3 5"],["2","yes","1 2 2","4 3 5 → join ✓"]],
  "hit": 5},
 "side": [["Arrays + rebuild", "O(n)", "O(n)", "Quick to write"],
          ["Two dummies", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Split a list into groups while keeping order → <b>one dummy per group</b>, append, then stitch.",
 "edges": "Empty · all &lt; x · all ≥ x · last node goes to less (more's tail must be cut).",
 "related": "#328 Odd Even Linked List · #75 Sort Colors · #2161 Partition Array According to Given Pivot",
 "recall": "Two dummies; append each node to less or more; more.next = nil; less.next = moreHead.next.",
}

ODD_EVEN = {
 "id": "odd-even-linked-list", "lc": 328, "title": "Odd Even Linked List", "diff": "Medium",
 "tags": ["Linked list", "Two chains", "In place"], "tech": "Weave odd and even chains",
 "problem": ["Group all nodes at odd positions (1st, 3rd, 5th…) first, then all nodes at even positions, keeping order within each group. Positions, not values.",
             "Like dealing cards into two piles alternately, then stacking the second pile under the first."],
 "bullets": ["0 ≤ n ≤ 10⁴.", "O(1) extra space and O(n) time."],
 "example": "1 → 2 → 3 → 4 → 5  → 1 → 3 → 5 → 2 → 4\n\n2 → 1 → 3 → 5 → 6 → 4 → 7\n→ 2 → 3 → 6 → 7 → 1 → 5 → 4",
 "example_note": "Position 1 is odd, so the head stays first.",
 "approaches": [
  {"title": "Array of nodes, relink in the new order", "time": "O(n)", "space": "O(n)",
   "intuition": "store the nodes, take indices 0, 2, 4… then 1, 3, 5…, and point each at the next.",
   "steps": ["nodes = every node.", "order = even indices + odd indices.", "Link neighbours; last.next = nil."],
   "note": "Clear, but uses an array of n references.",
   "code": """func oddEvenList(_ head: ListNode?) -> ListNode? {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    let odd = stride(from: 0, to: nodes.count, by: 2)
    let even = stride(from: 1, to: nodes.count, by: 2)
    let order = (odd.map { $0 } + even.map { $0 }).map { nodes[$0] }
    for (a, b) in zip(order, order.dropFirst()) { a.next = b }
    order.last?.next = nil
    return order.first
}"""},
  {"title": "Two chains, then attach", "time": "O(n)", "space": "O(1)",
   "intuition": "odd and even pointers leapfrog: odd links to the node after even, then even links to the node after the new odd. At the end, attach the even chain after the last odd.",
   "steps": ["odd = head, even = head.next; remember evenHead.", "While even and even.next exist: odd.next = even.next; odd moves; even.next = odd.next; even moves.", "odd.next = evenHead."],
   "note": "The loop condition guards both odd and even lengths.",
   "code": """func oddEvenList(_ head: ListNode?) -> ListNode? {
    guard let head = head else { return nil }
    var odd = head, even = head.next
    let evenHead = even
    while let e = even, let nextOdd = e.next {
        odd.next = nextOdd; odd = nextOdd
        e.next = nextOdd.next; even = e.next
    }
    odd.next = evenHead
    return head
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3 → 4 → 5</code> · approach 2",
  "headers": ["Step", "odd chain", "even chain"],
  "rows": [["Start","1","2"],["Leap","1 → 3","2 → 4"],["Leap","1 → 3 → 5","2 → 4 → nil"],["Attach","1 → 3 → 5 → 2 → 4 ✓",""]],
  "hit": 3},
 "side": [["Array relink", "O(n)", "O(n)", "Easy to verify"],
          ["Two chains", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Regroup nodes by position → <b>two leapfrogging pointers</b> building two chains, then attach.",
 "edges": "0, 1 or 2 nodes · odd vs even length.",
 "related": "#86 Partition List · #725 Split Linked List in Parts · #2181 Merge Nodes in Between Zeros",
 "recall": "odd.next = even.next; odd = odd.next; even.next = odd.next; even = even.next; finally odd.next = evenHead.",
}

SWAP_PAIRS = {
 "id": "swap-nodes-in-pairs", "lc": 24, "title": "Swap Nodes in Pairs", "diff": "Medium",
 "tags": ["Linked list", "Dummy node", "Recursion"], "tech": "prev → b → a → rest",
 "problem": ["Swap every two adjacent nodes and return the new head. Swap the nodes themselves, not their values.",
             "Like partners in a line swapping places pair by pair; an odd one out at the end stays."],
 "bullets": ["0 ≤ n ≤ 100."],
 "example": "1 → 2 → 3 → 4  → 2 → 1 → 4 → 3\n1 → 2 → 3      → 2 → 1 → 3\n[]             → []",
 "example_note": "The second node becomes the new head.",
 "approaches": [
  {"title": "Array of nodes: swap, relink", "time": "O(n)", "space": "O(n)",
   "intuition": "put the nodes in an array, swap neighbours in the array, then rebuild the links.",
   "steps": ["swapAt(i, i + 1) for i = 0, 2, 4…", "Link neighbours; last.next = nil."],
   "note": "Moves nodes, not values, but needs O(n) extra.",
   "code": """func swapPairs(_ head: ListNode?) -> ListNode? {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    for i in stride(from: 0, to: nodes.count - 1, by: 2) {
        nodes.swapAt(i, i + 1)
    }
    for (a, b) in zip(nodes, nodes.dropFirst()) { a.next = b }
    nodes.last?.next = nil
    return nodes.first
}"""},
  {"title": "Recursion: swap one pair, recurse on the rest", "time": "O(n)", "space": "O(n) stack",
   "intuition": "the second node becomes the new head; the first node points at the swapped rest of the list.",
   "steps": ["Fewer than 2 nodes → return head.", "first.next = swapPairs(second.next).", "second.next = first; return second."],
   "note": "Short and clear; uses one stack frame per pair.",
   "code": """func swapPairs(_ head: ListNode?) -> ListNode? {
    guard let first = head, let second = first.next else {
        return head
    }
    first.next = swapPairs(second.next)
    second.next = first
    return second
}"""},
  {"title": "Dummy + three pointer moves per pair", "time": "O(n)", "space": "O(1)",
   "intuition": "prev sits before the pair (a, b). Three assignments turn prev → a → b → rest into prev → b → a → rest; then a is the node before the next pair.",
   "steps": ["a.next = b.next.", "b.next = a.", "prev.next = b; prev = a."],
   "note": "Do the assignments in this order and no link is lost.",
   "code": """func swapPairs(_ head: ListNode?) -> ListNode? {
    let dummy = ListNode(0, head)
    var prev = dummy
    while let a = prev.next, let b = a.next {
        a.next = b.next  // a points past the pair
        b.next = a
        prev.next = b
        prev = a  // a is now the pair's tail
    }
    return dummy.next
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3 → 4</code> · approach 3",
  "headers": ["prev", "Pair", "After the three moves", "prev ="],
  "rows": [["dummy","(1, 2)","dummy → 2 → 1 → 3 → 4","1"],["1","(3, 4)","… 1 → 4 → 3 → nil","3"],["3","none","stop: 2 → 1 → 4 → 3 ✓",""]],
  "hit": 2},
 "side": [["Array relink", "O(n)", "O(n)", "Quick check"],
          ["Recursion", "O(n)", "O(n) stack", "Cleanest code"],
          ["Iterative dummy", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Rewire a fixed-size group at a time → <b>prev before the group</b>, a few ordered assignments, then move prev to the group's new tail.",
 "edges": "0 or 1 node · odd length (last stays).",
 "related": "#25 Reverse Nodes in k-Group · #1721 Swapping Nodes in a Linked List",
 "recall": "a.next = b.next; b.next = a; prev.next = b; prev = a.",
}

ROTATE_LIST = {
 "id": "rotate-list", "lc": 61, "title": "Rotate List", "diff": "Medium",
 "tags": ["Linked list", "Ring", "k % n"], "tech": "Close the ring, cut it",
 "problem": ["Rotate the list to the right by k places: the last k nodes move to the front.",
             "Like a necklace: join the ends into a circle, turn it, and cut it at a new spot."],
 "bullets": ["0 ≤ n ≤ 500; 0 ≤ k ≤ 2 · 10⁹.", "k can be far bigger than n, so use k % n."],
 "example": "1 → 2 → 3 → 4 → 5, k = 2\n→ 4 → 5 → 1 → 2 → 3\n\n0 → 1 → 2, k = 4 → 2 → 0 → 1",
 "example_note": "k = 4 on 3 nodes is the same as k = 1.",
 "approaches": [
  {"title": "Move the last node to the front, k % n times", "time": "O(n · (k % n))", "space": "O(1)",
   "intuition": "one rotation = detach the tail, put it in front. Repeat.",
   "steps": ["n = length; k %= n.", "Each round: find the second-to-last, cut, link the old tail to the head."],
   "note": "Up to n − 1 rounds of O(n): O(n²).",
   "code": """func rotateRight(_ head: ListNode?, _ k: Int) -> ListNode? {
    guard head?.next != nil else { return head }
    var n = 0, cur = head
    while let node = cur { n += 1; cur = node.next }
    var head = head!
    for _ in 0..<(k % n) {  // last node to the front
        var prev = head
        while let next = prev.next, next.next != nil {
            prev = next
        }
        let last = prev.next!
        prev.next = nil
        last.next = head
        head = last
    }
    return head
}"""},
  {"title": "Close into a ring, cut at n − k % n", "time": "O(n)", "space": "O(1)",
   "intuition": "find the tail and the length. The new tail is node n − k % n − 1 (0-based); the node after it is the new head. Link the old tail to the old head, then cut.",
   "steps": ["Walk to the tail, counting n.", "steps = k % n; 0 → unchanged.", "Walk n − steps − 1 to the new tail.", "newHead = newTail.next; newTail.next = nil; tail.next = head."],
   "note": "Two walks, no repeated work.",
   "code": """func rotateRight(_ head: ListNode?, _ k: Int) -> ListNode? {
    guard let head = head, head.next != nil else { return head }
    var n = 1, tail = head
    while let next = tail.next { tail = next; n += 1 }
    let steps = k % n
    if steps == 0 { return head }
    var newTail = head
    for _ in 0..<(n - steps - 1) { newTail = newTail.next! }
    let newHead = newTail.next
    newTail.next = nil
    tail.next = head  // old tail → old head
    return newHead
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3 → 4 → 5</code>, k = 2 · approach 2",
  "headers": ["Step", "Value"],
  "rows": [["n, tail","5, node 5"],["steps = k % n","2"],["newTail (walk 5 − 2 − 1 = 2)","node 3"],["Cut + link","3.next = nil; 5.next = 1"],["Result","4 → 5 → 1 → 2 → 3 ✓"]],
  "hit": 4, "mono": [1]},
 "side": [["k % n single moves", "O(n²)", "O(1)", "First idea"],
          ["Ring + cut", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Rotate a list by k → <b>k % n</b>, then cut at length − k.",
 "edges": "Empty or one node · k == 0 · k multiple of n · k &gt; n.",
 "related": "#189 Rotate Array · #796 Rotate String",
 "recall": "Count n and find tail; s = k % n; new tail at index n − s − 1; cut, tail.next = head.",
}

MERGE_BETWEEN = {
 "id": "merge-in-between-linked-lists", "lc": 1669, "title": "Merge In Between Linked Lists", "diff": "Medium",
 "tags": ["Linked list", "Splice"], "tech": "Find the two anchors, splice",
 "problem": ["Remove list1's nodes from index a to index b (0-based, inclusive) and put list2 in their place.",
             "Like replacing a section of train track: find the rail before the gap and the rail after it, then fit the new section between them."],
 "bullets": ["3 ≤ list1 length ≤ 10⁴; 1 ≤ a ≤ b &lt; length − 1.", "1 ≤ list2 length ≤ 10⁴."],
 "example": "list1 = 10 → 1 → 13 → 6 → 9 → 5\na = 3, b = 4\nlist2 = 1000 → 1001 → 1002\n→ 10 → 1 → 13 → 1000 → 1001\n  → 1002 → 5",
 "example_note": "Indices 3 and 4 (6 and 9) are removed.",
 "approaches": [
  {"title": "Values into arrays, rebuild", "time": "O(n + m)", "space": "O(n + m)",
   "intuition": "read both lists' values, splice the arrays, build a new list.",
   "steps": ["v1[..&lt;a] + v2 + v1[(b + 1)...].", "Build with a dummy tail."],
   "note": "Throws away every original node.",
   "code": """func mergeInBetween(_ list1: ListNode?, _ a: Int, _ b: Int,
                    _ list2: ListNode?) -> ListNode? {
    func values(_ l: ListNode?) -> [Int] {
        var v: [Int] = [], c = l
        while let n = c { v.append(n.val); c = n.next }
        return v
    }
    let v1 = values(list1)
    let merged = Array(v1[..<a]) + values(list2) + v1[(b + 1)...]
    let dummy = ListNode(0)
    var tail = dummy
    for v in merged { tail.next = ListNode(v); tail = tail.next! }
    return dummy.next
}"""},
  {"title": "Two anchors + list2's tail", "time": "O(n + m)", "space": "O(1)",
   "intuition": "you need three nodes: the one before index a, the one after index b, and list2's tail. Then two links do the splice.",
   "steps": ["beforeA = walk a − 1 steps.", "afterB = walk b − a + 1 more from beforeA.next.", "tail2 = last node of list2.", "beforeA.next = list2; tail2.next = afterB."],
   "note": "a ≥ 1 guarantees beforeA exists, so no dummy is needed.",
   "code": """func mergeInBetween(_ list1: ListNode?, _ a: Int, _ b: Int,
                    _ list2: ListNode?) -> ListNode? {
    var beforeA = list1!
    for _ in 0..<(a - 1) { beforeA = beforeA.next! }
    var afterB = beforeA.next
    for _ in 0..<(b - a + 1) { afterB = afterB?.next }
    var tail2 = list2!
    while let next = tail2.next { tail2 = next }
    beforeA.next = list2
    tail2.next = afterB
    return list1
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Anchor", "Found"],
  "rows": [["beforeA (index 2)","13"],["afterB (index 5)","5"],["tail2","1002"],["Splice","13 → 1000 … 1002 → 5 ✓"]],
  "hit": 3},
 "side": [["Arrays", "O(n + m)", "O(n + m)", "Never needed"],
          ["Anchors + splice", "O(n + m)", "O(1)", "Default answer"]],
 "trigger": "Replace a section of a list → find the node <b>before</b> and the node <b>after</b> the section, then two links.",
 "edges": "a == b (one node removed) · b = length − 2 · list2 of one node.",
 "related": "#92 Reverse Linked List II · #2 Add Two Numbers",
 "recall": "beforeA = node a − 1; afterB = node b + 1; beforeA.next = list2; list2Tail.next = afterB.",
}

CIRC_INSERT = {
 "id": "insert-sorted-circular-list", "lc": 708, "title": "Insert into a Sorted Circular Linked List", "diff": "Medium",
 "tags": ["Circular list", "Edge cases", "Premium"], "tech": "Normal gap, wrap gap, or anywhere",
 "problem": ["A circular list is sorted ascending, but the node you're given can be anywhere in the circle. Insert insertVal so it stays sorted and return the given node (or the new node if the list was empty).",
             "Three cases: x fits between two neighbours (prev ≤ x ≤ next); x is a new max or min, so it goes at the wrap point where values drop; or all values are equal, so anywhere works."],
 "bullets": ["0 ≤ n ≤ 5 · 10⁴.", "Empty list → a one-node circle pointing to itself.", "LeetCode Premium problem."],
 "example": "3 → 4 → 1 → (back to 3)\ninsertVal = 2\n→ 3 → 4 → 1 → 2 → (3)\n\n[] , 1 → 1 → (itself)",
 "example_note": "The given head is 3, not the smallest node.",
 "approaches": [
  {"title": "Find the wrap point, then insert as in a sorted list", "time": "O(n)", "space": "O(1)",
   "intuition": "walk until values drop (that node is the max, its next is the min). New max or min goes after the max; otherwise scan forward from the min like a normal sorted list.",
   "steps": ["maxNode: walk while next.val ≥ val, stopping after one lap.", "x ≥ max or x ≤ min → insert after maxNode.", "Else from minNode, move while next.val &lt; x; insert there."],
   "note": "Two easy passes; the lap check covers the all-equal case.",
   "code": """func insert(_ head: Node?, _ insertVal: Int) -> Node? {
    let node = Node(insertVal), x = insertVal
    guard let head = head else { node.next = node; return node }
    var maxNode = head  // last node before values drop
    while maxNode.next !== head && maxNode.val <= maxNode.next!.val {
        maxNode = maxNode.next!
    }
    let minNode = maxNode.next!
    var prev = maxNode  // new max or min goes after the max
    if x > maxNode.val == false && x < minNode.val == false {
        prev = minNode
        while prev.next!.val < x { prev = prev.next! }
    }
    node.next = prev.next
    prev.next = node
    return head
}"""},
  {"title": "One lap checking the three cases", "time": "O(n)", "space": "O(1)",
   "intuition": "look at each pair (prev, cur) around the circle once. Stop at a normal gap (prev ≤ x ≤ cur) or at the wrap gap (prev &gt; cur) when x is a new max or min. A full lap with no stop means all values are equal.",
   "steps": ["prev = head, cur = head.next.", "prev ≤ x ≤ cur → stop.", "prev &gt; cur and (x ≥ prev or x ≤ cur) → stop.", "Advance; stop after one lap.", "Insert between prev and cur."],
   "note": "One pass, one insertion point, no special case afterwards.",
   "code": """func insert(_ head: Node?, _ insertVal: Int) -> Node? {
    let node = Node(insertVal), x = insertVal
    guard let head = head else { node.next = node; return node }
    var prev = head, cur = head.next!
    repeat {
        if prev.val <= x && x <= cur.val { break }  // normal gap
        if prev.val > cur.val && (x >= prev.val || x <= cur.val) {
            break  // wrap gap: new max or new min
        }
        prev = cur; cur = cur.next!
    } while prev !== head  // one lap; all equal → anywhere
    prev.next = node
    node.next = cur
    return head
}"""},
 ],
 "dry": {"intro": "<code>3 → 4 → 1 → (3)</code>, x = 2 · approach 2",
  "headers": ["prev", "cur", "Normal gap?", "Wrap gap?"],
  "rows": [["3","4","3 ≤ 2 ≤ 4? no","no"],["4","1","no","4 &gt; 1, but 2 is neither ≥ 4 nor ≤ 1"],["1","3","1 ≤ 2 ≤ 3 ✓","→ insert: 1 → 2 → 3"]],
  "hit": 2, "mono": [0, 1]},
 "side": [["Wrap point first", "O(n)", "O(1)", "Two simple passes"],
          ["One lap, 3 cases", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Sorted <b>circular</b> list → handle the <b>wrap gap</b> (where values drop) and the all-equal lap explicitly.",
 "edges": "Empty list · one node · all equal · new max · new min · duplicates of x.",
 "related": "#147 Insertion Sort List · #61 Rotate List",
 "recall": "Stop at prev ≤ x ≤ cur, or at prev &gt; cur with x ≥ prev or x ≤ cur, or after one lap; insert between prev and cur.",
}

FLATTEN = {
 "id": "flatten-multilevel-doubly-list", "lc": 430, "title": "Flatten a Multilevel Doubly Linked List", "diff": "Medium",
 "tags": ["Doubly linked", "DFS", "Splice"], "tech": "Splice the child list in after its parent",
 "problem": ["Nodes have prev, next and child pointers; a child starts its own list, which may have children too. Flatten everything into one doubly linked list: a node's child list comes right after it, before its next. Set all child pointers to nil.",
             "Like expanding nested folders in a file browser: open a folder and its contents appear right below it, before the next item."],
 "bullets": ["0 ≤ nodes ≤ 1000.", "prev pointers must be correct too."],
 "example": "1 - 2 - 3 - 4\n        |\n        7 - 8\n            |\n            11\n→ 1 2 3 7 8 11 4",
 "example_note": "This is a pre-order walk: node, then its child list, then its next.",
 "approaches": [
  {"title": "Pre-order DFS into an array, relink", "time": "O(n)", "space": "O(n)",
   "intuition": "visit node, child list, next list (in that order) and record nodes. Then rebuild prev / next from the array and clear children.",
   "steps": ["dfs(node): append, dfs(child), dfs(next).", "Relink neighbours; child = nil."],
   "note": "Recursion goes as deep as the total number of nodes.",
   "code": """func flatten(_ head: Node?) -> Node? {
    var order: [Node] = []
    func dfs(_ node: Node?) {
        guard let node = node else { return }
        order.append(node)
        dfs(node.child)
        dfs(node.next)
    }
    dfs(head)
    for (i, node) in order.enumerated() {
        node.child = nil
        node.prev = i > 0 ? order[i - 1] : nil
        node.next = i + 1 < order.count ? order[i + 1] : nil
    }
    return head
}"""},
  {"title": "Recursion that returns the flattened tail", "time": "O(n)", "space": "O(depth)",
   "intuition": "flatten a child list and get back its last node; then wire node → child … childTail → next.",
   "steps": ["For each node with a child: childTail = flattenTail(child).", "node ⇄ child; childTail ⇄ old next; child = nil.", "Return the last node seen."],
   "note": "Each node is relinked once; the stack only grows with the nesting depth.",
   "code": """func flatten(_ head: Node?) -> Node? {
    // flattens the list from head; returns its last node
    func flattenTail(_ head: Node?) -> Node? {
        var cur = head, last: Node? = nil
        while let node = cur {
            let next = node.next
            if let child = node.child {
                let childTail = flattenTail(child)!
                node.next = child; child.prev = node
                node.child = nil
                childTail.next = next; next?.prev = childTail
                last = childTail
            } else {
                last = node
            }
            cur = next
        }
        return last
    }
    _ = flattenTail(head)
    return head
}"""},
  {"title": "Iterative splice, no recursion", "time": "O(n)", "space": "O(1)",
   "intuition": "walk the top list. At a node with a child, find the child list's tail, splice the whole child list between node and node.next, and keep walking: deeper children are met later in the same walk.",
   "steps": ["tail = last node of child's level.", "tail ⇄ node.next.", "node ⇄ child; child = nil.", "cur = node.next."],
   "note": "Each level's tail is searched once, so the total work is still O(n).",
   "code": """func flatten(_ head: Node?) -> Node? {
    var cur = head
    while let node = cur {
        if let child = node.child {
            var tail = child  // last node of the child's level
            while let next = tail.next { tail = next }
            tail.next = node.next
            node.next?.prev = tail
            node.next = child
            child.prev = node
            node.child = nil
        }
        cur = node.next
    }
    return head
}"""},
 ],
 "dry": {"intro": "the example · approach 3",
  "headers": ["At", "Child?", "Splice", "List so far"],
  "rows": [["1, 2","no","","1 2 3 4"],["3","7 - 8","tail 8 ⇄ 4","1 2 3 7 8 4"],["7","no","","same"],["8","11","tail 11 ⇄ 4","1 2 3 7 8 11 4"],["11, 4","no","","done ✓"]],
  "hit": 4},
 "side": [["DFS + array", "O(n)", "O(n)", "Easiest to trust"],
          ["Return the tail", "O(n)", "O(depth)", "Each node once"],
          ["Iterative splice", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Nested lists to flatten in place → <b>splice the child level</b> (find its tail) and keep walking.",
 "edges": "Empty · child on the last node (tail.next = nil) · deep nesting · fix every prev.",
 "related": "#114 Flatten Binary Tree to Linked List · #341 Flatten Nested List Iterator",
 "recall": "At a node with a child: find the child level's tail; tail ⇄ node.next; node ⇄ child; child = nil; continue.",
}

COPY_RANDOM = {
 "id": "copy-list-random-pointer", "lc": 138, "title": "Copy List with Random Pointer", "diff": "Medium",
 "tags": ["Deep copy", "Hash map", "Interleave"], "tech": "Map old → new, or weave copies in",
 "problem": ["Each node has next and a random pointer (to any node or nil). Return a deep copy: brand-new nodes whose next and random point to the corresponding new nodes.",
             "The hard part: a random pointer can point forward to a node you haven't copied yet. So you need a way to find \"the copy of node X\" at any time."],
 "bullets": ["0 ≤ n ≤ 1000.", "The original list must be left unchanged."],
 "example": "nodes [val, random index]:\n[[7, nil], [13, 0], [11, 4],\n [10, 2], [1, 0]]\n→ the same shape, all new nodes",
 "example_note": "No pointer in the copy may point back into the original list.",
 "approaches": [
  {"title": "Dictionary: original → copy", "time": "O(n)", "space": "O(n)",
   "intuition": "pass 1 creates a copy for every node. Pass 2 fills each copy's next and random by looking up the copies of the original's targets.",
   "steps": ["copy[id(n)] = Node(n.val).", "c.next = copy of n.next; c.random = copy of n.random."],
   "note": "Clear and standard. Classes aren't Hashable by default, so key by ObjectIdentifier.",
   "code": """func copyRandomList(_ head: Node?) -> Node? {
    var copy: [ObjectIdentifier: Node] = [:]
    func of(_ n: Node?) -> Node? { n.map { copy[ObjectIdentifier($0)]! } }
    var cur = head
    while let n = cur {
        copy[ObjectIdentifier(n)] = Node(n.val)
        cur = n.next
    }
    cur = head
    while let n = cur {
        let c = of(n)!
        c.next = of(n.next)
        c.random = of(n.random)
        cur = n.next
    }
    return of(head)
}"""},
  {"title": "Weave copies in, set randoms, unweave", "time": "O(n)", "space": "O(1) extra",
   "intuition": "put each copy right after its original: A → A' → B → B'. Now \"the copy of X\" is simply X.next, so A'.random = A.random.next. Finally split the two lists apart, restoring the original.",
   "steps": ["Insert a copy after every node.", "copy.random = original.random?.next.", "Unzip: original.next = copy.next; append copy to the result."],
   "note": "The list's own shape replaces the dictionary.",
   "code": """func copyRandomList(_ head: Node?) -> Node? {
    var cur = head
    while let n = cur {  // A → A' → B → B' …
        let c = Node(n.val)
        c.next = n.next; n.next = c
        cur = c.next
    }
    cur = head
    while let n = cur {  // copy of X is X.next
        n.next!.random = n.random?.next
        cur = n.next!.next
    }
    let dummy = Node(0)
    var tail = dummy
    cur = head
    while let n = cur {  // unzip, restoring the original
        let c = n.next!
        n.next = c.next
        tail.next = c; tail = c
        cur = n.next
    }
    return dummy.next
}"""},
 ],
 "dry": {"intro": "<code>A(7) → B(13)</code>, B.random = A · approach 2",
  "headers": ["Pass", "List"],
  "rows": [["Weave","A → A' → B → B'"],["Randoms","B'.random = B.random.next = A'"],["Unzip","A → B and A' → B' ✓"]],
  "hit": 2, "mono": [1]},
 "side": [["Dictionary", "O(n)", "O(n)", "Default answer"],
          ["Weave", "O(n)", "O(1) extra", "Space follow-up"]],
 "trigger": "Deep copy of a pointer structure → <b>map old → new</b> (or keep each copy next to its original).",
 "edges": "Empty list · random = nil · random = self · random pointing forward.",
 "related": "#133 Clone Graph · #1485 Clone Binary Tree With Random Pointer",
 "recall": "Weave A → A' → B → B'; A'.random = A.random?.next; unzip. Or a dictionary keyed by ObjectIdentifier.",
}

IMPLEMENTATION = [DESIGN]
REWIRING = [DEDUP, DEDUP2, DELETE_NODE, PARTITION, ODD_EVEN, SWAP_PAIRS, ROTATE_LIST,
            MERGE_BETWEEN, CIRC_INSERT, FLATTEN, COPY_RANDOM]
