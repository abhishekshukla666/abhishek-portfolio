---
{
 "title": "Palindrome Linked List",
 "lc": 234,
 "difficulty": "Easy",
 "tags": [
  "Fast & slow",
  "Reversal",
  "Two pointers"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "In-place reversal",
 "weight": 23,
 "technique": "Reverse the second half, compare",
 "description": "Return whether the list's values read the same forwards and backwards.",
 "problem": [
  "Return whether the list's values read the same forwards and backwards.",
  "You can't walk a singly linked list backwards, so make the second half walk backwards: find the middle, reverse from there, and compare the two halves."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ values ≤ 9.",
  "Follow-up: O(n) time, O(1) space."
 ],
 "example": "1 → 2 → 2 → 1  → true\n1 → 2 → 3 → 2 → 1  → true\n1 → 2  → false",
 "exampleNote": "With odd length, the middle value is compared with nothing that matters.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Reverse Linked List",
  "url": "/notes/dsa/linked-list/reverse-linked-list/"
 },
 "next": {
  "title": "Reverse Linked List II",
  "url": "/notes/dsa/linked-list/reverse-linked-list-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Copy into an array, two pointers" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> an array can be read from both ends.</p>

<ol><li>vals = all values.</li><li>Compare vals[i] with vals[n − 1 − i].</li></ol>

```swift
func isPalindrome(_ head: ListNode?) -> Bool {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    return vals.elementsEqual(vals.reversed())
}
```

<p class="dsa-note">Simple; O(n) extra.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Middle, reverse the second half, compare" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> slow / fast finds the middle; reverse from slow; walk from the head and from the reversed half's head together.</p>

<ol><li>slow = middle (second middle if even).</li><li>Reverse the list from slow.</li><li>Compare while the reversed half lasts.</li></ol>

```swift
func isPalindrome(_ head: ListNode?) -> Bool {
    var slow = head, fast = head
    while fast?.next != nil {
        slow = slow?.next
        fast = fast?.next?.next
    }
    var prev: ListNode? = nil, cur = slow  // reverse from middle
    while let n = cur { cur = n.next; n.next = prev; prev = n }
    var left = head, right = prev
    while let r = right {
        if left!.val != r.val { return false }
        left = left?.next
        right = r.next
    }
    return true
}
```

<p class="dsa-note">The first half still points into the middle node, so its walk ends there by itself.</p><p class="dsa-why"><b>Be polite:</b> the list is left changed. In real code, reverse the second half back before returning.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 2 → 1</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>State</th></tr></thead><tbody><tr><td>Middle</td><td class=mono>slow = second 2</td></tr><tr><td>Reverse from slow</td><td class=mono>right half: 1 → 2</td></tr><tr><td>Compare</td><td class=mono>1 = 1, 2 = 2</td></tr><tr class="hit"><td>Right half ends</td><td class=mono>→ true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array</td><td>O(n)</td><td>O(n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Reverse half</td><td>O(n)</td><td>O(1)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Compare a list with itself backwards in O(1) space → <b>middle + reverse the second half</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One node (true) · two nodes · odd vs even length.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/reverse-linked-list/">#206 Reverse Linked List</a> · <a href="/notes/dsa/linked-list/middle-of-the-linked-list/">#876 Middle of the Linked List</a> · <a href="/notes/dsa/two-pointers/valid-palindrome/">#125 Valid Palindrome</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>slow / fast to the middle; reverse from slow; compare head-side and reversed side while the reversed side lasts.</p></div></div>
