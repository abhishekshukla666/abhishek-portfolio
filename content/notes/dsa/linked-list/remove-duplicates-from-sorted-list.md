---
{
 "title": "Remove Duplicates from Sorted List",
 "lc": 83,
 "difficulty": "Easy",
 "tags": [
  "Linked list",
  "Sorted",
  "Skip node"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 2,
 "technique": "Same as next → skip next",
 "description": "A sorted list; delete duplicates so every value appears once. Return the head.",
 "problem": [
  "A sorted list; delete duplicates so every value appears once. Return the head.",
  "Sorted means copies sit next to each other, so each node only needs to look at its neighbour."
 ],
 "constraints": [
  "0 ≤ n ≤ 300; sorted ascending."
 ],
 "example": "1 → 1 → 2          → 1 → 2\n1 → 1 → 2 → 3 → 3  → 1 → 2 → 3",
 "exampleNote": "The first copy stays; later copies are unlinked.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Design Linked List",
  "url": "/notes/dsa/linked-list/design-linked-list/"
 },
 "next": {
  "title": "Remove Duplicates from Sorted List II",
  "url": "/notes/dsa/linked-list/remove-duplicates-from-sorted-list-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Collect distinct values, rebuild" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> read the values, keep one of each run, and build a new list.</p>

<ol><li>Append a value only if it differs from the last kept one.</li><li>Build a fresh list with a dummy tail.</li></ol>

```swift
func deleteDuplicates(_ head: ListNode?) -> ListNode? {
    var vals: [Int] = [], cur = head
    while let node = cur {
        if vals.last != node.val { vals.append(node.val) }
        cur = node.next
    }
    let dummy = ListNode(0)
    var tail = dummy
    for v in vals { tail.next = ListNode(v); tail = tail.next! }
    return dummy.next
}
```

<p class="dsa-note">Correct, but allocates a second list for no reason.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Skip the next node while it's a copy" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> stand on a node; while its next has the same value, cut that next out. Only move on when the next value differs.</p>

<ol><li>next.val == node.val → node.next = next.next (stay).</li><li>Else move to next.</li></ol>

```swift
func deleteDuplicates(_ head: ListNode?) -> ListNode? {
    var cur = head
    while let node = cur, let next = node.next {
        if next.val == node.val {
            node.next = next.next  // skip the copy, stay here
        } else {
            cur = next
        }
    }
    return head
}
```

<p class="dsa-note">Not moving after a skip is what handles runs of three or more.</p><p class="dsa-why"><b>Swift note:</b> <code>while let a = x, let b = a.next</code> unwraps both in one condition and stops when either is nil.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 1 → 1 → 2</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>At</th><th>Next</th><th>Action</th><th>List</th></tr></thead><tbody><tr><td>1 (first)</td><td>1</td><td>skip</td><td>1 → 1 → 2</td></tr><tr><td>1 (first)</td><td>1</td><td>skip</td><td>1 → 2</td></tr><tr><td>1 (first)</td><td>2</td><td>move on</td><td>1 → 2</td></tr><tr class="hit"><td>2</td><td>nil</td><td>stop</td><td>1 → 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Rebuild</td><td>O(n)</td><td>O(n)</td><td>Never needed</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Skip copies</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sorted list + duplicates → copies are <b>adjacent</b>: compare each node with its next.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty list · one node · all equal · no duplicates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/remove-duplicates-from-sorted-list-ii/">#82 Remove Duplicates from Sorted List II</a> · <a href="/notes/dsa/two-pointers/remove-duplicates-from-sorted-array/">#26 Remove Duplicates from Sorted Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>While node.next has the same value, node.next = node.next.next; else advance. O(n), O(1).</p></div></div>
