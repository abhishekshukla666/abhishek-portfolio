---
{
 "title": "Sort List",
 "lc": 148,
 "difficulty": "Medium",
 "tags": [
  "Merge sort",
  "Linked list"
 ],
 "chapter": "Divide and Conquer",
 "chapterNum": "16",
 "chapterSlug": "divide-and-conquer",
 "hue": "purple",
 "subtopic": "Merge sort and quick sort",
 "weight": 2,
 "technique": "Split at the middle, merge sorted halves",
 "description": "Sort a linked list in ascending order.",
 "problem": [
  "Sort a linked list in ascending order.",
  "Merge sort suits linked lists: splitting is slow / fast pointers, and merging only relinks nodes. Bottom-up merge sort avoids recursion and meets the O(1)-space follow-up."
 ],
 "constraints": [
  "0 ≤ n ≤ 5 · 10⁴.",
  "Follow-up: O(n log n) time, O(1) space."
 ],
 "example": "4 → 2 → 1 → 3       → 1 → 2 → 3 → 4\n-1 → 5 → 3 → 4 → 0 → -1 → 0 → 3 → 4 → 5",
 "exampleNote": "Quick sort is a poor fit: no random access for pivots.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Sort an Array",
  "url": "/notes/dsa/divide-and-conquer/sort-an-array/"
 },
 "next": {
  "title": "Kth Largest Element in an Array",
  "url": "/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Copy values, sort, write back" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> use an array for the sorting, then overwrite the node values in order.</p>

<ol><li>vals = all values; sort.</li><li>Walk again, assigning vals.</li></ol>

```swift
func sortList(_ head: ListNode?) -> ListNode? {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    vals.sort()
    cur = head
    for v in vals { cur!.val = v; cur = cur!.next }
    return head
}
```

<p class="dsa-note">Moves values, not nodes, and uses O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Top-down merge sort" time="O(n log n)" space="O(log n) stack" >}}
<p><b>Idea.</b> find the end of the first half with slow / fast, cut there, sort both halves recursively, and merge.</p>

<ol><li>0 or 1 node → done.</li><li>slow = end of the first half; cut.</li><li>merge(sortList(left), sortList(right)).</li></ol>

```swift
func sortList(_ head: ListNode?) -> ListNode? {
    guard let head = head, head.next != nil else { return head }
    var slow = head, fast = head.next
    while fast?.next != nil {
        slow = slow.next!
        fast = fast?.next?.next
    }
    let second = slow.next
    slow.next = nil  // cut into two halves
    return merge(sortList(head), sortList(second))
}
func merge(_ a: ListNode?, _ b: ListNode?) -> ListNode? {
    let dummy = ListNode(0)
    var tail = dummy, a = a, b = b
    while let x = a, let y = b {
        if x.val <= y.val { tail.next = x; a = x.next }
        else { tail.next = y; b = y.next }
        tail = tail.next!
    }
    tail.next = a ?? b
    return dummy.next
}
```

<p class="dsa-note">fast starts at head.next so slow stops on the first half's last node.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bottom-up merge sort" time="O(n log n)" space="O(1)" >}}
<p><b>Idea.</b> merge runs of size 1 into runs of 2, then 4, 8… Each pass walks the list once, cutting off two runs and appending their merge.</p>

<ol><li>n = length; size = 1.</li><li>Per pass: left = cut size nodes, right = cut size more; append merge(left, right).</li><li>size *= 2 until size ≥ n.</li></ol>

```swift
func sortList(_ head: ListNode?) -> ListNode? {
    var n = 0, node = head
    while let x = node { n += 1; node = x.next }
    let dummy = ListNode(0, head)
    var size = 1
    while size < n {
        var tail = dummy, cur = dummy.next
        while cur != nil {
            let left = cur
            let right = split(left, size)
            cur = split(right, size)
            tail = mergeInto(tail, left, right)
        }
        size *= 2
    }
    return dummy.next
}
// cuts after k nodes and returns what follows
func split(_ head: ListNode?, _ k: Int) -> ListNode? {
    var node = head
    for _ in 1..<k { node = node?.next }
    let rest = node?.next
    node?.next = nil
    return rest
}
// appends merge(a, b) after tail; returns the new tail
func mergeInto(_ tail: ListNode, _ a: ListNode?,
               _ b: ListNode?) -> ListNode {
    var tail = tail, a = a, b = b
    while let x = a, let y = b {
        if x.val <= y.val { tail.next = x; a = x.next }
        else { tail.next = y; b = y.next }
        tail = tail.next!
    }
    tail.next = a ?? b
    while let next = tail.next { tail = next }
    return tail
}
```

<p class="dsa-note">No recursion at all: meets the O(1)-space follow-up.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>4 → 2 → 1 → 3</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>size</th><th>Runs merged</th><th>List</th></tr></thead><tbody><tr><td>1</td><td>[4]+[2], [1]+[3]</td><td>2 → 4 → 1 → 3</td></tr><tr class="hit"><td>2</td><td>[2, 4]+[1, 3]</td><td>1 → 2 → 3 → 4</td></tr><tr><td>4</td><td>size ≥ n → stop</td><td>✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array sort</td><td>O(n log n)</td><td>O(n)</td><td>Values only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Top-down</td><td>O(n log n)</td><td>O(log n)</td><td>Clearest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bottom-up</td><td>O(n log n)</td><td>O(1)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sort a linked list → <b>merge sort</b>; bottom-up for O(1) space.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · one node · already sorted · duplicates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/merge-two-sorted-lists/">#21 Merge Two Sorted Lists</a> · <a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a> · #147 Insertion Sort List</p></div><div class="tk hue-green"><span class="num">In one line</span><p>slow / fast to split, sort halves, merge; or runs of size 1, 2, 4… merged pass by pass.</p></div></div>
