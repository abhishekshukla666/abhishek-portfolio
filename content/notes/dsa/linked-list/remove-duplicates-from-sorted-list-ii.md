---
{
 "title": "Remove Duplicates from Sorted List II",
 "lc": 82,
 "difficulty": "Medium",
 "tags": [
  "Linked list",
  "Dummy node",
  "Runs"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 3,
 "technique": "prev = last node that stays",
 "description": "A sorted list; delete every node whose value appears more than once, keeping only values that were unique.",
 "problem": [
  "A sorted list; delete <b>every</b> node whose value appears more than once, keeping only values that were unique.",
  "Unlike #83, the first copy goes too, and the head itself may be deleted. That's the classic signal for a dummy node."
 ],
 "constraints": [
  "0 ≤ n ≤ 300; sorted ascending."
 ],
 "example": "1 → 2 → 3 → 3 → 4 → 4 → 5\n→ 1 → 2 → 5\n\n1 → 1 → 1 → 2 → 3  → 2 → 3",
 "exampleNote": "In the second list the head is removed, so return dummy.next, not head.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Remove Duplicates from Sorted List",
  "url": "/notes/dsa/linked-list/remove-duplicates-from-sorted-list/"
 },
 "next": {
  "title": "Delete Node in a Linked List",
  "url": "/notes/dsa/linked-list/delete-node-in-a-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count values, relink the unique nodes" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> count every value in a dictionary, then walk again and chain together only the nodes whose count is 1.</p>

<ol><li>count[v] += 1 for every node.</li><li>Second pass: count == 1 → append to the new tail.</li><li>tail.next = nil.</li></ol>

```swift
func deleteDuplicates(_ head: ListNode?) -> ListNode? {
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
}
```

<p class="dsa-note">Doesn't even need the list to be sorted.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dummy + skip whole runs" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> prev is the last node certain to stay (starting at the dummy). Look at prev.next: if it starts a run of equal values, jump prev.next past the entire run; otherwise it's unique, so advance prev.</p>

<ol><li>cur = prev.next.</li><li>cur.next has cur's value → find the first node with another value; prev.next = it.</li><li>Else prev = cur.</li></ol>

```swift
func deleteDuplicates(_ head: ListNode?) -> ListNode? {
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
}
```

<p class="dsa-note">prev doesn't move after a deletion, because the node now after it hasn't been checked yet.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3 → 3 → 4 → 4 → 5</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>prev</th><th>cur</th><th>Run?</th><th>Action</th></tr></thead><tbody><tr><td>dummy</td><td>1</td><td>no</td><td>prev = 1</td></tr><tr><td>1</td><td>2</td><td>no</td><td>prev = 2</td></tr><tr><td>2</td><td>3</td><td>3 3</td><td>2.next = 4</td></tr><tr><td>2</td><td>4</td><td>4 4</td><td>2.next = 5</td></tr><tr class="hit"><td>2</td><td>5</td><td>no</td><td>prev = 5 → 1 → 2 → 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count + relink</td><td>O(n)</td><td>O(n)</td><td>Unsorted input too</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dummy + skip runs</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>The head itself may be deleted → <b>dummy node</b>; delete whole groups by jumping prev.next past them.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Head run deleted · everything deleted (return nil) · run at the tail · no duplicates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/remove-duplicates-from-sorted-list/">#83 Remove Duplicates from Sorted List</a> · #1836 Remove Duplicates From an Unsorted Linked List</p></div><div class="tk hue-green"><span class="num">In one line</span><p>prev = dummy; if prev.next starts a run, prev.next = first node after the run; else prev = prev.next.</p></div></div>
