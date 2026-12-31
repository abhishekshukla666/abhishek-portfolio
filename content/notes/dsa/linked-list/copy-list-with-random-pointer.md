---
{
 "title": "Copy List with Random Pointer",
 "lc": 138,
 "difficulty": "Medium",
 "tags": [
  "Deep copy",
  "Hash map",
  "Interleave"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 12,
 "technique": "Map old → new, or weave copies in",
 "description": "Each node has next and a random pointer (to any node or nil). Return a deep copy: brand-new nodes whose next and random point to the corresponding new node",
 "problem": [
  "Each node has next and a random pointer (to any node or nil). Return a deep copy: brand-new nodes whose next and random point to the corresponding new nodes.",
  "The hard part: a random pointer can point forward to a node you haven't copied yet. So you need a way to find \"the copy of node X\" at any time."
 ],
 "constraints": [
  "0 ≤ n ≤ 1000.",
  "The original list must be left unchanged."
 ],
 "example": "nodes [val, random index]:\n[[7, nil], [13, 0], [11, 4],\n [10, 2], [1, 0]]\n→ the same shape, all new nodes",
 "exampleNote": "No pointer in the copy may point back into the original list.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Flatten a Multilevel Doubly Linked List",
  "url": "/notes/dsa/linked-list/flatten-a-multilevel-doubly-linked-list/"
 },
 "next": {
  "title": "Merge Two Sorted Lists",
  "url": "/notes/dsa/linked-list/merge-two-sorted-lists/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dictionary: original → copy" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> pass 1 creates a copy for every node. Pass 2 fills each copy's next and random by looking up the copies of the original's targets.</p>

<ol><li>copy[id(n)] = Node(n.val).</li><li>c.next = copy of n.next; c.random = copy of n.random.</li></ol>

```swift
func copyRandomList(_ head: Node?) -> Node? {
    var copy: [ObjectIdentifier: Node] = [:]
    func of(_ n: Node?) -> Node? { n.map { copy[ObjectIdentifier($0)]! } }
    var cur = head
    while let n = cur {
        copy[ObjectIdentifier(n)] = Node(n.val)
        cur = n.next
    }
    cur = head
    while let n = cur {
        let c = of(n)!
        c.next = of(n.next)
        c.random = of(n.random)
        cur = n.next
    }
    return of(head)
}
```

<p class="dsa-note">Clear and standard. Classes aren't Hashable by default, so key by ObjectIdentifier.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Weave copies in, set randoms, unweave" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> put each copy right after its original: A → A' → B → B'. Now "the copy of X" is simply X.next, so A'.random = A.random.next. Finally split the two lists apart, restoring the original.</p>

<ol><li>Insert a copy after every node.</li><li>copy.random = original.random?.next.</li><li>Unzip: original.next = copy.next; append copy to the result.</li></ol>

```swift
func copyRandomList(_ head: Node?) -> Node? {
    var cur = head
    while let n = cur {  // A → A' → B → B' …
        let c = Node(n.val)
        c.next = n.next; n.next = c
        cur = c.next
    }
    cur = head
    while let n = cur {  // copy of X is X.next
        n.next!.random = n.random?.next
        cur = n.next!.next
    }
    let dummy = Node(0)
    var tail = dummy
    cur = head
    while let n = cur {  // unzip, restoring the original
        let c = n.next!
        n.next = c.next
        tail.next = c; tail = c
        cur = n.next
    }
    return dummy.next
}
```

<p class="dsa-note">The list's own shape replaces the dictionary.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>A(7) → B(13)</code>, B.random = A · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pass</th><th>List</th></tr></thead><tbody><tr><td>Weave</td><td class=mono>A → A' → B → B'</td></tr><tr><td>Randoms</td><td class=mono>B'.random = B.random.next = A'</td></tr><tr class="hit"><td>Unzip</td><td class=mono>A → B and A' → B' ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Dictionary</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Weave</td><td>O(n)</td><td>O(1) extra</td><td>Space follow-up</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Deep copy of a pointer structure → <b>map old → new</b> (or keep each copy next to its original).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty list · random = nil · random = self · random pointing forward.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/clone-graph/">#133 Clone Graph</a> · #1485 Clone Binary Tree With Random Pointer</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Weave A → A' → B → B'; A'.random = A.random?.next; unzip. Or a dictionary keyed by ObjectIdentifier.</p></div></div>
