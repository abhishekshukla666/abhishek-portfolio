---
{
 "title": "Reverse Linked List",
 "lc": 206,
 "difficulty": "Easy",
 "tags": [
  "Reversal",
  "Three pointers",
  "Recursion"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "In-place reversal",
 "weight": 22,
 "technique": "prev ← cur, then step",
 "description": "Reverse a singly linked list and return the new head.",
 "problem": [
  "Reverse a singly linked list and return the new head.",
  "Turn every arrow around. You must remember the next node before you flip the arrow, or you lose the rest of the list."
 ],
 "constraints": [
  "0 ≤ n ≤ 5000.",
  "Follow-up: iteratively and recursively."
 ],
 "example": "1 → 2 → 3 → 4 → 5  → 5 → 4 → 3 → 2 → 1\n1 → 2              → 2 → 1\n[]                 → []",
 "exampleNote": "The old head becomes the tail and must point to nil.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Remove Nth Node From End of List",
  "url": "/notes/dsa/linked-list/remove-nth-node-from-end-of-list/"
 },
 "next": {
  "title": "Palindrome Linked List",
  "url": "/notes/dsa/linked-list/palindrome-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Stack the values, write them back" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> read the values, then overwrite the nodes in reverse order.</p>

<ol><li>vals = all values.</li><li>Walk again, writing vals.popLast().</li></ol>

```swift
func reverseList(_ head: ListNode?) -> ListNode? {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    cur = head
    while let n = cur { n.val = vals.removeLast(); cur = n.next }
    return head
}
```

<p class="dsa-note">Changes values rather than links, which the usual statement doesn't allow.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Recursion: reverse the rest, hook this node on the end" time="O(n)" space="O(n) stack" >}}
<p><b>Idea.</b> reverse everything after head; the old head.next is now the tail of that reversed part, so point it back at head.</p>

<ol><li>0 or 1 node → return head.</li><li>newHead = reverse(head.next).</li><li>head.next.next = head; head.next = nil.</li></ol>

```swift
func reverseList(_ head: ListNode?) -> ListNode? {
    guard let head = head, let next = head.next else { return head }
    let newHead = reverseList(next)
    next.next = head  // next is the tail of the reversed rest
    head.next = nil
    return newHead
}
```

<p class="dsa-note">5000 frames is fine here, but deep lists can overflow the stack.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Iterative: prev, cur, next" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> walk once. Save cur.next, point cur back at prev, then move prev and cur forward.</p>

<ol><li>next = cur.next.</li><li>cur.next = prev.</li><li>prev = cur; cur = next.</li><li>Return prev.</li></ol>

```swift
func reverseList(_ head: ListNode?) -> ListNode? {
    var prev: ListNode? = nil, cur = head
    while let node = cur {
        cur = node.next  // save the rest first
        node.next = prev  // flip the arrow
        prev = node
    }
    return prev
}
```

<p class="dsa-note">The building block of every in-place reversal problem.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>node</th><th>Flip</th><th>prev (reversed part)</th><th>cur (rest)</th></tr></thead><tbody><tr><td>1</td><td>1 → nil</td><td>1</td><td>2 → 3</td></tr><tr><td>2</td><td>2 → 1</td><td>2 → 1</td><td>3</td></tr><tr class="hit"><td>3</td><td>3 → 2</td><td>3 → 2 → 1</td><td>nil → return prev ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Swap values</td><td>O(n)</td><td>O(n)</td><td>Not a real reversal</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Recursion</td><td>O(n)</td><td>O(n) stack</td><td>Follow-up</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Iterative</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Reverse links in place → <b>save next, flip, advance</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · one node · two nodes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/reverse-linked-list-ii/">#92 Reverse Linked List II</a> · <a href="/notes/dsa/linked-list/reverse-nodes-in-k-group/">#25 Reverse Nodes in k-Group</a> · <a href="/notes/dsa/linked-list/palindrome-linked-list/">#234 Palindrome Linked List</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>while let n = cur { cur = n.next; n.next = prev; prev = n }; return prev.</p></div></div>
