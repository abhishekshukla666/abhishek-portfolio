---
{
 "title": "Middle of the Linked List",
 "lc": 876,
 "difficulty": "Easy",
 "tags": [
  "Fast & slow",
  "Two pointers"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Fast and slow pointers",
 "weight": 17,
 "technique": "Fast moves 2, slow moves 1",
 "description": "Return the middle node; with two middles, return the second one.",
 "problem": [
  "Return the middle node; with two middles, return the second one.",
  "Two runners on a track, one twice as fast: when the fast one finishes, the slow one is halfway."
 ],
 "constraints": [
  "1 ≤ n ≤ 100."
 ],
 "example": "1 → 2 → 3 → 4 → 5      → node 3\n1 → 2 → 3 → 4 → 5 → 6  → node 4",
 "exampleNote": "Even length → the second of the two middles.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Add Two Numbers II",
  "url": "/notes/dsa/linked-list/add-two-numbers-ii/"
 },
 "next": {
  "title": "Happy Number",
  "url": "/notes/dsa/linked-list/happy-number/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Array of nodes" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> store every node, return nodes[count / 2].</p>

<ol><li>Append each node.</li><li>Return nodes[count / 2].</li></ol>

```swift
func middleNode(_ head: ListNode?) -> ListNode? {
    var nodes: [ListNode] = [], cur = head
    while let n = cur { nodes.append(n); cur = n.next }
    return nodes[nodes.count / 2]
}
```

<p class="dsa-note">Random access for the price of an array.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Count, then walk half" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> one pass to count n, a second to walk n / 2 steps.</p>

<ol><li>n = length.</li><li>Walk n / 2 steps from head.</li></ol>

```swift
func middleNode(_ head: ListNode?) -> ListNode? {
    var n = 0, cur = head
    while let node = cur { n += 1; cur = node.next }
    cur = head
    for _ in 0..<(n / 2) { cur = cur?.next }
    return cur
}
```

<p class="dsa-note">Two passes, no memory.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Slow and fast pointers" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> fast moves two steps for every one of slow's. When fast can't move two more, slow is at the middle.</p>

<ol><li>While fast and fast.next exist: slow += 1, fast += 2.</li><li>Return slow.</li></ol>

```swift
func middleNode(_ head: ListNode?) -> ListNode? {
    var slow = head, fast = head
    while fast?.next != nil {
        slow = slow?.next
        fast = fast?.next?.next
    }
    return slow
}
```

<p class="dsa-note">One pass; the same loop shape finds cycles and splits lists in half.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3 → 4 → 5 → 6</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>slow</th><th>fast</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>2</td><td>3</td></tr><tr><td>2</td><td>3</td><td>5</td></tr><tr class="hit"><td>3</td><td>4</td><td>nil → stop, return 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array</td><td>O(n)</td><td>O(n)</td><td>Random access</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Count + walk</td><td>O(n)</td><td>O(1)</td><td>Two passes</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Slow / fast</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Middle of a list, half of a list, or a cycle → <b>slow 1 step, fast 2 steps</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One node · two nodes (returns the second) · odd vs even.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/delete-the-middle-node-of-a-linked-list/">#2095 Delete the Middle Node</a> · <a href="/notes/dsa/linked-list/palindrome-linked-list/">#234 Palindrome Linked List</a> · <a href="/notes/dsa/linked-list/reorder-list/">#143 Reorder List</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>while fast?.next != nil { slow = slow.next; fast = fast.next.next }; return slow.</p></div></div>
