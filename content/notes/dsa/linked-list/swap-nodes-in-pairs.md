---
{
 "title": "Swap Nodes in Pairs",
 "lc": 24,
 "difficulty": "Medium",
 "tags": [
  "Linked list",
  "Dummy node",
  "Recursion"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 7,
 "technique": "prev → b → a → rest",
 "description": "Swap every two adjacent nodes and return the new head. Swap the nodes themselves, not their values.",
 "problem": [
  "Swap every two adjacent nodes and return the new head. Swap the nodes themselves, not their values.",
  "Like partners in a line swapping places pair by pair; an odd one out at the end stays."
 ],
 "constraints": [
  "0 ≤ n ≤ 100."
 ],
 "example": "1 → 2 → 3 → 4  → 2 → 1 → 4 → 3\n1 → 2 → 3      → 2 → 1 → 3\n[]             → []",
 "exampleNote": "The second node becomes the new head.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Odd Even Linked List",
  "url": "/notes/dsa/linked-list/odd-even-linked-list/"
 },
 "next": {
  "title": "Rotate List",
  "url": "/notes/dsa/linked-list/rotate-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Array of nodes: swap, relink" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> put the nodes in an array, swap neighbours in the array, then rebuild the links.</p>

<ol><li>swapAt(i, i + 1) for i = 0, 2, 4…</li><li>Link neighbours; last.next = nil.</li></ol>

```swift
func swapPairs(_ head: ListNode?) -> ListNode? {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    for i in stride(from: 0, to: nodes.count - 1, by: 2) {
        nodes.swapAt(i, i + 1)
    }
    for (a, b) in zip(nodes, nodes.dropFirst()) { a.next = b }
    nodes.last?.next = nil
    return nodes.first
}
```

<p class="dsa-note">Moves nodes, not values, but needs O(n) extra.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Recursion: swap one pair, recurse on the rest" time="O(n)" space="O(n) stack" >}}
<p><b>Idea.</b> the second node becomes the new head; the first node points at the swapped rest of the list.</p>

<ol><li>Fewer than 2 nodes → return head.</li><li>first.next = swapPairs(second.next).</li><li>second.next = first; return second.</li></ol>

```swift
func swapPairs(_ head: ListNode?) -> ListNode? {
    guard let first = head, let second = first.next else {
        return head
    }
    first.next = swapPairs(second.next)
    second.next = first
    return second
}
```

<p class="dsa-note">Short and clear; uses one stack frame per pair.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Dummy + three pointer moves per pair" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> prev sits before the pair (a, b). Three assignments turn prev → a → b → rest into prev → b → a → rest; then a is the node before the next pair.</p>

<ol><li>a.next = b.next.</li><li>b.next = a.</li><li>prev.next = b; prev = a.</li></ol>

```swift
func swapPairs(_ head: ListNode?) -> ListNode? {
    let dummy = ListNode(0, head)
    var prev = dummy
    while let a = prev.next, let b = a.next {
        a.next = b.next  // a points past the pair
        b.next = a
        prev.next = b
        prev = a  // a is now the pair's tail
    }
    return dummy.next
}
```

<p class="dsa-note">Do the assignments in this order and no link is lost.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3 → 4</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>prev</th><th>Pair</th><th>After the three moves</th><th>prev =</th></tr></thead><tbody><tr><td>dummy</td><td>(1, 2)</td><td>dummy → 2 → 1 → 3 → 4</td><td>1</td></tr><tr><td>1</td><td>(3, 4)</td><td>… 1 → 4 → 3 → nil</td><td>3</td></tr><tr class="hit"><td>3</td><td>none</td><td>stop: 2 → 1 → 4 → 3 ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array relink</td><td>O(n)</td><td>O(n)</td><td>Quick check</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Recursion</td><td>O(n)</td><td>O(n) stack</td><td>Cleanest code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Iterative dummy</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rewire a fixed-size group at a time → <b>prev before the group</b>, a few ordered assignments, then move prev to the group's new tail.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>0 or 1 node · odd length (last stays).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/reverse-nodes-in-k-group/">#25 Reverse Nodes in k-Group</a> · #1721 Swapping Nodes in a Linked List</p></div><div class="tk hue-green"><span class="num">In one line</span><p>a.next = b.next; b.next = a; prev.next = b; prev = a.</p></div></div>
