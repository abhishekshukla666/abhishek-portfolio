---
{
 "title": "Linked List Cycle II",
 "lc": 142,
 "difficulty": "Medium",
 "tags": [
  "Fast & slow",
  "Floyd",
  "Cycle entry"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Fast and slow pointers",
 "weight": 19,
 "technique": "Meet, then restart one pointer at head",
 "description": "Return the node where the cycle begins, or nil if there's no cycle. Don't modify the list.",
 "problem": [
  "Return the node where the cycle begins, or nil if there's no cycle. Don't modify the list.",
  "Two runners on a track shaped like the letter 6: after they meet on the loop, one restarts from the start line and both walk at the same speed; they meet again exactly where the loop begins."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴.",
  "Follow-up: O(1) memory."
 ],
 "example": "3 → 2 → 0 → -4\n    ↑         ↓\n    ← ← ← ← ← ←\n→ node 2\n\n1 → 2, tail → 1  → node 1",
 "exampleNote": "The answer is the node object, not its index or value.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Happy Number",
  "url": "/notes/dsa/linked-list/happy-number/"
 },
 "next": {
  "title": "Delete the Middle Node of a Linked List",
  "url": "/notes/dsa/linked-list/delete-the-middle-node-of-a-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set of visited nodes" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the first node you see twice is where the cycle starts.</p>

<ol><li>Walk; insert each node's ObjectIdentifier.</li><li>Already there → return it.</li></ol>

```swift
func detectCycle(_ head: ListNode?) -> ListNode? {
    var seen = Set<ObjectIdentifier>(), cur = head
    while let n = cur {
        if !seen.insert(ObjectIdentifier(n)).inserted { return n }
        cur = n.next
    }
    return nil
}
```

<p class="dsa-note">Simple, but uses O(n) memory.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Floyd: meet, then walk from head" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> slow and fast meet inside the cycle if there is one. Then move one pointer back to head and step both by one: they meet at the cycle's entry.</p>

<ol><li>slow += 1, fast += 2 until they meet (or fast ends: no cycle).</li><li>p = head; step p and slow together until p === slow.</li><li>Return p.</li></ol>

```swift
func detectCycle(_ head: ListNode?) -> ListNode? {
    var slow = head, fast = head
    while fast != nil && fast?.next != nil {
        slow = slow?.next
        fast = fast?.next?.next
        if slow === fast {  // met inside the cycle
            var p = head
            while p !== slow { p = p?.next; slow = slow?.next }
            return p  // the cycle's entry
        }
    }
    return nil
}
```

<p class="dsa-note">Compare with <code>===</code>: equal values are not the same node.</p><p class="dsa-why"><b>Why it works:</b> let a = distance head → entry, b = entry → meeting point, c = cycle length. Fast went twice as far: 2(a + b) = a + b + k·c, so a = k·c − b. Walking a more steps from the meeting point lands on the entry, which is also a steps from head.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>3 → 2 → 0 → −4 → (2)</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Phase</th><th>slow</th><th>fast</th></tr></thead><tbody><tr><td>Step 1</td><td class=mono>2</td><td class=mono>0</td></tr><tr><td>Step 2</td><td class=mono>0</td><td class=mono>2</td></tr><tr><td>Step 3</td><td class=mono>−4</td><td class=mono>−4 → met</td></tr><tr><td>Reset</td><td class=mono>p = 3, slow = −4</td><td class=mono></td></tr><tr class="hit"><td>Walk</td><td class=mono>p = 2, slow = 2</td><td class=mono>→ entry is node 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Visited set</td><td>O(n)</td><td>O(n)</td><td>Easiest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Floyd</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Find where a cycle <b>begins</b> → Floyd's meeting point, then one pointer from head at equal speed.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No cycle · cycle at the head · single node pointing to itself · empty.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#141 Linked List Cycle · <a href="/notes/dsa/cyclic-sort/find-the-duplicate-number/">#287 Find the Duplicate Number</a> · <a href="/notes/dsa/linked-list/happy-number/">#202 Happy Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Meet with slow / fast; p = head; step p and slow by one until equal; that's the entry.</p></div></div>
