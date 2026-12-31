---
{
 "title": "Intersection of Two Linked Lists",
 "lc": 160,
 "difficulty": "Easy",
 "tags": [
  "Two pointers",
  "Identity",
  "Switch heads"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Merging and list arithmetic",
 "weight": 14,
 "technique": "Walk A then B, and B then A",
 "description": "Two lists may merge into one shared tail. Return the first shared node (the same object, not just an equal value), or nil.",
 "problem": [
  "Two lists may merge into one shared tail. Return the first shared node (the same object, not just an equal value), or nil.",
  "Two people walking routes of different lengths that join: if each walks their own route and then the other's, they've both covered the same distance when they reach the junction."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 3 · 10⁴.",
  "No cycles; the lists must be unchanged.",
  "Follow-up: O(n + m) time, O(1) space."
 ],
 "example": "A: 4 → 1 ↘\n          8 → 4 → 5\nB: 5 → 6 → 1 ↗\n→ node 8",
 "exampleNote": "A's 1 and B's 1 are different nodes with equal values; the answer is the shared node 8.",
 "approachCount": 3,
 "best": {
  "time": "O(n + m)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Merge Two Sorted Lists",
  "url": "/notes/dsa/linked-list/merge-two-sorted-lists/"
 },
 "next": {
  "title": "Add Two Numbers",
  "url": "/notes/dsa/linked-list/add-two-numbers/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare every pair of nodes" time="O(n · m)" space="O(1)" >}}
<p><b>Idea.</b> for each node of A, scan B for the very same object (<code>===</code>).</p>

<ol><li>For a in A: for b in B: a === b → return a.</li></ol>

```swift
func getIntersectionNode(_ headA: ListNode?,
                         _ headB: ListNode?) -> ListNode? {
    var a = headA
    while let x = a {
        var b = headB
        while let y = b {
            if x === y { return x }
            b = y.next
        }
        a = x.next
    }
    return nil
}
```

<p class="dsa-note">9 · 10⁸ checks at the limits.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Set of A's nodes" time="O(n + m)" space="O(n)" >}}
<p><b>Idea.</b> remember every node of A by identity; the first node of B that's in the set is the junction.</p>

<ol><li>Insert ObjectIdentifier of each A node.</li><li>Walk B; first hit → return.</li></ol>

```swift
func getIntersectionNode(_ headA: ListNode?,
                         _ headB: ListNode?) -> ListNode? {
    var seen = Set<ObjectIdentifier>(), cur = headA
    while let n = cur { seen.insert(ObjectIdentifier(n)); cur = n.next }
    cur = headB
    while let n = cur {
        if seen.contains(ObjectIdentifier(n)) { return n }
        cur = n.next
    }
    return nil
}
```

<p class="dsa-note">Linear, but stores all of A.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two pointers that switch lists" time="O(n + m)" space="O(1)" >}}
<p><b>Idea.</b> pointer a walks A then B; pointer b walks B then A. Both travel lenA + lenB, so they line up: they meet at the junction, or both reach nil together if there isn't one.</p>

<ol><li>While a !== b: a = a == nil ? headB : a.next.</li><li>Same for b with headA.</li><li>Return a.</li></ol>

```swift
func getIntersectionNode(_ headA: ListNode?,
                         _ headB: ListNode?) -> ListNode? {
    var a = headA, b = headB
    while a !== b {
        a = a == nil ? headB : a?.next
        b = b == nil ? headA : b?.next
    }
    return a  // junction, or nil after lenA + lenB steps
}
```

<p class="dsa-note">No length counting needed: switching heads cancels the difference.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example (A has 5 nodes, B has 6) · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>a</th><th>b</th></tr></thead><tbody><tr><td>0…4</td><td class=mono>4 1 8 4 5</td><td class=mono>5 6 1 8 4</td></tr><tr><td>5</td><td class=mono>nil → switch</td><td class=mono>5</td></tr><tr><td>6</td><td class=mono>5 (B's head)</td><td class=mono>nil → switch</td></tr><tr><td>7</td><td class=mono>6</td><td class=mono>4 (A's head)</td></tr><tr><td>8</td><td class=mono>1</td><td class=mono>1 (different nodes)</td></tr><tr class="hit"><td>9</td><td class=mono>8</td><td class=mono>8 → same node ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n · m)</td><td>O(1)</td><td>Tiny lists</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Set</td><td>O(n + m)</td><td>O(n)</td><td>Simple linear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Switch heads</td><td>O(n + m)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Two lists of different lengths that may join → <b>walk A + B and B + A</b>: equal total distance.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No intersection (both hit nil) · intersect at a head · equal lengths.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#141 Linked List Cycle · #1650 Lowest Common Ancestor of a Binary Tree III</p></div><div class="tk hue-green"><span class="num">In one line</span><p>a = a == nil ? headB : a.next; b likewise with headA; loop until a === b.</p></div></div>
