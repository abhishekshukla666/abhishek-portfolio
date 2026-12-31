---
{
 "title": "Rotate List",
 "lc": 61,
 "difficulty": "Medium",
 "tags": [
  "Linked list",
  "Ring",
  "k % n"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 8,
 "technique": "Close the ring, cut it",
 "description": "Rotate the list to the right by k places: the last k nodes move to the front.",
 "problem": [
  "Rotate the list to the right by k places: the last k nodes move to the front.",
  "Like a necklace: join the ends into a circle, turn it, and cut it at a new spot."
 ],
 "constraints": [
  "0 ≤ n ≤ 500; 0 ≤ k ≤ 2 · 10⁹.",
  "k can be far bigger than n, so use k % n."
 ],
 "example": "1 → 2 → 3 → 4 → 5, k = 2\n→ 4 → 5 → 1 → 2 → 3\n\n0 → 1 → 2, k = 4 → 2 → 0 → 1",
 "exampleNote": "k = 4 on 3 nodes is the same as k = 1.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Swap Nodes in Pairs",
  "url": "/notes/dsa/linked-list/swap-nodes-in-pairs/"
 },
 "next": {
  "title": "Merge In Between Linked Lists",
  "url": "/notes/dsa/linked-list/merge-in-between-linked-lists/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Move the last node to the front, k % n times" time="O(n · (k % n))" space="O(1)" >}}
<p><b>Idea.</b> one rotation = detach the tail, put it in front. Repeat.</p>

<ol><li>n = length; k %= n.</li><li>Each round: find the second-to-last, cut, link the old tail to the head.</li></ol>

```swift
func rotateRight(_ head: ListNode?, _ k: Int) -> ListNode? {
    guard head?.next != nil else { return head }
    var n = 0, cur = head
    while let node = cur { n += 1; cur = node.next }
    var head = head!
    for _ in 0..<(k % n) {  // last node to the front
        var prev = head
        while let next = prev.next, next.next != nil {
            prev = next
        }
        let last = prev.next!
        prev.next = nil
        last.next = head
        head = last
    }
    return head
}
```

<p class="dsa-note">Up to n − 1 rounds of O(n): O(n²).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Close into a ring, cut at n − k % n" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> find the tail and the length. The new tail is node n − k % n − 1 (0-based); the node after it is the new head. Link the old tail to the old head, then cut.</p>

<ol><li>Walk to the tail, counting n.</li><li>steps = k % n; 0 → unchanged.</li><li>Walk n − steps − 1 to the new tail.</li><li>newHead = newTail.next; newTail.next = nil; tail.next = head.</li></ol>

```swift
func rotateRight(_ head: ListNode?, _ k: Int) -> ListNode? {
    guard let head = head, head.next != nil else { return head }
    var n = 1, tail = head
    while let next = tail.next { tail = next; n += 1 }
    let steps = k % n
    if steps == 0 { return head }
    var newTail = head
    for _ in 0..<(n - steps - 1) { newTail = newTail.next! }
    let newHead = newTail.next
    newTail.next = nil
    tail.next = head  // old tail → old head
    return newHead
}
```

<p class="dsa-note">Two walks, no repeated work.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3 → 4 → 5</code>, k = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Value</th></tr></thead><tbody><tr><td>n, tail</td><td class=mono>5, node 5</td></tr><tr><td>steps = k % n</td><td class=mono>2</td></tr><tr><td>newTail (walk 5 − 2 − 1 = 2)</td><td class=mono>node 3</td></tr><tr><td>Cut + link</td><td class=mono>3.next = nil; 5.next = 1</td></tr><tr class="hit"><td>Result</td><td class=mono>4 → 5 → 1 → 2 → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>k % n single moves</td><td>O(n²)</td><td>O(1)</td><td>First idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Ring + cut</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rotate a list by k → <b>k % n</b>, then cut at length − k.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty or one node · k == 0 · k multiple of n · k &gt; n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/rotate-array/">#189 Rotate Array</a> · <a href="/notes/dsa/arrays-and-strings-basics/rotate-string/">#796 Rotate String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Count n and find tail; s = k % n; new tail at index n − s − 1; cut, tail.next = head.</p></div></div>
