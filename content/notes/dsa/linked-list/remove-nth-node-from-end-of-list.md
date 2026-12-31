---
{
 "title": "Remove Nth Node From End of List",
 "lc": 19,
 "difficulty": "Medium",
 "tags": [
  "Two pointers",
  "Gap",
  "Dummy node"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Fast and slow pointers",
 "weight": 21,
 "technique": "Lead n + 1 ahead of lag",
 "description": "Remove the n-th node from the end and return the head.",
 "problem": [
  "Remove the n-th node from the end and return the head.",
  "Hold a stick of fixed length: when its front end hits the end of the list, its back end is exactly where you need it."
 ],
 "constraints": [
  "1 ≤ size ≤ 30; 1 ≤ n ≤ size.",
  "Follow-up: one pass."
 ],
 "example": "1 → 2 → 3 → 4 → 5, n = 2\n→ 1 → 2 → 3 → 5\n\n1, n = 1 → []\n1 → 2, n = 1 → 1",
 "exampleNote": "n = size removes the head, which is why a dummy helps.",
 "approachCount": 2,
 "best": {
  "time": "O(L)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Delete the Middle Node of a Linked List",
  "url": "/notes/dsa/linked-list/delete-the-middle-node-of-a-linked-list/"
 },
 "next": {
  "title": "Reverse Linked List",
  "url": "/notes/dsa/linked-list/reverse-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count, then remove index L − n" time="O(L)" space="O(1)" >}}
<p><b>Idea.</b> the n-th from the end is the (L − n)-th from the start (0-based). Walk to the node before it.</p>

<ol><li>L = length.</li><li>From a dummy, walk L − n steps.</li><li>Unlink the next node.</li></ol>

```swift
func removeNthFromEnd(_ head: ListNode?, _ n: Int) -> ListNode? {
    var length = 0, cur = head
    while let node = cur { length += 1; cur = node.next }
    let dummy = ListNode(0, head)
    var prev = dummy
    for _ in 0..<(length - n) { prev = prev.next! }
    prev.next = prev.next?.next
    return dummy.next
}
```

<p class="dsa-note">Two passes; the dummy covers removing the head.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two pointers with a gap of n + 1" time="O(L)" space="O(1)" >}}
<p><b>Idea.</b> move lead n + 1 steps from the dummy, then move lead and lag together. When lead falls off the end, lag is the node before the target.</p>

<ol><li>lead, lag = dummy.</li><li>lead moves n + 1 steps.</li><li>Move both until lead == nil.</li><li>lag.next = lag.next.next.</li></ol>

```swift
func removeNthFromEnd(_ head: ListNode?, _ n: Int) -> ListNode? {
    let dummy = ListNode(0, head)
    var lead: ListNode? = dummy, lag = dummy
    for _ in 0...n { lead = lead?.next }  // gap of n + 1
    while lead != nil {
        lead = lead?.next
        lag = lag.next!
    }
    lag.next = lag.next?.next
    return dummy.next
}
```

<p class="dsa-note">One pass. The gap is n + 1 (not n) so lag stops <i>before</i> the target.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3 → 4 → 5</code>, n = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Phase</th><th>lag</th><th>lead</th></tr></thead><tbody><tr><td>After n + 1 steps</td><td>dummy</td><td>3</td></tr><tr><td>Move</td><td>1</td><td>4</td></tr><tr><td>Move</td><td>2</td><td>5</td></tr><tr><td>Move</td><td>3</td><td>nil → stop</td></tr><tr class="hit"><td>Remove</td><td>3.next = 5</td><td>→ 1 2 3 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count first</td><td>O(L)</td><td>O(1)</td><td>Two passes</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Gap pointers</td><td>O(L)</td><td>O(1)</td><td>One-pass follow-up</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"k-th from the end" in one pass → <b>two pointers a fixed gap apart</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Remove the head (n = size) · single node · n = 1 (the tail).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/middle-of-the-linked-list/">#876 Middle of the Linked List</a> · <a href="/notes/dsa/linked-list/rotate-list/">#61 Rotate List</a> · #1721 Swapping Nodes in a Linked List</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dummy; lead moves n + 1; move both until lead is nil; lag.next = lag.next.next.</p></div></div>
