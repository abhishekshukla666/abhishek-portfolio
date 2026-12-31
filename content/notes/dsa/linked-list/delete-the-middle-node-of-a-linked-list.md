---
{
 "title": "Delete the Middle Node of a Linked List",
 "lc": 2095,
 "difficulty": "Medium",
 "tags": [
  "Fast & slow",
  "Node before"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Fast and slow pointers",
 "weight": 20,
 "technique": "Fast starts two ahead",
 "description": "Delete the middle node, at index ⌊n / 2⌋ (0-based), and return the head.",
 "problem": [
  "Delete the middle node, at index ⌊n / 2⌋ (0-based), and return the head.",
  "To delete a node you need the one before it, so slow should stop one step earlier than in Middle of the Linked List."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵.",
  "n = 1 → return nil."
 ],
 "example": "1 → 3 → 4 → 7 → 1 → 2 → 6\n→ 1 → 3 → 4 → 1 → 2 → 6\n\n2 → 1 → 2\n1 → nil",
 "exampleNote": "n = 7: index 3 (the 7) goes. n = 2: index 1 goes.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Linked List Cycle II",
  "url": "/notes/dsa/linked-list/linked-list-cycle-ii/"
 },
 "next": {
  "title": "Remove Nth Node From End of List",
  "url": "/notes/dsa/linked-list/remove-nth-node-from-end-of-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count, then walk to the node before" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> count n, walk ⌊n / 2⌋ − 1 steps, unlink the next node.</p>

<ol><li>n == 1 → nil.</li><li>Walk n / 2 − 1 steps.</li><li>prev.next = prev.next.next.</li></ol>

```swift
func deleteMiddle(_ head: ListNode?) -> ListNode? {
    var n = 0, cur = head
    while let node = cur { n += 1; cur = node.next }
    if n == 1 { return nil }
    var prev = head!
    for _ in 0..<(n / 2 - 1) { prev = prev.next! }
    prev.next = prev.next?.next
    return head
}
```

<p class="dsa-note">Two passes.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Slow / fast with fast two ahead" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> starting fast two nodes ahead makes slow stop on the node before the middle.</p>

<ol><li>slow = head, fast = head.next.next.</li><li>While fast and fast.next: slow += 1, fast += 2.</li><li>slow.next = slow.next.next.</li></ol>

```swift
func deleteMiddle(_ head: ListNode?) -> ListNode? {
    guard let head = head, head.next != nil else { return nil }
    var slow = head, fast = head.next?.next
    while let f = fast, let fn = f.next {
        slow = slow.next!
        fast = fn.next
    }
    slow.next = slow.next?.next  // slow is just before the middle
    return head
}
```

<p class="dsa-note">One pass.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 3 → 4 → 7 → 1 → 2 → 6</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>slow</th><th>fast</th></tr></thead><tbody><tr><td>Start</td><td>1</td><td>4</td></tr><tr><td>1</td><td>3</td><td>1</td></tr><tr><td>2</td><td>4</td><td>6 (no next) → stop</td></tr><tr class="hit"><td>Delete</td><td>4.next = 1</td><td>→ 1 3 4 1 2 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count + walk</td><td>O(n)</td><td>O(1)</td><td>Two passes</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Fast two ahead</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Need the node <b>before</b> the middle → give fast a head start of two.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → nil · n = 2 → delete the second · n = 3.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/middle-of-the-linked-list/">#876 Middle of the Linked List</a> · <a href="/notes/dsa/linked-list/remove-nth-node-from-end-of-list/">#19 Remove Nth Node From End of List</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>slow = head, fast = head.next.next; move while fast?.next exists; slow.next = slow.next.next.</p></div></div>
