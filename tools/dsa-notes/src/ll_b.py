# Linked List · Merging and List Arithmetic (4), Fast and Slow Pointers (5), In-place Reversal (5).
# Tested in /home/claude/tests/ll_ports.py.

MERGE_TWO = {
 "id": "merge-two-sorted-lists", "lc": 21, "title": "Merge Two Sorted Lists", "diff": "Easy",
 "tags": ["Linked list", "Dummy node", "Merge"], "tech": "Take the smaller head each time",
 "problem": ["Merge two sorted lists into one sorted list made of the original nodes. Return its head.",
             "Like merging two sorted piles of exam papers: always take the top sheet that comes first."],
 "bullets": ["0 ≤ lengths ≤ 50; both sorted ascending."],
 "example": "1 → 2 → 4  +  1 → 3 → 4\n→ 1 → 1 → 2 → 3 → 4 → 4\n\n[] + 0  → 0",
 "example_note": "When one list runs out, the rest of the other is already sorted: attach it whole.",
 "approaches": [
  {"title": "Collect, sort, rebuild", "time": "O((n + m) log(n + m))", "space": "O(n + m)",
   "intuition": "ignore that the inputs are sorted: dump all values, sort, build a new list.",
   "steps": ["values of both lists.", "sort, then build."],
   "note": "Wastes the sortedness and allocates new nodes.",
   "code": """func mergeTwoLists(_ list1: ListNode?,
                   _ list2: ListNode?) -> ListNode? {
    var vals: [Int] = []
    for list in [list1, list2] {
        var cur = list
        while let n = cur { vals.append(n.val); cur = n.next }
    }
    let dummy = ListNode(0)
    var tail = dummy
    for v in vals.sorted() { tail.next = ListNode(v); tail = tail.next! }
    return dummy.next
}"""},
  {"title": "Recursion: smaller head + merge of the rest", "time": "O(n + m)", "space": "O(n + m) stack",
   "intuition": "the smaller head comes first; its next is the merge of everything else.",
   "steps": ["Either empty → return the other.", "a.val ≤ b.val → a.next = merge(a.next, b); return a.", "Else the mirror."],
   "note": "Elegant; one stack frame per node.",
   "code": """func mergeTwoLists(_ list1: ListNode?,
                   _ list2: ListNode?) -> ListNode? {
    guard let a = list1 else { return list2 }
    guard let b = list2 else { return list1 }
    if a.val <= b.val {
        a.next = mergeTwoLists(a.next, b)
        return a
    }
    b.next = mergeTwoLists(a, b.next)
    return b
}"""},
  {"title": "Dummy + tail, iteratively", "time": "O(n + m)", "space": "O(1)",
   "intuition": "a dummy head and a tail pointer. Attach the smaller of the two current nodes, advance that list, repeat; then attach the leftover list.",
   "steps": ["While both exist: link the smaller, advance it and tail.", "tail.next = whichever is left."],
   "note": "<code>&lt;=</code> keeps equal values in their original order (stable).",
   "code": """func mergeTwoLists(_ list1: ListNode?,
                   _ list2: ListNode?) -> ListNode? {
    let dummy = ListNode(0)
    var tail = dummy, a = list1, b = list2
    while let x = a, let y = b {
        if x.val <= y.val { tail.next = x; a = x.next }
        else { tail.next = y; b = y.next }
        tail = tail.next!
    }
    tail.next = a ?? b  // the rest is already sorted
    return dummy.next
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 4</code> and <code>1 → 3 → 4</code> · approach 3",
  "headers": ["a", "b", "Take", "Merged"],
  "rows": [["1","1","a's 1","1"],["2","1","b's 1","1 1"],["2","3","2","1 1 2"],["4","3","3","1 1 2 3"],["4","4","a's 4","1 1 2 3 4"],["nil","4","rest","1 1 2 3 4 4 ✓"]],
  "hit": 5},
 "side": [["Sort", "O(N log N)", "O(N)", "Never needed"],
          ["Recursion", "O(N)", "O(N) stack", "Shortest code"],
          ["Iterative", "O(N)", "O(1)", "Default answer"]],
 "trigger": "Two sorted sequences into one → <b>merge with a dummy and a tail</b>; attach the leftover at the end.",
 "edges": "One or both empty · equal values · one list much longer.",
 "related": "#23 Merge k Sorted Lists · #88 Merge Sorted Array · #148 Sort List",
 "recall": "dummy, tail; link the smaller, advance; tail.next = a ?? b. O(n + m), O(1).",
}

INTERSECTION = {
 "id": "intersection-two-linked-lists", "lc": 160, "title": "Intersection of Two Linked Lists", "diff": "Easy",
 "tags": ["Two pointers", "Identity", "Switch heads"], "tech": "Walk A then B, and B then A",
 "problem": ["Two lists may merge into one shared tail. Return the first shared node (the same object, not just an equal value), or nil.",
             "Two people walking routes of different lengths that join: if each walks their own route and then the other's, they've both covered the same distance when they reach the junction."],
 "bullets": ["1 ≤ lengths ≤ 3 · 10⁴.", "No cycles; the lists must be unchanged.", "Follow-up: O(n + m) time, O(1) space."],
 "example": "A: 4 → 1 ↘\n          8 → 4 → 5\nB: 5 → 6 → 1 ↗\n→ node 8",
 "example_note": "A's 1 and B's 1 are different nodes with equal values; the answer is the shared node 8.",
 "approaches": [
  {"title": "Compare every pair of nodes", "time": "O(n · m)", "space": "O(1)",
   "intuition": "for each node of A, scan B for the very same object (<code>===</code>).",
   "steps": ["For a in A: for b in B: a === b → return a."],
   "note": "9 · 10⁸ checks at the limits.",
   "code": """func getIntersectionNode(_ headA: ListNode?,
                         _ headB: ListNode?) -> ListNode? {
    var a = headA
    while let x = a {
        var b = headB
        while let y = b {
            if x === y { return x }
            b = y.next
        }
        a = x.next
    }
    return nil
}"""},
  {"title": "Set of A's nodes", "time": "O(n + m)", "space": "O(n)",
   "intuition": "remember every node of A by identity; the first node of B that's in the set is the junction.",
   "steps": ["Insert ObjectIdentifier of each A node.", "Walk B; first hit → return."],
   "note": "Linear, but stores all of A.",
   "code": """func getIntersectionNode(_ headA: ListNode?,
                         _ headB: ListNode?) -> ListNode? {
    var seen = Set<ObjectIdentifier>(), cur = headA
    while let n = cur { seen.insert(ObjectIdentifier(n)); cur = n.next }
    cur = headB
    while let n = cur {
        if seen.contains(ObjectIdentifier(n)) { return n }
        cur = n.next
    }
    return nil
}"""},
  {"title": "Two pointers that switch lists", "time": "O(n + m)", "space": "O(1)",
   "intuition": "pointer a walks A then B; pointer b walks B then A. Both travel lenA + lenB, so they line up: they meet at the junction, or both reach nil together if there isn't one.",
   "steps": ["While a !== b: a = a == nil ? headB : a.next.", "Same for b with headA.", "Return a."],
   "note": "No length counting needed: switching heads cancels the difference.",
   "code": """func getIntersectionNode(_ headA: ListNode?,
                         _ headB: ListNode?) -> ListNode? {
    var a = headA, b = headB
    while a !== b {
        a = a == nil ? headB : a?.next
        b = b == nil ? headA : b?.next
    }
    return a  // junction, or nil after lenA + lenB steps
}"""},
 ],
 "dry": {"intro": "the example (A has 5 nodes, B has 6) · approach 3",
  "headers": ["Step", "a", "b"],
  "rows": [["0…4","4 1 8 4 5","5 6 1 8 4"],["5","nil → switch","5"],["6","5 (B's head)","nil → switch"],["7","6","4 (A's head)"],["8","1","1 (different nodes)"],["9","8","8 → same node ✓"]],
  "hit": 5, "mono": [1, 2]},
 "side": [["All pairs", "O(n · m)", "O(1)", "Tiny lists"],
          ["Set", "O(n + m)", "O(n)", "Simple linear"],
          ["Switch heads", "O(n + m)", "O(1)", "Default answer"]],
 "trigger": "Two lists of different lengths that may join → <b>walk A + B and B + A</b>: equal total distance.",
 "edges": "No intersection (both hit nil) · intersect at a head · equal lengths.",
 "related": "#141 Linked List Cycle · #1650 Lowest Common Ancestor of a Binary Tree III",
 "recall": "a = a == nil ? headB : a.next; b likewise with headA; loop until a === b.",
}

ADD_TWO = {
 "id": "add-two-numbers", "lc": 2, "title": "Add Two Numbers", "diff": "Medium",
 "tags": ["Linked list", "Carry", "Dummy node"], "tech": "Column addition with a carry",
 "problem": ["Two non-negative numbers are stored as lists of digits in <b>reverse order</b> (ones digit first). Return their sum in the same form.",
             "Reverse order is a gift: it's exactly the order you add on paper, right to left, carrying as you go."],
 "bullets": ["1 ≤ lengths ≤ 100: far too big for Int.", "No leading zeros except the number 0."],
 "example": "2 → 4 → 3  +  5 → 6 → 4\n(342 + 465 = 807)\n→ 7 → 0 → 8\n\n9 → 9 → 9 + 9 → 9\n→ 8 → 9 → 0 → 1",
 "example_note": "A final carry adds one more digit.",
 "approaches": [
  {"title": "Digits into arrays, add, rebuild", "time": "O(n + m)", "space": "O(n + m)",
   "intuition": "copy the digits out, add them column by column in an array, then turn the result into a list.",
   "steps": ["Read both digit arrays.", "Add with a carry into an array.", "Build the list."],
   "note": "Converting to Int would overflow at 19 digits, so arrays it is; but the copy isn't needed.",
   "code": """func addTwoNumbers(_ l1: ListNode?, _ l2: ListNode?) -> ListNode? {
    func digits(_ l: ListNode?) -> [Int] {
        var d: [Int] = [], c = l
        while let n = c { d.append(n.val); c = n.next }
        return d
    }
    let a = digits(l1), b = digits(l2)
    var sum: [Int] = [], carry = 0
    for i in 0..<max(a.count, b.count) {
        let s = (i < a.count ? a[i] : 0) + (i < b.count ? b[i] : 0) + carry
        sum.append(s % 10); carry = s / 10
    }
    if carry > 0 { sum.append(carry) }
    let dummy = ListNode(0)
    var tail = dummy
    for d in sum { tail.next = ListNode(d); tail = tail.next! }
    return dummy.next
}"""},
  {"title": "Walk both lists with a carry", "time": "O(max(n, m))", "space": "O(1) extra",
   "intuition": "read one digit from each list (0 once a list ends), add the carry, write sum % 10, keep sum / 10. Continue while either list or the carry remains.",
   "steps": ["sum = a + b + carry.", "Append sum % 10; carry = sum / 10.", "Loop condition includes carry &gt; 0."],
   "note": "Putting carry in the loop condition handles the extra final digit with no special case.",
   "code": """func addTwoNumbers(_ l1: ListNode?, _ l2: ListNode?) -> ListNode? {
    let dummy = ListNode(0)
    var tail = dummy, a = l1, b = l2, carry = 0
    while a != nil || b != nil || carry > 0 {
        let sum = (a?.val ?? 0) + (b?.val ?? 0) + carry
        carry = sum / 10
        tail.next = ListNode(sum % 10)
        tail = tail.next!
        a = a?.next; b = b?.next
    }
    return dummy.next
}"""},
 ],
 "dry": {"intro": "<code>2 → 4 → 3</code> + <code>5 → 6 → 4</code> · approach 2",
  "headers": ["a", "b", "carry in", "sum", "Digit", "carry out"],
  "rows": [["2","5","0","7","7","0"],["4","6","0","10","0","1"],["3","4","1","8","8","0 → 7 → 0 → 8 ✓"]],
  "hit": 2},
 "side": [["Arrays", "O(n + m)", "O(n + m)", "Extra copies"],
          ["Walk + carry", "O(max)", "O(1) extra", "Default answer"]],
 "trigger": "Numbers as digit lists, ones first → <b>column addition</b> with a carry; loop while a, b or carry remain.",
 "edges": "Different lengths · final carry · 0 + 0.",
 "related": "#445 Add Two Numbers II · #67 Add Binary · #415 Add Strings",
 "recall": "sum = a + b + carry; digit = sum % 10; carry = sum / 10; while a || b || carry.",
}

ADD_TWO_II = {
 "id": "add-two-numbers-ii", "lc": 445, "title": "Add Two Numbers II", "diff": "Medium",
 "tags": ["Linked list", "Stack", "Prepend"], "tech": "Stacks give digits right to left",
 "problem": ["Same as Add Two Numbers, but the digits are stored <b>most significant first</b>. Return the sum in the same order.",
             "You must add from the ones digit, which is at the end. A stack (or reversing the lists) gives you the digits from the right."],
 "bullets": ["1 ≤ lengths ≤ 100.", "Follow-up: don't modify the input lists."],
 "example": "7 → 2 → 4 → 3  +  5 → 6 → 4\n(7243 + 564 = 7807)\n→ 7 → 8 → 0 → 7",
 "example_note": "The result is built from the back, so each new digit is prepended.",
 "approaches": [
  {"title": "Reverse both, add, prepend", "time": "O(n + m)", "space": "O(1) extra",
   "intuition": "reverse both lists so they're ones-first, then add as in #2. Prepending each digit builds the answer most-significant-first directly.",
   "steps": ["reverse(l1), reverse(l2).", "Add with a carry.", "result = ListNode(digit, result)."],
   "note": "Changes the input lists, which the follow-up forbids.",
   "code": """func addTwoNumbers(_ l1: ListNode?, _ l2: ListNode?) -> ListNode? {
    func reverse(_ head: ListNode?) -> ListNode? {
        var prev: ListNode? = nil, cur = head
        while let n = cur { cur = n.next; n.next = prev; prev = n }
        return prev
    }
    var a = reverse(l1), b = reverse(l2)
    var result: ListNode? = nil, carry = 0
    while a != nil || b != nil || carry > 0 {
        let sum = (a?.val ?? 0) + (b?.val ?? 0) + carry
        carry = sum / 10
        result = ListNode(sum % 10, result)  // prepend
        a = a?.next; b = b?.next
    }
    return result
}"""},
  {"title": "Two stacks, prepend each digit", "time": "O(n + m)", "space": "O(n + m)",
   "intuition": "push each list's digits; popping gives them ones-first without touching the lists.",
   "steps": ["Push digits of l1 and l2.", "Pop, add with a carry.", "Prepend each digit."],
   "note": "Meets the follow-up; uses O(n + m) for the stacks.",
   "code": """func addTwoNumbers(_ l1: ListNode?, _ l2: ListNode?) -> ListNode? {
    var s1: [Int] = [], s2: [Int] = [], cur = l1
    while let n = cur { s1.append(n.val); cur = n.next }
    cur = l2
    while let n = cur { s2.append(n.val); cur = n.next }
    var head: ListNode? = nil, carry = 0
    while !s1.isEmpty || !s2.isEmpty || carry > 0 {
        let sum = (s1.popLast() ?? 0) + (s2.popLast() ?? 0) + carry
        carry = sum / 10
        head = ListNode(sum % 10, head)  // prepend
    }
    return head
}"""},
 ],
 "dry": {"intro": "7243 + 564 · approach 2",
  "headers": ["Pop", "carry in", "sum", "List"],
  "rows": [["3 + 4","0","7","7"],["4 + 6","0","10","0 → 7"],["2 + 5","1","8","8 → 0 → 7"],["7 + 0","0","7","7 → 8 → 0 → 7 ✓"]],
  "hit": 3},
 "side": [["Reverse inputs", "O(n + m)", "O(1) extra", "Inputs may change"],
          ["Two stacks", "O(n + m)", "O(n + m)", "Follow-up answer"]],
 "trigger": "Need a list from the back without changing it → <b>push onto a stack</b>; build the answer by <b>prepending</b>.",
 "edges": "Different lengths · final carry · single digits.",
 "related": "#2 Add Two Numbers · #369 Plus One Linked List · #206 Reverse Linked List",
 "recall": "Push both lists; pop, add with carry, head = ListNode(sum % 10, head).",
}

MIDDLE = {
 "id": "middle-of-linked-list", "lc": 876, "title": "Middle of the Linked List", "diff": "Easy",
 "tags": ["Fast & slow", "Two pointers"], "tech": "Fast moves 2, slow moves 1",
 "problem": ["Return the middle node; with two middles, return the second one.",
             "Two runners on a track, one twice as fast: when the fast one finishes, the slow one is halfway."],
 "bullets": ["1 ≤ n ≤ 100."],
 "example": "1 → 2 → 3 → 4 → 5      → node 3\n1 → 2 → 3 → 4 → 5 → 6  → node 4",
 "example_note": "Even length → the second of the two middles.",
 "approaches": [
  {"title": "Array of nodes", "time": "O(n)", "space": "O(n)",
   "intuition": "store every node, return nodes[count / 2].",
   "steps": ["Append each node.", "Return nodes[count / 2]."],
   "note": "Random access for the price of an array.",
   "code": """func middleNode(_ head: ListNode?) -> ListNode? {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    return nodes[nodes.count / 2]
}"""},
  {"title": "Count, then walk half", "time": "O(n)", "space": "O(1)",
   "intuition": "one pass to count n, a second to walk n / 2 steps.",
   "steps": ["n = length.", "Walk n / 2 steps from head."],
   "note": "Two passes, no memory.",
   "code": """func middleNode(_ head: ListNode?) -> ListNode? {
    var n = 0, cur = head
    while let node = cur { n += 1; cur = node.next }
    cur = head
    for _ in 0..<(n / 2) { cur = cur?.next }
    return cur
}"""},
  {"title": "Slow and fast pointers", "time": "O(n)", "space": "O(1)",
   "intuition": "fast moves two steps for every one of slow's. When fast can't move two more, slow is at the middle.",
   "steps": ["While fast and fast.next exist: slow += 1, fast += 2.", "Return slow."],
   "note": "One pass; the same loop shape finds cycles and splits lists in half.",
   "code": """func middleNode(_ head: ListNode?) -> ListNode? {
    var slow = head, fast = head
    while fast?.next != nil {
        slow = slow?.next
        fast = fast?.next?.next
    }
    return slow
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3 → 4 → 5 → 6</code> · approach 3",
  "headers": ["Step", "slow", "fast"],
  "rows": [["0","1","1"],["1","2","3"],["2","3","5"],["3","4","nil → stop, return 4 ✓"]],
  "hit": 3},
 "side": [["Array", "O(n)", "O(n)", "Random access"],
          ["Count + walk", "O(n)", "O(1)", "Two passes"],
          ["Slow / fast", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Middle of a list, half of a list, or a cycle → <b>slow 1 step, fast 2 steps</b>.",
 "edges": "One node · two nodes (returns the second) · odd vs even.",
 "related": "#2095 Delete the Middle Node · #234 Palindrome Linked List · #143 Reorder List",
 "recall": "while fast?.next != nil { slow = slow.next; fast = fast.next.next }; return slow.",
}

HAPPY = {
 "id": "happy-number", "lc": 202, "title": "Happy Number", "diff": "Easy",
 "tags": ["Cycle detection", "Floyd", "Math"], "tech": "Numbers form an implicit linked list",
 "problem": ["Replace n by the sum of the squares of its digits, repeatedly. n is happy if this reaches 1; otherwise it loops forever. Return whether n is happy.",
             "Each number points to exactly one next number, like a linked list. Either the chain reaches 1 or it enters a cycle, so this is cycle detection."],
 "bullets": ["1 ≤ n ≤ 2³¹ − 1.", "Values quickly drop below a few hundred, so the chain is short."],
 "example": "19 → 82 → 68 → 100 → 1  → true\n 2 → 4 → 16 → 37 → 58 → 89\n   → 145 → 42 → 20 → 4 …  → false",
 "example_note": "Every unhappy number falls into the same cycle through 4.",
 "approaches": [
  {"title": "Set of seen numbers", "time": "O(log n) per step", "space": "O(steps)",
   "intuition": "keep stepping; if a number repeats, you're in a cycle that doesn't contain 1.",
   "steps": ["While n ≠ 1 and n is new: remember it, step.", "Return n == 1."],
   "note": "The chain is short, so the set stays small.",
   "code": """func isHappy(_ n: Int) -> Bool {
    func next(_ x: Int) -> Int {
        var x = x, s = 0
        while x > 0 { let d = x % 10; s += d * d; x /= 10 }
        return s
    }
    var n = n, seen = Set<Int>()
    while n != 1 && seen.insert(n).inserted { n = next(n) }
    return n == 1
}"""},
  {"title": "Floyd's slow and fast", "time": "O(log n) per step", "space": "O(1)",
   "intuition": "treat next() as a .next pointer. slow takes one step, fast two. If there's a cycle they meet; if the chain reaches 1, fast gets there first (1 maps to itself).",
   "steps": ["slow = n, fast = next(n).", "While fast ≠ 1 and slow ≠ fast: step both.", "Return fast == 1."],
   "note": "Same answer with no memory: the classic cycle trick on an implicit list.",
   "code": """func isHappy(_ n: Int) -> Bool {
    func next(_ x: Int) -> Int {
        var x = x, s = 0
        while x > 0 { let d = x % 10; s += d * d; x /= 10 }
        return s
    }
    var slow = n, fast = next(n)
    while fast != 1 && slow != fast {
        slow = next(slow)
        fast = next(next(fast))
    }
    return fast == 1
}""",
   "why": "<b>Why it can't grow forever:</b> a number with d digits maps to at most 81·d, which is smaller once d ≥ 4. So the chain stays bounded and must either reach 1 or repeat."},
 ],
 "dry": {"intro": "n = 19 · approach 2",
  "headers": ["Step", "slow", "fast"],
  "rows": [["Start","19","82"],["1","82","100 (68 → 100)"],["2","68","1 (1 → 1) → stop ✓"]],
  "hit": 2},
 "side": [["Set", "O(steps)", "O(steps)", "Most direct"],
          ["Floyd", "O(steps)", "O(1)", "Default answer"]],
 "trigger": "A function applied repeatedly that must end or loop → it's an <b>implicit linked list</b>: use a Set or Floyd.",
 "edges": "n = 1 · n = 7 (happy) · large n shrinks fast.",
 "related": "#141 Linked List Cycle · #142 Linked List Cycle II · #287 Find the Duplicate Number",
 "recall": "slow = next(slow), fast = next(next(fast)) until fast == 1 or they meet; happy iff fast == 1.",
}

CYCLE_II = {
 "id": "linked-list-cycle-ii", "lc": 142, "title": "Linked List Cycle II", "diff": "Medium",
 "tags": ["Fast & slow", "Floyd", "Cycle entry"], "tech": "Meet, then restart one pointer at head",
 "problem": ["Return the node where the cycle begins, or nil if there's no cycle. Don't modify the list.",
             "Two runners on a track shaped like the letter 6: after they meet on the loop, one restarts from the start line and both walk at the same speed; they meet again exactly where the loop begins."],
 "bullets": ["0 ≤ n ≤ 10⁴.", "Follow-up: O(1) memory."],
 "example": "3 → 2 → 0 → -4\n    ↑         ↓\n    ← ← ← ← ← ←\n→ node 2\n\n1 → 2, tail → 1  → node 1",
 "example_note": "The answer is the node object, not its index or value.",
 "approaches": [
  {"title": "Set of visited nodes", "time": "O(n)", "space": "O(n)",
   "intuition": "the first node you see twice is where the cycle starts.",
   "steps": ["Walk; insert each node's ObjectIdentifier.", "Already there → return it."],
   "note": "Simple, but uses O(n) memory.",
   "code": """func detectCycle(_ head: ListNode?) -> ListNode? {
    var seen = Set<ObjectIdentifier>(), cur = head
    while let n = cur {
        if !seen.insert(ObjectIdentifier(n)).inserted { return n }
        cur = n.next
    }
    return nil
}"""},
  {"title": "Floyd: meet, then walk from head", "time": "O(n)", "space": "O(1)",
   "intuition": "slow and fast meet inside the cycle if there is one. Then move one pointer back to head and step both by one: they meet at the cycle's entry.",
   "steps": ["slow += 1, fast += 2 until they meet (or fast ends: no cycle).", "p = head; step p and slow together until p === slow.", "Return p."],
   "note": "Compare with <code>===</code>: equal values are not the same node.",
   "code": """func detectCycle(_ head: ListNode?) -> ListNode? {
    var slow = head, fast = head
    while fast != nil && fast?.next != nil {
        slow = slow?.next
        fast = fast?.next?.next
        if slow === fast {  // met inside the cycle
            var p = head
            while p !== slow { p = p?.next; slow = slow?.next }
            return p  // the cycle's entry
        }
    }
    return nil
}""",
   "why": "<b>Why it works:</b> let a = distance head → entry, b = entry → meeting point, c = cycle length. Fast went twice as far: 2(a + b) = a + b + k·c, so a = k·c − b. Walking a more steps from the meeting point lands on the entry, which is also a steps from head."},
 ],
 "dry": {"intro": "<code>3 → 2 → 0 → −4 → (2)</code> · approach 2",
  "headers": ["Phase", "slow", "fast"],
  "rows": [["Step 1","2","0"],["Step 2","0","2"],["Step 3","−4","−4 → met"],["Reset","p = 3, slow = −4",""],["Walk","p = 2, slow = 2","→ entry is node 2 ✓"]],
  "hit": 4, "mono": [1, 2]},
 "side": [["Visited set", "O(n)", "O(n)", "Easiest"],
          ["Floyd", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Find where a cycle <b>begins</b> → Floyd's meeting point, then one pointer from head at equal speed.",
 "edges": "No cycle · cycle at the head · single node pointing to itself · empty.",
 "related": "#141 Linked List Cycle · #287 Find the Duplicate Number · #202 Happy Number",
 "recall": "Meet with slow / fast; p = head; step p and slow by one until equal; that's the entry.",
}

DEL_MIDDLE = {
 "id": "delete-middle-node", "lc": 2095, "title": "Delete the Middle Node of a Linked List", "diff": "Medium",
 "tags": ["Fast & slow", "Node before"], "tech": "Fast starts two ahead",
 "problem": ["Delete the middle node, at index ⌊n / 2⌋ (0-based), and return the head.",
             "To delete a node you need the one before it, so slow should stop one step earlier than in Middle of the Linked List."],
 "bullets": ["1 ≤ n ≤ 10⁵.", "n = 1 → return nil."],
 "example": "1 → 3 → 4 → 7 → 1 → 2 → 6\n→ 1 → 3 → 4 → 1 → 2 → 6\n\n2 → 1 → 2\n1 → nil",
 "example_note": "n = 7: index 3 (the 7) goes. n = 2: index 1 goes.",
 "approaches": [
  {"title": "Count, then walk to the node before", "time": "O(n)", "space": "O(1)",
   "intuition": "count n, walk ⌊n / 2⌋ − 1 steps, unlink the next node.",
   "steps": ["n == 1 → nil.", "Walk n / 2 − 1 steps.", "prev.next = prev.next.next."],
   "note": "Two passes.",
   "code": """func deleteMiddle(_ head: ListNode?) -> ListNode? {
    var n = 0, cur = head
    while let node = cur { n += 1; cur = node.next }
    if n == 1 { return nil }
    var prev = head!
    for _ in 0..<(n / 2 - 1) { prev = prev.next! }
    prev.next = prev.next?.next
    return head
}"""},
  {"title": "Slow / fast with fast two ahead", "time": "O(n)", "space": "O(1)",
   "intuition": "starting fast two nodes ahead makes slow stop on the node before the middle.",
   "steps": ["slow = head, fast = head.next.next.", "While fast and fast.next: slow += 1, fast += 2.", "slow.next = slow.next.next."],
   "note": "One pass.",
   "code": """func deleteMiddle(_ head: ListNode?) -> ListNode? {
    guard let head = head, head.next != nil else { return nil }
    var slow = head, fast = head.next?.next
    while let f = fast, let fn = f.next {
        slow = slow.next!
        fast = fn.next
    }
    slow.next = slow.next?.next  // slow is just before the middle
    return head
}"""},
 ],
 "dry": {"intro": "<code>1 → 3 → 4 → 7 → 1 → 2 → 6</code> · approach 2",
  "headers": ["Step", "slow", "fast"],
  "rows": [["Start","1","4"],["1","3","1"],["2","4","6 (no next) → stop"],["Delete","4.next = 1","→ 1 3 4 1 2 6 ✓"]],
  "hit": 3},
 "side": [["Count + walk", "O(n)", "O(1)", "Two passes"],
          ["Fast two ahead", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Need the node <b>before</b> the middle → give fast a head start of two.",
 "edges": "n = 1 → nil · n = 2 → delete the second · n = 3.",
 "related": "#876 Middle of the Linked List · #19 Remove Nth Node From End of List",
 "recall": "slow = head, fast = head.next.next; move while fast?.next exists; slow.next = slow.next.next.",
}

REMOVE_NTH = {
 "id": "remove-nth-from-end", "lc": 19, "title": "Remove Nth Node From End of List", "diff": "Medium",
 "tags": ["Two pointers", "Gap", "Dummy node"], "tech": "Lead n + 1 ahead of lag",
 "problem": ["Remove the n-th node from the end and return the head.",
             "Hold a stick of fixed length: when its front end hits the end of the list, its back end is exactly where you need it."],
 "bullets": ["1 ≤ size ≤ 30; 1 ≤ n ≤ size.", "Follow-up: one pass."],
 "example": "1 → 2 → 3 → 4 → 5, n = 2\n→ 1 → 2 → 3 → 5\n\n1, n = 1 → []\n1 → 2, n = 1 → 1",
 "example_note": "n = size removes the head, which is why a dummy helps.",
 "approaches": [
  {"title": "Count, then remove index L − n", "time": "O(L)", "space": "O(1)",
   "intuition": "the n-th from the end is the (L − n)-th from the start (0-based). Walk to the node before it.",
   "steps": ["L = length.", "From a dummy, walk L − n steps.", "Unlink the next node."],
   "note": "Two passes; the dummy covers removing the head.",
   "code": """func removeNthFromEnd(_ head: ListNode?, _ n: Int) -> ListNode? {
    var length = 0, cur = head
    while let node = cur { length += 1; cur = node.next }
    let dummy = ListNode(0, head)
    var prev = dummy
    for _ in 0..<(length - n) { prev = prev.next! }
    prev.next = prev.next?.next
    return dummy.next
}"""},
  {"title": "Two pointers with a gap of n + 1", "time": "O(L)", "space": "O(1)",
   "intuition": "move lead n + 1 steps from the dummy, then move lead and lag together. When lead falls off the end, lag is the node before the target.",
   "steps": ["lead, lag = dummy.", "lead moves n + 1 steps.", "Move both until lead == nil.", "lag.next = lag.next.next."],
   "note": "One pass. The gap is n + 1 (not n) so lag stops <i>before</i> the target.",
   "code": """func removeNthFromEnd(_ head: ListNode?, _ n: Int) -> ListNode? {
    let dummy = ListNode(0, head)
    var lead: ListNode? = dummy, lag = dummy
    for _ in 0...n { lead = lead?.next }  // gap of n + 1
    while lead != nil {
        lead = lead?.next
        lag = lag.next!
    }
    lag.next = lag.next?.next
    return dummy.next
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3 → 4 → 5</code>, n = 2 · approach 2",
  "headers": ["Phase", "lag", "lead"],
  "rows": [["After n + 1 steps","dummy","3"],["Move","1","4"],["Move","2","5"],["Move","3","nil → stop"],["Remove","3.next = 5","→ 1 2 3 5 ✓"]],
  "hit": 4},
 "side": [["Count first", "O(L)", "O(1)", "Two passes"],
          ["Gap pointers", "O(L)", "O(1)", "One-pass follow-up"]],
 "trigger": "\"k-th from the end\" in one pass → <b>two pointers a fixed gap apart</b>.",
 "edges": "Remove the head (n = size) · single node · n = 1 (the tail).",
 "related": "#876 Middle of the Linked List · #61 Rotate List · #1721 Swapping Nodes in a Linked List",
 "recall": "dummy; lead moves n + 1; move both until lead is nil; lag.next = lag.next.next.",
}

REVERSE = {
 "id": "reverse-linked-list", "lc": 206, "title": "Reverse Linked List", "diff": "Easy",
 "tags": ["Reversal", "Three pointers", "Recursion"], "tech": "prev ← cur, then step",
 "problem": ["Reverse a singly linked list and return the new head.",
             "Turn every arrow around. You must remember the next node before you flip the arrow, or you lose the rest of the list."],
 "bullets": ["0 ≤ n ≤ 5000.", "Follow-up: iteratively and recursively."],
 "example": "1 → 2 → 3 → 4 → 5  → 5 → 4 → 3 → 2 → 1\n1 → 2              → 2 → 1\n[]                 → []",
 "example_note": "The old head becomes the tail and must point to nil.",
 "approaches": [
  {"title": "Stack the values, write them back", "time": "O(n)", "space": "O(n)",
   "intuition": "read the values, then overwrite the nodes in reverse order.",
   "steps": ["vals = all values.", "Walk again, writing vals.popLast()."],
   "note": "Changes values rather than links, which interviews usually don't accept.",
   "code": """func reverseList(_ head: ListNode?) -> ListNode? {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    cur = head
    while let n = cur { n.val = vals.removeLast(); cur = n.next }
    return head
}"""},
  {"title": "Recursion: reverse the rest, hook this node on the end", "time": "O(n)", "space": "O(n) stack",
   "intuition": "reverse everything after head; the old head.next is now the tail of that reversed part, so point it back at head.",
   "steps": ["0 or 1 node → return head.", "newHead = reverse(head.next).", "head.next.next = head; head.next = nil."],
   "note": "5000 frames is fine here, but deep lists can overflow the stack.",
   "code": """func reverseList(_ head: ListNode?) -> ListNode? {
    guard let head = head, let next = head.next else { return head }
    let newHead = reverseList(next)
    next.next = head  // next is the tail of the reversed rest
    head.next = nil
    return newHead
}"""},
  {"title": "Iterative: prev, cur, next", "time": "O(n)", "space": "O(1)",
   "intuition": "walk once. Save cur.next, point cur back at prev, then move prev and cur forward.",
   "steps": ["next = cur.next.", "cur.next = prev.", "prev = cur; cur = next.", "Return prev."],
   "note": "The building block of every in-place reversal problem.",
   "code": """func reverseList(_ head: ListNode?) -> ListNode? {
    var prev: ListNode? = nil, cur = head
    while let node = cur {
        cur = node.next  // save the rest first
        node.next = prev  // flip the arrow
        prev = node
    }
    return prev
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3</code> · approach 3",
  "headers": ["node", "Flip", "prev (reversed part)", "cur (rest)"],
  "rows": [["1","1 → nil","1","2 → 3"],["2","2 → 1","2 → 1","3"],["3","3 → 2","3 → 2 → 1","nil → return prev ✓"]],
  "hit": 2},
 "side": [["Swap values", "O(n)", "O(n)", "Not a real reversal"],
          ["Recursion", "O(n)", "O(n) stack", "Follow-up"],
          ["Iterative", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Reverse links in place → <b>save next, flip, advance</b>.",
 "edges": "Empty · one node · two nodes.",
 "related": "#92 Reverse Linked List II · #25 Reverse Nodes in k-Group · #234 Palindrome Linked List",
 "recall": "while let n = cur { cur = n.next; n.next = prev; prev = n }; return prev.",
}

PALINDROME = {
 "id": "palindrome-linked-list", "lc": 234, "title": "Palindrome Linked List", "diff": "Easy",
 "tags": ["Fast & slow", "Reversal", "Two pointers"], "tech": "Reverse the second half, compare",
 "problem": ["Return whether the list's values read the same forwards and backwards.",
             "You can't walk a singly linked list backwards, so make the second half walk backwards: find the middle, reverse from there, and compare the two halves."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ values ≤ 9.", "Follow-up: O(n) time, O(1) space."],
 "example": "1 → 2 → 2 → 1  → true\n1 → 2 → 3 → 2 → 1  → true\n1 → 2  → false",
 "example_note": "With odd length, the middle value is compared with nothing that matters.",
 "approaches": [
  {"title": "Copy into an array, two pointers", "time": "O(n)", "space": "O(n)",
   "intuition": "an array can be read from both ends.",
   "steps": ["vals = all values.", "Compare vals[i] with vals[n − 1 − i]."],
   "note": "Simple; O(n) extra.",
   "code": """func isPalindrome(_ head: ListNode?) -> Bool {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    return vals.elementsEqual(vals.reversed())
}"""},
  {"title": "Middle, reverse the second half, compare", "time": "O(n)", "space": "O(1)",
   "intuition": "slow / fast finds the middle; reverse from slow; walk from the head and from the reversed half's head together.",
   "steps": ["slow = middle (second middle if even).", "Reverse the list from slow.", "Compare while the reversed half lasts."],
   "note": "The first half still points into the middle node, so its walk ends there by itself.",
   "code": """func isPalindrome(_ head: ListNode?) -> Bool {
    var slow = head, fast = head
    while fast?.next != nil {
        slow = slow?.next
        fast = fast?.next?.next
    }
    var prev: ListNode? = nil, cur = slow  // reverse from middle
    while let n = cur { cur = n.next; n.next = prev; prev = n }
    var left = head, right = prev
    while let r = right {
        if left!.val != r.val { return false }
        left = left?.next
        right = r.next
    }
    return true
}""",
   "why": "<b>Be polite:</b> the list is left changed. In real code, reverse the second half back before returning."},
 ],
 "dry": {"intro": "<code>1 → 2 → 2 → 1</code> · approach 2",
  "headers": ["Step", "State"],
  "rows": [["Middle","slow = second 2"],["Reverse from slow","right half: 1 → 2"],["Compare","1 = 1, 2 = 2"],["Right half ends","→ true ✓"]],
  "hit": 3, "mono": [1]},
 "side": [["Array", "O(n)", "O(n)", "Simplest"],
          ["Reverse half", "O(n)", "O(1)", "Follow-up answer"]],
 "trigger": "Compare a list with itself backwards in O(1) space → <b>middle + reverse the second half</b>.",
 "edges": "One node (true) · two nodes · odd vs even length.",
 "related": "#206 Reverse Linked List · #876 Middle of the Linked List · #125 Valid Palindrome",
 "recall": "slow / fast to the middle; reverse from slow; compare head-side and reversed side while the reversed side lasts.",
}

REVERSE_II = {
 "id": "reverse-linked-list-ii", "lc": 92, "title": "Reverse Linked List II", "diff": "Medium",
 "tags": ["Reversal", "Dummy node", "Head insertion"], "tech": "Move first.next to the front, again and again",
 "problem": ["Reverse only the nodes from position left to position right (1-based, inclusive) and return the head.",
             "Like reversing one carriage section of a train while it's still coupled at both ends."],
 "bullets": ["1 ≤ n ≤ 500; 1 ≤ left ≤ right ≤ n.", "Follow-up: one pass."],
 "example": "1 → 2 → 3 → 4 → 5, left = 2, right = 4\n→ 1 → 4 → 3 → 2 → 5\n\n5, left = 1, right = 1 → 5",
 "example_note": "left = 1 changes the head, so start from a dummy.",
 "approaches": [
  {"title": "Swap values inside the range", "time": "O(n)", "space": "O(n)",
   "intuition": "put the nodes in an array and swap values from both ends of the range inward.",
   "steps": ["nodes = all nodes.", "i = left − 1, j = right − 1; swap values while i &lt; j."],
   "note": "Accepted by LeetCode, but it moves values, not nodes.",
   "code": """func reverseBetween(_ head: ListNode?, _ left: Int,
                    _ right: Int) -> ListNode? {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    var i = left - 1, j = right - 1
    while i < j {
        (nodes[i].val, nodes[j].val) = (nodes[j].val, nodes[i].val)
        i += 1; j -= 1
    }
    return head
}"""},
  {"title": "One pass: insert each next node at the front", "time": "O(n)", "space": "O(1)",
   "intuition": "before = the node at left − 1; first = the node at left (it will end up last in the range). Repeat right − left times: take the node after first and move it to just after before.",
   "steps": ["Walk before to position left − 1 (from a dummy).", "first = before.next.", "moved = first.next; first.next = moved.next; moved.next = before.next; before.next = moved."],
   "note": "first never moves: it slides to the end of the range as others jump in front of it.",
   "code": """func reverseBetween(_ head: ListNode?, _ left: Int,
                    _ right: Int) -> ListNode? {
    let dummy = ListNode(0, head)
    var before = dummy
    for _ in 1..<left { before = before.next! }
    let first = before.next!  // ends up last in the range
    for _ in 0..<(right - left) {
        let moved = first.next!  // move it to the front
        first.next = moved.next
        moved.next = before.next
        before.next = moved
    }
    return dummy.next
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3 → 4 → 5</code>, left = 2, right = 4 · approach 2",
  "headers": ["Round", "moved", "List"],
  "rows": [["Start","","1 → [2 → 3 → 4] → 5"],["1","3","1 → 3 → 2 → 4 → 5"],["2","4","1 → 4 → 3 → 2 → 5 ✓"]],
  "hit": 2},
 "side": [["Swap values", "O(n)", "O(n)", "Values only"],
          ["Head insertion", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Reverse a <b>sub-range</b> in place → dummy, stop before the range, then <b>move first.next to the front</b> right − left times.",
 "edges": "left == right · left = 1 (head changes) · right = n.",
 "related": "#206 Reverse Linked List · #25 Reverse Nodes in k-Group · #1669 Merge In Between Linked Lists",
 "recall": "before = node left − 1; first = before.next; repeat: m = first.next; first.next = m.next; m.next = before.next; before.next = m.",
}

REORDER = {
 "id": "reorder-list", "lc": 143, "title": "Reorder List", "diff": "Medium",
 "tags": ["Fast & slow", "Reversal", "Weave"], "tech": "Split, reverse back half, weave",
 "problem": ["Reorder L0 → L1 → … → Ln into L0 → Ln → L1 → Ln−1 → L2 → … in place, changing links only.",
             "Like shuffling a deck by taking one card from the top, then one from the bottom, alternately."],
 "bullets": ["1 ≤ n ≤ 5 · 10⁴.", "Return nothing: modify the list."],
 "example": "1 → 2 → 3 → 4      → 1 → 4 → 2 → 3\n1 → 2 → 3 → 4 → 5  → 1 → 5 → 2 → 4 → 3",
 "example_note": "Three classic steps in one problem: find the middle, reverse, merge.",
 "approaches": [
  {"title": "Array of nodes, two pointers", "time": "O(n)", "space": "O(n)",
   "intuition": "with random access, link nodes[i] → nodes[j] → nodes[i + 1] … moving inward.",
   "steps": ["nodes = all nodes; i = 0, j = n − 1.", "nodes[i].next = nodes[j]; i += 1; stop if i == j.", "nodes[j].next = nodes[i]; j −= 1.", "nodes[i].next = nil."],
   "note": "Easy to reason about; O(n) references.",
   "code": """func reorderList(_ head: ListNode?) {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    var i = 0, j = nodes.count - 1
    while i < j {
        nodes[i].next = nodes[j]; i += 1
        if i == j { break }
        nodes[j].next = nodes[i]; j -= 1
    }
    nodes[i].next = nil  // new tail
}"""},
  {"title": "Middle, reverse, weave", "time": "O(n)", "space": "O(1)",
   "intuition": "split at the middle, reverse the second half so its last node comes first, then weave the two halves one node at a time.",
   "steps": ["slow / fast: slow = end of the first half.", "second = slow.next; slow.next = nil; reverse second.", "Weave: a → b → a.next …"],
   "note": "The first half is the same length as the second or one longer, so weaving ends cleanly.",
   "code": """func reorderList(_ head: ListNode?) {
    guard let head = head else { return }
    var slow = head, fast = head
    while let f = fast.next?.next { slow = slow.next!; fast = f }
    var second = slow.next  // split after the middle
    slow.next = nil
    var prev: ListNode? = nil  // reverse the second half
    while let n = second { second = n.next; n.next = prev; prev = n }
    var a: ListNode? = head, b = prev  // weave
    while let x = a, let y = b {
        let nextA = x.next, nextB = y.next
        x.next = y; y.next = nextA
        a = nextA; b = nextB
    }
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3 → 4 → 5</code> · approach 2",
  "headers": ["Step", "Result"],
  "rows": [["Split","1 → 2 → 3 and 4 → 5"],["Reverse","5 → 4"],["Weave 1, 5","1 → 5 → 2 …"],["Weave 2, 4","1 → 5 → 2 → 4 → 3 ✓"]],
  "hit": 3, "mono": [1]},
 "side": [["Array", "O(n)", "O(n)", "Easiest"],
          ["Split + reverse + weave", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Alternate from both ends of a list → <b>middle, reverse the back half, merge</b>.",
 "edges": "1 or 2 nodes · odd vs even length.",
 "related": "#876 Middle of the Linked List · #206 Reverse Linked List · #21 Merge Two Sorted Lists",
 "recall": "slow to the first half's end; cut; reverse second; weave x → y → x.next.",
}

REVERSE_K = {
 "id": "reverse-nodes-k-group", "lc": 25, "title": "Reverse Nodes in k-Group", "diff": "Hard",
 "tags": ["Reversal", "Dummy node", "Groups"], "tech": "Check k nodes exist, reverse, reconnect",
 "problem": ["Reverse the nodes k at a time. A last group shorter than k stays as it is. Change links, not values.",
             "Reverse Linked List, applied group by group: the hard part is reconnecting each reversed group to the one before and after it."],
 "bullets": ["1 ≤ k ≤ n ≤ 5000.", "Follow-up: O(1) extra memory."],
 "example": "1 → 2 → 3 → 4 → 5, k = 2\n→ 2 → 1 → 4 → 3 → 5\n\nk = 3 → 3 → 2 → 1 → 4 → 5",
 "example_note": "With k = 3, the leftover 4 → 5 is too short and stays.",
 "approaches": [
  {"title": "Values in an array, reverse each full chunk", "time": "O(n)", "space": "O(n)",
   "intuition": "copy values, reverse every complete block of k, write them back.",
   "steps": ["vals = all values.", "For each full block: reverse it.", "Write back."],
   "note": "Breaks the \"links, not values\" rule; useful as a check.",
   "code": """func reverseKGroup(_ head: ListNode?, _ k: Int) -> ListNode? {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    for s in stride(from: 0, through: vals.count - k, by: k) {
        vals[s..<(s + k)].reverse()
    }
    cur = head
    for v in vals { cur!.val = v; cur = cur!.next }
    return head
}"""},
  {"title": "Recursion: reverse one group, recurse on the rest", "time": "O(n)", "space": "O(n / k) stack",
   "intuition": "check that k nodes exist. Reverse those k, with the first node's next set to the result of reversing the rest.",
   "steps": ["Fewer than k nodes → return head.", "prev = reverseKGroup(the (k + 1)-th node).", "Reverse k nodes onto prev."],
   "note": "Short, but one stack frame per group.",
   "code": """func reverseKGroup(_ head: ListNode?, _ k: Int) -> ListNode? {
    var probe = head
    for _ in 0..<k {  // fewer than k left → keep as is
        guard let p = probe else { return head }
        probe = p.next
    }
    var prev = reverseKGroup(probe, k), cur = head
    for _ in 0..<k {  // reverse k nodes onto the rest
        let n = cur!
        cur = n.next; n.next = prev; prev = n
    }
    return prev
}"""},
  {"title": "Iterative with groupPrev", "time": "O(n)", "space": "O(1)",
   "intuition": "groupPrev is the node before the current group. Find the group's k-th node; reverse the group so its old first node points at the next group; then hook groupPrev to the new first node and move groupPrev to the old first.",
   "steps": ["kth = k steps from groupPrev; none → stop.", "groupNext = kth.next.", "Reverse from groupPrev.next until groupNext, starting prev = groupNext.", "groupPrev.next = kth; groupPrev = old first."],
   "note": "Starting the reversal with prev = groupNext connects the group's tail for free.",
   "code": """func reverseKGroup(_ head: ListNode?, _ k: Int) -> ListNode? {
    let dummy = ListNode(0, head)
    var groupPrev = dummy
    while true {
        var kth: ListNode? = groupPrev
        for _ in 0..<k { kth = kth?.next }
        guard let groupEnd = kth else { break }
        let groupNext = groupEnd.next
        var prev = groupNext, cur = groupPrev.next  // reverse
        while cur !== groupNext {
            let n = cur!
            cur = n.next; n.next = prev; prev = n
        }
        let oldFirst = groupPrev.next!  // now the group's tail
        groupPrev.next = groupEnd
        groupPrev = oldFirst
    }
    return dummy.next
}"""},
 ],
 "dry": {"intro": "<code>1 → 2 → 3 → 4 → 5</code>, k = 2 · approach 3",
  "headers": ["groupPrev", "Group", "After", "groupPrev ="],
  "rows": [["dummy","1 2","dummy → 2 → 1 → 3","1"],["1","3 4","… 1 → 4 → 3 → 5","3"],["3","5 (short)","stop → 2 1 4 3 5 ✓",""]],
  "hit": 2},
 "side": [["Values", "O(n)", "O(n)", "Check only"],
          ["Recursion", "O(n)", "O(n / k)", "Compact"],
          ["Iterative", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Reverse in fixed-size blocks → <b>count k ahead</b>, reverse with prev = next block, reconnect through groupPrev.",
 "edges": "k = 1 (unchanged) · k = n · n not a multiple of k.",
 "related": "#24 Swap Nodes in Pairs · #92 Reverse Linked List II · #2074 Reverse Nodes in Even Length Groups",
 "recall": "kth = k ahead of groupPrev; reverse with prev = kth.next; groupPrev.next = kth; groupPrev = old first.",
}

MERGING = [MERGE_TWO, INTERSECTION, ADD_TWO, ADD_TWO_II]
FAST_SLOW = [MIDDLE, HAPPY, CYCLE_II, DEL_MIDDLE, REMOVE_NTH]
REVERSAL = [REVERSE, PALINDROME, REVERSE_II, REORDER, REVERSE_K]
