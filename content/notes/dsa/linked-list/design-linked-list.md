---
{
 "title": "Design Linked List",
 "lc": 707,
 "difficulty": "Medium",
 "tags": [
  "Design",
  "Sentinel",
  "Doubly linked"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Implementation",
 "weight": 1,
 "technique": "Sentinel node + size counter",
 "description": "Implement get(index), addAtHead, addAtTail, addAtIndex(index, val) and deleteAtIndex(index). Invalid indexes are ignored (get returns −1). Adding at index ",
 "problem": [
  "Implement <code>get(index)</code>, <code>addAtHead</code>, <code>addAtTail</code>, <code>addAtIndex(index, val)</code> and <code>deleteAtIndex(index)</code>. Invalid indexes are ignored (get returns −1). Adding at index == length appends.",
  "The point is the plumbing every later problem relies on: a sentinel (dummy) node removes the \"is this the head?\" special case."
 ],
 "constraints": [
  "0 ≤ index, val ≤ 1000; up to 2000 calls.",
  "Don't use the built-in list."
 ],
 "example": "addAtHead(1)     1\naddAtTail(3)     1 → 3\naddAtIndex(1, 2) 1 → 2 → 3\nget(1)           → 2\ndeleteAtIndex(1) 1 → 3\nget(1)           → 3",
 "exampleNote": "addAtIndex(length, v) appends; addAtIndex(length + 1, v) does nothing.",
 "approachCount": 3,
 "best": {
  "time": "O(min(i, n − i))",
  "space": "O(n)"
 },
 "prev": null,
 "next": {
  "title": "Remove Duplicates from Sorted List",
  "url": "/notes/dsa/linked-list/remove-duplicates-from-sorted-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Wrap a Swift array" time="O(n) insert / delete" space="O(n)" >}}
<p><b>Idea.</b> an array already supports every operation; inserting at the front shifts everything.</p>

<ol><li>Check bounds, then call insert / remove.</li></ol>

```swift
class MyLinkedList {
    private var a: [Int] = []

    func get(_ index: Int) -> Int {
        a.indices.contains(index) ? a[index] : -1
    }
    func addAtHead(_ val: Int) { a.insert(val, at: 0) }
    func addAtTail(_ val: Int) { a.append(val) }
    func addAtIndex(_ index: Int, _ val: Int) {
        if index <= a.count { a.insert(val, at: index) }
    }
    func deleteAtIndex(_ index: Int) {
        if a.indices.contains(index) { a.remove(at: index) }
    }
}
```

<p class="dsa-note">Passes, but it isn't a linked list: worth saying out loud in an real-world, then moving on.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Singly linked with a sentinel" time="O(index)" space="O(n)" >}}
<p><b>Idea.</b> a dummy node sits before index 0, so "the node before index i" always exists. Every operation finds that node, then rewires one link.</p>

<ol><li>node(before: i): walk i steps from the dummy.</li><li>Insert: prev.next = Node(val, prev.next).</li><li>Delete: prev.next = prev.next?.next.</li><li>Keep size for O(1) bounds checks.</li></ol>

```swift
class MyLinkedList {
    private final class Node {
        var val: Int, next: Node?
        init(_ val: Int, _ next: Node? = nil) {
            self.val = val; self.next = next
        }
    }
    private let dummy = Node(0)  // sits before index 0
    private var size = 0

    func get(_ index: Int) -> Int {
        guard index < size else { return -1 }
        return node(before: index).next!.val
    }
    func addAtHead(_ val: Int) { addAtIndex(0, val) }
    func addAtTail(_ val: Int) { addAtIndex(size, val) }
    func addAtIndex(_ index: Int, _ val: Int) {
        guard index <= size else { return }
        let prev = node(before: index)
        prev.next = Node(val, prev.next)
        size += 1
    }
    func deleteAtIndex(_ index: Int) {
        guard index < size else { return }
        let prev = node(before: index)
        prev.next = prev.next?.next
        size -= 1
    }
    private func node(before index: Int) -> Node {
        var cur = dummy
        for _ in 0..<index { cur = cur.next! }
        return cur
    }
}
```

<p class="dsa-note">Head and tail operations reuse addAtIndex, so there's one code path to get right.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Doubly linked, walk from the nearer end" time="O(min(i, n − i))" space="O(n)" >}}
<p><b>Idea.</b> head and tail sentinels plus prev links let you walk from whichever end is closer, and add at the tail in O(1).</p>

<ol><li>node(at: i): i &lt; size / 2 → forward from head; else back from tail (i == size gives tail).</li><li>Insert before node(at: i); delete node(at: i).</li></ol>

```swift
class MyLinkedList {
    private final class Node {
        var val: Int
        var next: Node?
        weak var prev: Node?  // weak: no retain cycle
        init(_ val: Int) { self.val = val }
    }
    private let head = Node(0), tail = Node(0)
    private var size = 0
    init() { head.next = tail; tail.prev = head }

    private func node(at i: Int) -> Node {  // i == size → tail
        var cur: Node
        if i < size / 2 {
            cur = head.next!
            for _ in 0..<i { cur = cur.next! }
        } else {
            cur = tail
            for _ in 0..<(size - i) { cur = cur.prev! }
        }
        return cur
    }
    func get(_ index: Int) -> Int {
        index < size ? node(at: index).val : -1
    }
    func addAtHead(_ val: Int) { addAtIndex(0, val) }
    func addAtTail(_ val: Int) { addAtIndex(size, val) }
    func addAtIndex(_ index: Int, _ val: Int) {
        guard index <= size else { return }
        let after = node(at: index), before = after.prev!
        let n = Node(val)
        n.prev = before; n.next = after
        before.next = n; after.prev = n
        size += 1
    }
    func deleteAtIndex(_ index: Int) {
        guard index < size else { return }
        let n = node(at: index)
        n.prev!.next = n.next; n.next!.prev = n.prev
        size -= 1
    }
}
```

<p class="dsa-note">Twice the links to update, half the walking.</p><p class="dsa-why"><b>Swift note:</b> with strong <code>prev</code> and <code>next</code>, every pair of neighbours keeps the other alive, so the list is never freed. Make one direction <code>weak</code>. (Indexes are never negative here, so only the upper bound is checked.)</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example calls · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>node(before:)</th><th>Rewire</th><th>List</th></tr></thead><tbody><tr><td>addAtHead(1)</td><td class=mono>dummy</td><td class=mono>dummy.next = 1</td><td class=mono>1</td></tr><tr><td>addAtTail(3)</td><td class=mono>node 1</td><td class=mono>1.next = 3</td><td class=mono>1 → 3</td></tr><tr><td>addAtIndex(1, 2)</td><td class=mono>node 1</td><td class=mono>1.next = 2 → 3</td><td class=mono>1 → 2 → 3</td></tr><tr class="hit"><td>deleteAtIndex(1)</td><td class=mono>node 1</td><td class=mono>1.next = 1.next.next</td><td class=mono>1 → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array</td><td>O(n) insert</td><td>O(n)</td><td>Not really a list</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Singly + sentinel</td><td>O(index)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Doubly + 2 sentinels</td><td>O(min(i, n − i))</td><td>O(n)</td><td>Fast tail ops</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Any list edit that might touch the head → start from a <b>dummy node</b> and find the node <i>before</i> the target.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Index == size (append) · index &gt; size (ignore) · delete the only node · get on empty.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/design-circular-deque/">#641 Design Circular Deque</a> · <a href="/notes/dsa/data-structure-design/lru-cache/">#146 LRU Cache</a> · #1206 Design Skiplist</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dummy before index 0; node(before: i); insert prev.next = Node(v, prev.next); delete prev.next = prev.next?.next; track size.</p></div></div>
