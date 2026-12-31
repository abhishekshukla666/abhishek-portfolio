---
{
 "title": "Insert into a Sorted Circular Linked List",
 "lc": 708,
 "difficulty": "Medium",
 "tags": [
  "Circular list",
  "Edge cases",
  "Premium"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 10,
 "technique": "Normal gap, wrap gap, or anywhere",
 "description": "A circular list is sorted ascending, but the node you're given can be anywhere in the circle. Insert insertVal so it stays sorted and return the given node",
 "problem": [
  "A circular list is sorted ascending, but the node you're given can be anywhere in the circle. Insert insertVal so it stays sorted and return the given node (or the new node if the list was empty).",
  "Three cases: x fits between two neighbours (prev ≤ x ≤ next); x is a new max or min, so it goes at the wrap point where values drop; or all values are equal, so anywhere works."
 ],
 "constraints": [
  "0 ≤ n ≤ 5 · 10⁴.",
  "Empty list → a one-node circle pointing to itself.",
  "LeetCode Premium problem."
 ],
 "example": "3 → 4 → 1 → (back to 3)\ninsertVal = 2\n→ 3 → 4 → 1 → 2 → (3)\n\n[] , 1 → 1 → (itself)",
 "exampleNote": "The given head is 3, not the smallest node.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Merge In Between Linked Lists",
  "url": "/notes/dsa/linked-list/merge-in-between-linked-lists/"
 },
 "next": {
  "title": "Flatten a Multilevel Doubly Linked List",
  "url": "/notes/dsa/linked-list/flatten-a-multilevel-doubly-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Find the wrap point, then insert as in a sorted list" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> walk until values drop (that node is the max, its next is the min). New max or min goes after the max; otherwise scan forward from the min like a normal sorted list.</p>

<ol><li>maxNode: walk while next.val ≥ val, stopping after one lap.</li><li>x ≥ max or x ≤ min → insert after maxNode.</li><li>Else from minNode, move while next.val &lt; x; insert there.</li></ol>

```swift
func insert(_ head: Node?, _ insertVal: Int) -> Node? {
    let node = Node(insertVal), x = insertVal
    guard let head = head else { node.next = node; return node }
    var maxNode = head  // last node before values drop
    while maxNode.next !== head && maxNode.val <= maxNode.next!.val {
        maxNode = maxNode.next!
    }
    let minNode = maxNode.next!
    var prev = maxNode  // new max or min goes after the max
    if x > maxNode.val == false && x < minNode.val == false {
        prev = minNode
        while prev.next!.val < x { prev = prev.next! }
    }
    node.next = prev.next
    prev.next = node
    return head
}
```

<p class="dsa-note">Two easy passes; the lap check covers the all-equal case.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One lap checking the three cases" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> look at each pair (prev, cur) around the circle once. Stop at a normal gap (prev ≤ x ≤ cur) or at the wrap gap (prev &gt; cur) when x is a new max or min. A full lap with no stop means all values are equal.</p>

<ol><li>prev = head, cur = head.next.</li><li>prev ≤ x ≤ cur → stop.</li><li>prev &gt; cur and (x ≥ prev or x ≤ cur) → stop.</li><li>Advance; stop after one lap.</li><li>Insert between prev and cur.</li></ol>

```swift
func insert(_ head: Node?, _ insertVal: Int) -> Node? {
    let node = Node(insertVal), x = insertVal
    guard let head = head else { node.next = node; return node }
    var prev = head, cur = head.next!
    repeat {
        if prev.val <= x && x <= cur.val { break }  // normal gap
        if prev.val > cur.val && (x >= prev.val || x <= cur.val) {
            break  // wrap gap: new max or new min
        }
        prev = cur; cur = cur.next!
    } while prev !== head  // one lap; all equal → anywhere
    prev.next = node
    node.next = cur
    return head
}
```

<p class="dsa-note">One pass, one insertion point, no special case afterwards.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>3 → 4 → 1 → (3)</code>, x = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>prev</th><th>cur</th><th>Normal gap?</th><th>Wrap gap?</th></tr></thead><tbody><tr><td>3</td><td class=mono>4</td><td class=mono>3 ≤ 2 ≤ 4? no</td><td class=mono>no</td></tr><tr><td>4</td><td class=mono>1</td><td class=mono>no</td><td class=mono>4 &gt; 1, but 2 is neither ≥ 4 nor ≤ 1</td></tr><tr class="hit"><td>1</td><td class=mono>3</td><td class=mono>1 ≤ 2 ≤ 3 ✓</td><td class=mono>→ insert: 1 → 2 → 3</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Wrap point first</td><td>O(n)</td><td>O(1)</td><td>Two simple passes</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One lap, 3 cases</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sorted <b>circular</b> list → handle the <b>wrap gap</b> (where values drop) and the all-equal lap explicitly.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty list · one node · all equal · new max · new min · duplicates of x.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#147 Insertion Sort List · <a href="/notes/dsa/linked-list/rotate-list/">#61 Rotate List</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Stop at prev ≤ x ≤ cur, or at prev &gt; cur with x ≥ prev or x ≤ cur, or after one lap; insert between prev and cur.</p></div></div>
