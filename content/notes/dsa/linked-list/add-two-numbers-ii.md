---
{
 "title": "Add Two Numbers II",
 "lc": 445,
 "difficulty": "Medium",
 "tags": [
  "Linked list",
  "Stack",
  "Prepend"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Merging and list arithmetic",
 "weight": 16,
 "technique": "Stacks give digits right to left",
 "description": "Same as Add Two Numbers, but the digits are stored most significant first. Return the sum in the same order.",
 "problem": [
  "Same as Add Two Numbers, but the digits are stored <b>most significant first</b>. Return the sum in the same order.",
  "You must add from the ones digit, which is at the end. A stack (or reversing the lists) gives you the digits from the right."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 100.",
  "Follow-up: don't modify the input lists."
 ],
 "example": "7 → 2 → 4 → 3  +  5 → 6 → 4\n(7243 + 564 = 7807)\n→ 7 → 8 → 0 → 7",
 "exampleNote": "The result is built from the back, so each new digit is prepended.",
 "approachCount": 2,
 "best": {
  "time": "O(n + m)",
  "space": "O(n + m)"
 },
 "prev": {
  "title": "Add Two Numbers",
  "url": "/notes/dsa/linked-list/add-two-numbers/"
 },
 "next": {
  "title": "Middle of the Linked List",
  "url": "/notes/dsa/linked-list/middle-of-the-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Reverse both, add, prepend" time="O(n + m)" space="O(1) extra" >}}
<p><b>Idea.</b> reverse both lists so they're ones-first, then add as in #2. Prepending each digit builds the answer most-significant-first directly.</p>

<ol><li>reverse(l1), reverse(l2).</li><li>Add with a carry.</li><li>result = ListNode(digit, result).</li></ol>

```swift
func addTwoNumbers(_ l1: ListNode?, _ l2: ListNode?) -> ListNode? {
    func reverse(_ head: ListNode?) -> ListNode? {
        var prev: ListNode? = nil, cur = head
        while let n = cur { cur = n.next; n.next = prev; prev = n }
        return prev
    }
    var a = reverse(l1), b = reverse(l2)
    var result: ListNode? = nil, carry = 0
    while a != nil || b != nil || carry > 0 {
        let sum = (a?.val ?? 0) + (b?.val ?? 0) + carry
        carry = sum / 10
        result = ListNode(sum % 10, result)  // prepend
        a = a?.next; b = b?.next
    }
    return result
}
```

<p class="dsa-note">Changes the input lists, which the follow-up forbids.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two stacks, prepend each digit" time="O(n + m)" space="O(n + m)" >}}
<p><b>Idea.</b> push each list's digits; popping gives them ones-first without touching the lists.</p>

<ol><li>Push digits of l1 and l2.</li><li>Pop, add with a carry.</li><li>Prepend each digit.</li></ol>

```swift
func addTwoNumbers(_ l1: ListNode?, _ l2: ListNode?) -> ListNode? {
    var s1: [Int] = [], s2: [Int] = [], cur = l1
    while let n = cur { s1.append(n.val); cur = n.next }
    cur = l2
    while let n = cur { s2.append(n.val); cur = n.next }
    var head: ListNode? = nil, carry = 0
    while !s1.isEmpty || !s2.isEmpty || carry > 0 {
        let sum = (s1.popLast() ?? 0) + (s2.popLast() ?? 0) + carry
        carry = sum / 10
        head = ListNode(sum % 10, head)  // prepend
    }
    return head
}
```

<p class="dsa-note">Meets the follow-up; uses O(n + m) for the stacks.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">7243 + 564 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>carry in</th><th>sum</th><th>List</th></tr></thead><tbody><tr><td>3 + 4</td><td>0</td><td>7</td><td>7</td></tr><tr><td>4 + 6</td><td>0</td><td>10</td><td>0 → 7</td></tr><tr><td>2 + 5</td><td>1</td><td>8</td><td>8 → 0 → 7</td></tr><tr class="hit"><td>7 + 0</td><td>0</td><td>7</td><td>7 → 8 → 0 → 7 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Reverse inputs</td><td>O(n + m)</td><td>O(1) extra</td><td>Inputs may change</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two stacks</td><td>O(n + m)</td><td>O(n + m)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Need a list from the back without changing it → <b>push onto a stack</b>; build the answer by <b>prepending</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Different lengths · final carry · single digits.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/add-two-numbers/">#2 Add Two Numbers</a> · #369 Plus One Linked List · <a href="/notes/dsa/linked-list/reverse-linked-list/">#206 Reverse Linked List</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Push both lists; pop, add with carry, head = ListNode(sum % 10, head).</p></div></div>
