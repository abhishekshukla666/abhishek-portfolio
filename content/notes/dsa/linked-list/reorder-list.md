---
{
 "title": "Reorder List",
 "lc": 143,
 "difficulty": "Medium",
 "tags": [
  "Fast & slow",
  "Reversal",
  "Weave"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "In-place reversal",
 "weight": 25,
 "technique": "Split, reverse back half, weave",
 "description": "Reorder L0 → L1 → … → Ln into L0 → Ln → L1 → Ln−1 → L2 → … in place, changing links only.",
 "problem": [
  "Reorder L0 → L1 → … → Ln into L0 → Ln → L1 → Ln−1 → L2 → … in place, changing links only.",
  "Like shuffling a deck by taking one card from the top, then one from the bottom, alternately."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 · 10⁴.",
  "Return nothing: modify the list."
 ],
 "example": "1 → 2 → 3 → 4      → 1 → 4 → 2 → 3\n1 → 2 → 3 → 4 → 5  → 1 → 5 → 2 → 4 → 3",
 "exampleNote": "Three classic steps in one problem: find the middle, reverse, merge.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Reverse Linked List II",
  "url": "/notes/dsa/linked-list/reverse-linked-list-ii/"
 },
 "next": {
  "title": "Reverse Nodes in k-Group",
  "url": "/notes/dsa/linked-list/reverse-nodes-in-k-group/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Array of nodes, two pointers" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> with random access, link nodes[i] → nodes[j] → nodes[i + 1] … moving inward.</p>

<ol><li>nodes = all nodes; i = 0, j = n − 1.</li><li>nodes[i].next = nodes[j]; i += 1; stop if i == j.</li><li>nodes[j].next = nodes[i]; j −= 1.</li><li>nodes[i].next = nil.</li></ol>

```swift
func reorderList(_ head: ListNode?) {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    var i = 0, j = nodes.count - 1
    while i < j {
        nodes[i].next = nodes[j]; i += 1
        if i == j { break }
        nodes[j].next = nodes[i]; j -= 1
    }
    nodes[i].next = nil  // new tail
}
```

<p class="dsa-note">Easy to reason about; O(n) references.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Middle, reverse, weave" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> split at the middle, reverse the second half so its last node comes first, then weave the two halves one node at a time.</p>

<ol><li>slow / fast: slow = end of the first half.</li><li>second = slow.next; slow.next = nil; reverse second.</li><li>Weave: a → b → a.next …</li></ol>

```swift
func reorderList(_ head: ListNode?) {
    guard let head = head else { return }
    var slow = head, fast = head
    while let f = fast.next?.next { slow = slow.next!; fast = f }
    var second = slow.next  // split after the middle
    slow.next = nil
    var prev: ListNode? = nil  // reverse the second half
    while let n = second { second = n.next; n.next = prev; prev = n }
    var a: ListNode? = head, b = prev  // weave
    while let x = a, let y = b {
        let nextA = x.next, nextB = y.next
        x.next = y; y.next = nextA
        a = nextA; b = nextB
    }
}
```

<p class="dsa-note">The first half is the same length as the second or one longer, so weaving ends cleanly.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3 → 4 → 5</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Result</th></tr></thead><tbody><tr><td>Split</td><td class=mono>1 → 2 → 3 and 4 → 5</td></tr><tr><td>Reverse</td><td class=mono>5 → 4</td></tr><tr><td>Weave 1, 5</td><td class=mono>1 → 5 → 2 …</td></tr><tr class="hit"><td>Weave 2, 4</td><td class=mono>1 → 5 → 2 → 4 → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array</td><td>O(n)</td><td>O(n)</td><td>Easiest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Split + reverse + weave</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Alternate from both ends of a list → <b>middle, reverse the back half, merge</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 or 2 nodes · odd vs even length.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/middle-of-the-linked-list/">#876 Middle of the Linked List</a> · <a href="/notes/dsa/linked-list/reverse-linked-list/">#206 Reverse Linked List</a> · <a href="/notes/dsa/linked-list/merge-two-sorted-lists/">#21 Merge Two Sorted Lists</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>slow to the first half's end; cut; reverse second; weave x → y → x.next.</p></div></div>
