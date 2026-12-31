---
{
 "title": "Linked List",
 "layout": "dsa-chapter",
 "chapterNum": "12",
 "hue": "teal",
 "lead": "A linked list trades random access for O(1) insertion and deletion once you hold the right node. Almost every problem comes down to four moves: a <b>dummy node</b> so the head isn't special, <b>slow / fast pointers</b> for middles and cycles, <b>save-next-then-flip</b> reversal, and <b>merging with a tail pointer</b>. Draw the arrows before you write the code. In Swift, nodes are classes: compare identity with <code>===</code>, and key dictionaries by <code>ObjectIdentifier</code>.",
 "subtopics": [
  {
   "name": "Implementation",
   "id": "implementation",
   "count": 1
  },
  {
   "name": "Pointer rewiring and dummy node",
   "id": "pointer-rewiring-and-dummy-node",
   "count": 11
  },
  {
   "name": "Merging and list arithmetic",
   "id": "merging-and-list-arithmetic",
   "count": 4
  },
  {
   "name": "Fast and slow pointers",
   "id": "fast-and-slow-pointers",
   "count": 5
  },
  {
   "name": "In-place reversal",
   "id": "in-place-reversal",
   "count": 5
  }
 ],
 "count": 26,
 "description": "A linked list trades random access for O(1) insertion and deletion once you hold the right node. Almost every problem comes down to four moves: a dummy nod",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Implementation" id="implementation" ids="design-linked-list" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>build the list yourself: get, add and delete by index.</p></div><div><span class="t-label">Core move</span><p>a sentinel before index 0 plus a size counter; every operation finds the node <i>before</i> the target.</p></div></div>

```swift {title="Template"}
public class ListNode {  // LeetCode's
    public var val: Int
    public var next: ListNode?
    public init(_ val: Int,
                _ next: ListNode? = nil) {
        self.val = val; self.next = next
    }
}
```
{{< /pattern >}}

{{< pattern n="2" name="Pointer rewiring and dummy node" id="pointer-rewiring-and-dummy-node" ids="remove-duplicates-from-sorted-list,remove-duplicates-from-sorted-list-ii,delete-node-in-a-linked-list,partition-list,odd-even-linked-list,swap-nodes-in-pairs,rotate-list,merge-in-between-linked-lists,insert-into-a-sorted-circular-linked-list,flatten-a-multilevel-doubly-linked-list,copy-list-with-random-pointer" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>delete, move or regroup nodes, especially when the head itself might change.</p></div><div><span class="t-label">Core move</span><p>start from a dummy, keep a pointer to the node before the change, and save any next you're about to overwrite.</p></div></div>

```swift {title="Template"}
let dummy = ListNode(0, head)
var prev = dummy
while let cur = prev.next {
    if shouldDelete(cur) {
        prev.next = cur.next  // stay
    } else { prev = cur }
}
return dummy.next
```
{{< /pattern >}}

{{< pattern n="3" name="Merging and list arithmetic" id="merging-and-list-arithmetic" ids="merge-two-sorted-lists,intersection-of-two-linked-lists,add-two-numbers,add-two-numbers-ii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>two lists walked side by side: merge, add digit by digit, or find where they join.</p></div><div><span class="t-label">Core move</span><p>a dummy and a tail; take from whichever list is due; treat a finished list as zeros (or switch heads).</p></div></div>

```swift {title="Template"}
let dummy = ListNode(0)
var tail = dummy
while let x = a, let y = b {
    if x.val <= y.val { tail.next = x; a = x.next }
    else { tail.next = y; b = y.next }
    tail = tail.next!
}
tail.next = a ?? b
```
{{< /pattern >}}

{{< pattern n="4" name="Fast and slow pointers" id="fast-and-slow-pointers" ids="middle-of-the-linked-list,happy-number,linked-list-cycle-ii,delete-the-middle-node-of-a-linked-list,remove-nth-node-from-end-of-list" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the middle, the k-th from the end, or a cycle (even in a sequence of numbers).</p></div><div><span class="t-label">Core move</span><p>slow moves 1, fast moves 2 (or a fixed gap apart). A head start of fast changes where slow stops.</p></div></div>

```swift {title="Template"}
var slow = head, fast = head
while fast?.next != nil {
    slow = slow?.next
    fast = fast?.next?.next
    if slow === fast { /* cycle */ }
}
// slow is the (second) middle
```
{{< /pattern >}}

{{< pattern n="5" name="In-place reversal" id="in-place-reversal" ids="reverse-linked-list,palindrome-linked-list,reverse-linked-list-ii,reorder-list,reverse-nodes-in-k-group" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>reverse all, part, or groups of a list, or compare a list with itself backwards.</p></div><div><span class="t-label">Core move</span><p>save next, flip the arrow, advance. For a part, stop before it and reconnect both ends.</p></div></div>

```swift {title="Template"}
var prev: ListNode? = nil, cur = head
while let n = cur {
    cur = n.next   // save
    n.next = prev  // flip
    prev = n       // advance
}
return prev
```
{{< /pattern >}}
