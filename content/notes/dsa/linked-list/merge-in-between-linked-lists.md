---
{
 "title": "Merge In Between Linked Lists",
 "lc": 1669,
 "difficulty": "Medium",
 "tags": [
  "Linked list",
  "Splice"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 9,
 "technique": "Find the two anchors, splice",
 "description": "Remove list1's nodes from index a to index b (0-based, inclusive) and put list2 in their place.",
 "problem": [
  "Remove list1's nodes from index a to index b (0-based, inclusive) and put list2 in their place.",
  "Like replacing a section of train track: find the rail before the gap and the rail after it, then fit the new section between them."
 ],
 "constraints": [
  "3 ≤ list1 length ≤ 10⁴; 1 ≤ a ≤ b &lt; length − 1.",
  "1 ≤ list2 length ≤ 10⁴."
 ],
 "example": "list1 = 10 → 1 → 13 → 6 → 9 → 5\na = 3, b = 4\nlist2 = 1000 → 1001 → 1002\n→ 10 → 1 → 13 → 1000 → 1001\n  → 1002 → 5",
 "exampleNote": "Indices 3 and 4 (6 and 9) are removed.",
 "approachCount": 2,
 "best": {
  "time": "O(n + m)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Rotate List",
  "url": "/notes/dsa/linked-list/rotate-list/"
 },
 "next": {
  "title": "Insert into a Sorted Circular Linked List",
  "url": "/notes/dsa/linked-list/insert-into-a-sorted-circular-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Values into arrays, rebuild" time="O(n + m)" space="O(n + m)" >}}
<p><b>Idea.</b> read both lists' values, splice the arrays, build a new list.</p>

<ol><li>v1[..&lt;a] + v2 + v1[(b + 1)...].</li><li>Build with a dummy tail.</li></ol>

```swift
func mergeInBetween(_ list1: ListNode?, _ a: Int, _ b: Int,
                    _ list2: ListNode?) -> ListNode? {
    func values(_ l: ListNode?) -> [Int] {
        var v: [Int] = [], c = l
        while let n = c { v.append(n.val); c = n.next }
        return v
    }
    let v1 = values(list1)
    let merged = Array(v1[..<a]) + values(list2) + v1[(b + 1)...]
    let dummy = ListNode(0)
    var tail = dummy
    for v in merged { tail.next = ListNode(v); tail = tail.next! }
    return dummy.next
}
```

<p class="dsa-note">Throws away every original node.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two anchors + list2's tail" time="O(n + m)" space="O(1)" >}}
<p><b>Idea.</b> you need three nodes: the one before index a, the one after index b, and list2's tail. Then two links do the splice.</p>

<ol><li>beforeA = walk a − 1 steps.</li><li>afterB = walk b − a + 1 more from beforeA.next.</li><li>tail2 = last node of list2.</li><li>beforeA.next = list2; tail2.next = afterB.</li></ol>

```swift
func mergeInBetween(_ list1: ListNode?, _ a: Int, _ b: Int,
                    _ list2: ListNode?) -> ListNode? {
    var beforeA = list1!
    for _ in 0..<(a - 1) { beforeA = beforeA.next! }
    var afterB = beforeA.next
    for _ in 0..<(b - a + 1) { afterB = afterB?.next }
    var tail2 = list2!
    while let next = tail2.next { tail2 = next }
    beforeA.next = list2
    tail2.next = afterB
    return list1
}
```

<p class="dsa-note">a ≥ 1 guarantees beforeA exists, so no dummy is needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Anchor</th><th>Found</th></tr></thead><tbody><tr><td>beforeA (index 2)</td><td>13</td></tr><tr><td>afterB (index 5)</td><td>5</td></tr><tr><td>tail2</td><td>1002</td></tr><tr class="hit"><td>Splice</td><td>13 → 1000 … 1002 → 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Arrays</td><td>O(n + m)</td><td>O(n + m)</td><td>Never needed</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Anchors + splice</td><td>O(n + m)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Replace a section of a list → find the node <b>before</b> and the node <b>after</b> the section, then two links.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>a == b (one node removed) · b = length − 2 · list2 of one node.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/reverse-linked-list-ii/">#92 Reverse Linked List II</a> · <a href="/notes/dsa/linked-list/add-two-numbers/">#2 Add Two Numbers</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>beforeA = node a − 1; afterB = node b + 1; beforeA.next = list2; list2Tail.next = afterB.</p></div></div>
