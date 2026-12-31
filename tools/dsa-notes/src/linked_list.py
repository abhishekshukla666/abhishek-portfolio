# Topic 12 · Linked List (AlgoMaster AM-600, sub-topic layout, Dec 2026).
import ll_a, ll_b

TOPIC = {
    "num": "12",
    "name": "Linked List",
    "slug": "linkedlist",
    "lead": "A linked list trades random access for O(1) insertion and deletion once you hold the right node. Almost every problem comes down to four moves: a <b>dummy node</b> so the head isn't special, <b>slow / fast pointers</b> for middles and cycles, <b>save-next-then-flip</b> reversal, and <b>merging with a tail pointer</b>. Draw the arrows before you write the code. In Swift, nodes are classes: compare identity with <code>===</code>, and key dictionaries by <code>ObjectIdentifier</code>.",
    "subtopics": [
        {"name": "Implementation",
         "spot": "build the list yourself: get, add and delete by index.",
         "move": "a sentinel before index 0 plus a size counter; every operation finds the node <i>before</i> the target.",
         "template": """public class ListNode {  // LeetCode's
    public var val: Int
    public var next: ListNode?
    public init(_ val: Int,
                _ next: ListNode? = nil) {
        self.val = val; self.next = next
    }
}""",
         "ids": [p["id"] for p in ll_a.IMPLEMENTATION]},
        {"name": "Pointer Rewiring and Dummy Node",
         "spot": "delete, move or regroup nodes, especially when the head itself might change.",
         "move": "start from a dummy, keep a pointer to the node before the change, and save any next you're about to overwrite.",
         "template": """let dummy = ListNode(0, head)
var prev = dummy
while let cur = prev.next {
    if shouldDelete(cur) {
        prev.next = cur.next  // stay
    } else { prev = cur }
}
return dummy.next""",
         "ids": [p["id"] for p in ll_a.REWIRING]},
        {"name": "Merging and List Arithmetic",
         "spot": "two lists walked side by side: merge, add digit by digit, or find where they join.",
         "move": "a dummy and a tail; take from whichever list is due; treat a finished list as zeros (or switch heads).",
         "template": """let dummy = ListNode(0)
var tail = dummy
while let x = a, let y = b {
    if x.val <= y.val { tail.next = x; a = x.next }
    else { tail.next = y; b = y.next }
    tail = tail.next!
}
tail.next = a ?? b""",
         "ids": [p["id"] for p in ll_b.MERGING]},
        {"name": "Fast and Slow Pointers",
         "spot": "the middle, the k-th from the end, or a cycle (even in a sequence of numbers).",
         "move": "slow moves 1, fast moves 2 (or a fixed gap apart). A head start of fast changes where slow stops.",
         "template": """var slow = head, fast = head
while fast?.next != nil {
    slow = slow?.next
    fast = fast?.next?.next
    if slow === fast { /* cycle */ }
}
// slow is the (second) middle""",
         "ids": [p["id"] for p in ll_b.FAST_SLOW]},
        {"name": "In-place Reversal",
         "spot": "reverse all, part, or groups of a list, or compare a list with itself backwards.",
         "move": "save next, flip the arrow, advance. For a part, stop before it and reconnect both ends.",
         "template": """var prev: ListNode? = nil, cur = head
while let n = cur {
    cur = n.next   // save
    n.next = prev  // flip
    prev = n       // advance
}
return prev""",
         "ids": [p["id"] for p in ll_b.REVERSAL]},
    ],
}

_ALL = ll_a.IMPLEMENTATION + ll_a.REWIRING + ll_b.MERGING + ll_b.FAST_SLOW + ll_b.REVERSAL
_BY_ID = {p["id"]: p for p in _ALL}
PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
