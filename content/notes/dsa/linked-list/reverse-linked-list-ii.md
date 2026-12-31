---
{
 "title": "Reverse Linked List II",
 "lc": 92,
 "difficulty": "Medium",
 "tags": [
  "Reversal",
  "Dummy node",
  "Head insertion"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "In-place reversal",
 "weight": 24,
 "technique": "Move first.next to the front, again and again",
 "description": "Reverse only the nodes from position left to position right (1-based, inclusive) and return the head.",
 "problem": [
  "Reverse only the nodes from position left to position right (1-based, inclusive) and return the head.",
  "Like reversing one carriage section of a train while it's still coupled at both ends."
 ],
 "constraints": [
  "1 ≤ n ≤ 500; 1 ≤ left ≤ right ≤ n.",
  "Follow-up: one pass."
 ],
 "example": "1 → 2 → 3 → 4 → 5, left = 2, right = 4\n→ 1 → 4 → 3 → 2 → 5\n\n5, left = 1, right = 1 → 5",
 "exampleNote": "left = 1 changes the head, so start from a dummy.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Palindrome Linked List",
  "url": "/notes/dsa/linked-list/palindrome-linked-list/"
 },
 "next": {
  "title": "Reorder List",
  "url": "/notes/dsa/linked-list/reorder-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Swap values inside the range" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> put the nodes in an array and swap values from both ends of the range inward.</p>

<ol><li>nodes = all nodes.</li><li>i = left − 1, j = right − 1; swap values while i &lt; j.</li></ol>

```swift
func reverseBetween(_ head: ListNode?, _ left: Int,
                    _ right: Int) -> ListNode? {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    var i = left - 1, j = right - 1
    while i < j {
        (nodes[i].val, nodes[j].val) = (nodes[j].val, nodes[i].val)
        i += 1; j -= 1
    }
    return head
}
```

<p class="dsa-note">Accepted by LeetCode, but it moves values, not nodes.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One pass: insert each next node at the front" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> before = the node at left − 1; first = the node at left (it will end up last in the range). Repeat right − left times: take the node after first and move it to just after before.</p>

<ol><li>Walk before to position left − 1 (from a dummy).</li><li>first = before.next.</li><li>moved = first.next; first.next = moved.next; moved.next = before.next; before.next = moved.</li></ol>

```swift
func reverseBetween(_ head: ListNode?, _ left: Int,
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
}
```

<p class="dsa-note">first never moves: it slides to the end of the range as others jump in front of it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3 → 4 → 5</code>, left = 2, right = 4 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Round</th><th>moved</th><th>List</th></tr></thead><tbody><tr><td>Start</td><td></td><td>1 → [2 → 3 → 4] → 5</td></tr><tr><td>1</td><td>3</td><td>1 → 3 → 2 → 4 → 5</td></tr><tr class="hit"><td>2</td><td>4</td><td>1 → 4 → 3 → 2 → 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Swap values</td><td>O(n)</td><td>O(n)</td><td>Values only</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Head insertion</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Reverse a <b>sub-range</b> in place → dummy, stop before the range, then <b>move first.next to the front</b> right − left times.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>left == right · left = 1 (head changes) · right = n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/reverse-linked-list/">#206 Reverse Linked List</a> · <a href="/notes/dsa/linked-list/reverse-nodes-in-k-group/">#25 Reverse Nodes in k-Group</a> · <a href="/notes/dsa/linked-list/merge-in-between-linked-lists/">#1669 Merge In Between Linked Lists</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>before = node left − 1; first = before.next; repeat: m = first.next; first.next = m.next; m.next = before.next; before.next = m.</p></div></div>
