---
{
 "title": "Delete Node in a Linked List",
 "lc": 237,
 "difficulty": "Medium",
 "tags": [
  "Linked list",
  "Trick",
  "Copy value"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 4,
 "technique": "Become your successor",
 "description": "You're given only the node to delete (never the tail), not the head. Remove its value from the list.",
 "problem": [
  "You're given only the node to delete (never the tail), not the head. Remove its value from the list.",
  "You can't reach the previous node, so you can't unlink this one. Instead, copy the next node's value into it and unlink the next node."
 ],
 "constraints": [
  "2 ≤ n ≤ 1000; all values unique.",
  "node is not the last node."
 ],
 "example": "4 → 5 → 1 → 9, node = 5\n→ 4 → 1 → 9\n\n4 → 5 → 1 → 9, node = 1\n→ 4 → 5 → 9",
 "exampleNote": "The node object for 5 survives; it now holds 1.",
 "approachCount": 2,
 "best": {
  "time": "O(1)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Remove Duplicates from Sorted List II",
  "url": "/notes/dsa/linked-list/remove-duplicates-from-sorted-list-ii/"
 },
 "next": {
  "title": "Partition List",
  "url": "/notes/dsa/linked-list/partition-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Shift every later value left" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> copy each next value one step back, then drop the last node.</p>

<ol><li>cur.val = cur.next.val.</li><li>If cur.next is the last node, cut it; else move on.</li></ol>

```swift
func deleteNode(_ node: ListNode?) {
    var cur = node!
    while let next = cur.next {
        cur.val = next.val
        if next.next == nil { cur.next = nil; break }  // drop last
        cur = next
    }
}
```

<p class="dsa-note">Works, but rewrites the whole rest of the list.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Copy the next value, skip the next node" time="O(1)" space="O(1)" >}}
<p><b>Idea.</b> after copying next's value, this node looks exactly like next. Unlink next and the list reads as if this node were deleted.</p>

<ol><li>node.val = next.val.</li><li>node.next = next.next.</li></ol>

```swift
func deleteNode(_ node: ListNode?) {
    guard let node = node, let next = node.next else { return }
    node.val = next.val
    node.next = next.next
}
```

<p class="dsa-note">This is why the tail is excluded: it has no successor to copy.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>4 → 5 → 1 → 9</code>, node = 5 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Node</th><th>List</th></tr></thead><tbody><tr><td>Copy</td><td>5 becomes 1</td><td>4 → 1 → 1 → 9</td></tr><tr class="hit"><td>Skip</td><td>node.next = 9</td><td>4 → 1 → 9 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Shift values</td><td>O(n)</td><td>O(1)</td><td>First idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Copy + skip</td><td>O(1)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>No access to the previous node → <b>copy the successor into this node</b> and delete the successor.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Second-to-last node · the head · (tail excluded by the problem).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#203 Remove Linked List Elements · <a href="/notes/dsa/linked-list/remove-nth-node-from-end-of-list/">#19 Remove Nth Node From End of List</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>node.val = node.next.val; node.next = node.next.next. O(1).</p></div></div>
