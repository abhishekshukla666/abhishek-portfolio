---
{
 "title": "Odd Even Linked List",
 "lc": 328,
 "difficulty": "Medium",
 "tags": [
  "Linked list",
  "Two chains",
  "In place"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 6,
 "technique": "Weave odd and even chains",
 "description": "Group all nodes at odd positions (1st, 3rd, 5th…) first, then all nodes at even positions, keeping order within each group. Positions, not values.",
 "problem": [
  "Group all nodes at odd positions (1st, 3rd, 5th…) first, then all nodes at even positions, keeping order within each group. Positions, not values.",
  "Like dealing cards into two piles alternately, then stacking the second pile under the first."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴.",
  "O(1) extra space and O(n) time."
 ],
 "example": "1 → 2 → 3 → 4 → 5  → 1 → 3 → 5 → 2 → 4\n\n2 → 1 → 3 → 5 → 6 → 4 → 7\n→ 2 → 3 → 6 → 7 → 1 → 5 → 4",
 "exampleNote": "Position 1 is odd, so the head stays first.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Partition List",
  "url": "/notes/dsa/linked-list/partition-list/"
 },
 "next": {
  "title": "Swap Nodes in Pairs",
  "url": "/notes/dsa/linked-list/swap-nodes-in-pairs/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Array of nodes, relink in the new order" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> store the nodes, take indices 0, 2, 4… then 1, 3, 5…, and point each at the next.</p>

<ol><li>nodes = every node.</li><li>order = even indices + odd indices.</li><li>Link neighbours; last.next = nil.</li></ol>

```swift
func oddEvenList(_ head: ListNode?) -> ListNode? {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    let odd = stride(from: 0, to: nodes.count, by: 2)
    let even = stride(from: 1, to: nodes.count, by: 2)
    let order = (odd.map { $0 } + even.map { $0 }).map { nodes[$0] }
    for (a, b) in zip(order, order.dropFirst()) { a.next = b }
    order.last?.next = nil
    return order.first
}
```

<p class="dsa-note">Clear, but uses an array of n references.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two chains, then attach" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> odd and even pointers leapfrog: odd links to the node after even, then even links to the node after the new odd. At the end, attach the even chain after the last odd.</p>

<ol><li>odd = head, even = head.next; remember evenHead.</li><li>While even and even.next exist: odd.next = even.next; odd moves; even.next = odd.next; even moves.</li><li>odd.next = evenHead.</li></ol>

```swift
func oddEvenList(_ head: ListNode?) -> ListNode? {
    guard let head = head else { return nil }
    var odd = head, even = head.next
    let evenHead = even
    while let e = even, let nextOdd = e.next {
        odd.next = nextOdd; odd = nextOdd
        e.next = nextOdd.next; even = e.next
    }
    odd.next = evenHead
    return head
}
```

<p class="dsa-note">The loop condition guards both odd and even lengths.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3 → 4 → 5</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>odd chain</th><th>even chain</th></tr></thead><tbody><tr><td>Start</td><td>1</td><td>2</td></tr><tr><td>Leap</td><td>1 → 3</td><td>2 → 4</td></tr><tr><td>Leap</td><td>1 → 3 → 5</td><td>2 → 4 → nil</td></tr><tr class="hit"><td>Attach</td><td>1 → 3 → 5 → 2 → 4 ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array relink</td><td>O(n)</td><td>O(n)</td><td>Easy to verify</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two chains</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Regroup nodes by position → <b>two leapfrogging pointers</b> building two chains, then attach.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>0, 1 or 2 nodes · odd vs even length.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/partition-list/">#86 Partition List</a> · #725 Split Linked List in Parts · #2181 Merge Nodes in Between Zeros</p></div><div class="tk hue-green"><span class="num">In one line</span><p>odd.next = even.next; odd = odd.next; even.next = odd.next; even = even.next; finally odd.next = evenHead.</p></div></div>
