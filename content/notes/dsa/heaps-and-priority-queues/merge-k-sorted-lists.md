---
{
 "title": "Merge k Sorted Lists",
 "lc": 23,
 "difficulty": "Hard",
 "tags": [
  "K-way merge",
  "Linked list",
  "Divide and conquer"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "K-Way merge",
 "weight": 11,
 "technique": "Heap of heads, or merge in pairs",
 "description": "Merge k sorted linked lists into one sorted linked list and return its head.",
 "problem": [
  "Merge k sorted linked lists into one sorted linked list and return its head.",
  "The next node of the result is always the smallest of the k current heads. A min-heap of heads finds it in O(log k). Merging lists in pairs, like merge sort's merge step, also gets O(N log k)."
 ],
 "constraints": [
  "0 ≤ k ≤ 10⁴; up to 10⁴ nodes in total; each list is sorted."
 ],
 "example": "[[1, 4, 5], [1, 3, 4], [2, 6]]\n→ [1, 1, 2, 3, 4, 4, 5, 6]\n[] → []\n[[]] → []",
 "exampleNote": "N = total nodes, k = number of lists.",
 "approachCount": 3,
 "best": {
  "time": "O(N log k)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find K Pairs with Smallest Sums",
  "url": "/notes/dsa/heaps-and-priority-queues/find-k-pairs-with-smallest-sums/"
 },
 "next": {
  "title": "Smallest Range Covering Elements from K Lists",
  "url": "/notes/dsa/heaps-and-priority-queues/smallest-range-covering-elements-from-k-lists/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Collect, sort, rebuild" time="O(N log N)" space="O(N)" >}}
<p><b>Idea.</b> read every value, sort, and build a fresh list.</p>

<ol><li>Walk each list into vals.</li><li>Sort.</li><li>Build new nodes behind a dummy.</li></ol>

```swift
func mergeKLists(_ lists: [ListNode?]) -> ListNode? {
    var vals: [Int] = []
    for var node in lists {
        while let n = node { vals.append(n.val); node = n.next }
    }
    let dummy = ListNode(0)
    var tail = dummy
    for v in vals.sorted() {
        tail.next = ListNode(v); tail = tail.next!
    }
    return dummy.next
}
```

<p class="dsa-note">Ignores that the lists are already sorted, and allocates N new nodes.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Min-heap of the current heads" time="O(N log k)" space="O(k)" >}}
<p><b>Idea.</b> the heap holds one node per non-empty list. Pop the smallest, link it, push its next.</p>

<ol><li>Push every non-nil head.</li><li>Pop → tail.next = node.</li><li>node.next exists → push it.</li></ol>

```swift
func mergeKLists(_ lists: [ListNode?]) -> ListNode? {
    var h = Heap<ListNode> { $0.val < $1.val }
    for case let node? in lists { h.push(node) }
    let dummy = ListNode(0)
    var tail = dummy
    while let node = h.pop() {
        tail.next = node; tail = node
        if let next = node.next { h.push(next) }
    }
    return dummy.next
}
```

<p class="dsa-note">Relinks existing nodes; no new allocations.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Merge in pairs (divide and conquer)" time="O(N log k)" space="O(1)" >}}
<p><b>Idea.</b> merge lists 0+1, 2+3, …, then 0+2, 4+6, …, doubling the step. Every node takes part in log k merges.</p>

<ol><li>step = 1.</li><li>For i in stride(0, count − step, 2 · step): lists[i] = merge(lists[i], lists[i + step]).</li><li>step *= 2; answer in lists[0].</li></ol>

```swift
func mergeKLists(_ lists: [ListNode?]) -> ListNode? {
    guard !lists.isEmpty else { return nil }
    var lists = lists, step = 1
    while step < lists.count {
        for i in stride(from: 0, to: lists.count - step,
                        by: 2 * step) {
            lists[i] = merge(lists[i], lists[i + step])
        }
        step *= 2
    }
    return lists[0]
}

private func merge(_ a: ListNode?, _ b: ListNode?) -> ListNode? {
    let dummy = ListNode(0)
    var tail = dummy, a = a, b = b
    while let x = a, let y = b {
        if x.val <= y.val { tail.next = x; a = x.next }
        else { tail.next = y; b = y.next }
        tail = tail.next!
    }
    tail.next = a ?? b
    return dummy.next
}
```

<p class="dsa-note">Iterative, so no recursion stack.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">a = 1 4 5, b = 1 3 4, c = 2 6 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Heap</th><th>Pop</th><th>Push</th><th>Result so far</th></tr></thead><tbody><tr><td>1a 1b 2c</td><td>1a</td><td>4a</td><td>1</td></tr><tr><td>1b 2c 4a</td><td>1b</td><td>3b</td><td>1 1</td></tr><tr><td>2c 3b 4a</td><td>2c</td><td>6c</td><td>1 1 2</td></tr><tr><td>3b 4a 6c</td><td>3b</td><td>4b</td><td>1 1 2 3</td></tr><tr class="hit"><td>4a 4b 6c</td><td>4a, 4b, 5a, 6c</td><td>5a</td><td>… 4 4 5 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort all values</td><td>O(N log N)</td><td>O(N)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Heap of heads</td><td>O(N log k)</td><td>O(k)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Pairwise merge</td><td>O(N log k)</td><td>O(1)</td><td>No heap needed</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Merge k sorted sequences → <b>min-heap of heads</b> (or pairwise merge, log k rounds).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty array · empty lists inside · one list · equal values across lists.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/merge-two-sorted-lists/">#21 Merge Two Sorted Lists</a> · <a href="/notes/dsa/heaps-and-priority-queues/kth-smallest-element-in-a-sorted-matrix/">#378 Kth Smallest Element in a Sorted Matrix</a> · <a href="/notes/dsa/heaps-and-priority-queues/smallest-range-covering-elements-from-k-lists/">#632 Smallest Range Covering Elements from K Lists</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>push heads; pop smallest → link; push its next; dummy.next.</p></div></div>
