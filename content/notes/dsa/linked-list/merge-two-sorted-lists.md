---
{
 "title": "Merge Two Sorted Lists",
 "lc": 21,
 "difficulty": "Easy",
 "tags": [
  "Linked list",
  "Dummy node",
  "Merge"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Merging and list arithmetic",
 "weight": 13,
 "technique": "Take the smaller head each time",
 "description": "Merge two sorted lists into one sorted list made of the original nodes. Return its head.",
 "problem": [
  "Merge two sorted lists into one sorted list made of the original nodes. Return its head.",
  "Like merging two sorted piles of exam papers: always take the top sheet that comes first."
 ],
 "constraints": [
  "0 ≤ lengths ≤ 50; both sorted ascending."
 ],
 "example": "1 → 2 → 4  +  1 → 3 → 4\n→ 1 → 1 → 2 → 3 → 4 → 4\n\n[] + 0  → 0",
 "exampleNote": "When one list runs out, the rest of the other is already sorted: attach it whole.",
 "approachCount": 3,
 "best": {
  "time": "O(n + m)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Copy List with Random Pointer",
  "url": "/notes/dsa/linked-list/copy-list-with-random-pointer/"
 },
 "next": {
  "title": "Intersection of Two Linked Lists",
  "url": "/notes/dsa/linked-list/intersection-of-two-linked-lists/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Collect, sort, rebuild" time="O((n + m) log(n + m))" space="O(n + m)" >}}
<p><b>Idea.</b> ignore that the inputs are sorted: dump all values, sort, build a new list.</p>

<ol><li>values of both lists.</li><li>sort, then build.</li></ol>

```swift
func mergeTwoLists(_ list1: ListNode?,
                   _ list2: ListNode?) -> ListNode? {
    var vals: [Int] = []
    for list in [list1, list2] {
        var cur = list
        while let n = cur { vals.append(n.val); cur = n.next }
    }
    let dummy = ListNode(0)
    var tail = dummy
    for v in vals.sorted() { tail.next = ListNode(v); tail = tail.next! }
    return dummy.next
}
```

<p class="dsa-note">Wastes the sortedness and allocates new nodes.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Recursion: smaller head + merge of the rest" time="O(n + m)" space="O(n + m) stack" >}}
<p><b>Idea.</b> the smaller head comes first; its next is the merge of everything else.</p>

<ol><li>Either empty → return the other.</li><li>a.val ≤ b.val → a.next = merge(a.next, b); return a.</li><li>Else the mirror.</li></ol>

```swift
func mergeTwoLists(_ list1: ListNode?,
                   _ list2: ListNode?) -> ListNode? {
    guard let a = list1 else { return list2 }
    guard let b = list2 else { return list1 }
    if a.val <= b.val {
        a.next = mergeTwoLists(a.next, b)
        return a
    }
    b.next = mergeTwoLists(a, b.next)
    return b
}
```

<p class="dsa-note">Elegant; one stack frame per node.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Dummy + tail, iteratively" time="O(n + m)" space="O(1)" >}}
<p><b>Idea.</b> a dummy head and a tail pointer. Attach the smaller of the two current nodes, advance that list, repeat; then attach the leftover list.</p>

<ol><li>While both exist: link the smaller, advance it and tail.</li><li>tail.next = whichever is left.</li></ol>

```swift
func mergeTwoLists(_ list1: ListNode?,
                   _ list2: ListNode?) -> ListNode? {
    let dummy = ListNode(0)
    var tail = dummy, a = list1, b = list2
    while let x = a, let y = b {
        if x.val <= y.val { tail.next = x; a = x.next }
        else { tail.next = y; b = y.next }
        tail = tail.next!
    }
    tail.next = a ?? b  // the rest is already sorted
    return dummy.next
}
```

<p class="dsa-note"><code>&lt;=</code> keeps equal values in their original order (stable).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 4</code> and <code>1 → 3 → 4</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>a</th><th>b</th><th>Take</th><th>Merged</th></tr></thead><tbody><tr><td>1</td><td>1</td><td>a's 1</td><td>1</td></tr><tr><td>2</td><td>1</td><td>b's 1</td><td>1 1</td></tr><tr><td>2</td><td>3</td><td>2</td><td>1 1 2</td></tr><tr><td>4</td><td>3</td><td>3</td><td>1 1 2 3</td></tr><tr><td>4</td><td>4</td><td>a's 4</td><td>1 1 2 3 4</td></tr><tr class="hit"><td>nil</td><td>4</td><td>rest</td><td>1 1 2 3 4 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort</td><td>O(N log N)</td><td>O(N)</td><td>Never needed</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Recursion</td><td>O(N)</td><td>O(N) stack</td><td>Shortest code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Iterative</td><td>O(N)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Two sorted sequences into one → <b>merge with a dummy and a tail</b>; attach the leftover at the end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One or both empty · equal values · one list much longer.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/merge-k-sorted-lists/">#23 Merge k Sorted Lists</a> · <a href="/notes/dsa/two-pointers/merge-sorted-array/">#88 Merge Sorted Array</a> · <a href="/notes/dsa/divide-and-conquer/sort-list/">#148 Sort List</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dummy, tail; link the smaller, advance; tail.next = a ?? b. O(n + m), O(1).</p></div></div>
