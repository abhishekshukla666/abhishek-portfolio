---
{
 "title": "Heaps and Priority Queues",
 "layout": "dsa-chapter",
 "chapterNum": "19",
 "hue": "green",
 "lead": "A heap hands you the smallest (or largest) item in O(1) and takes inserts and removals in O(log n). Reach for one when you need the <b>best k</b>, the <b>middle</b> of a changing set, the next item across <b>k sorted lists</b>, or the best option that is <b>available right now</b>. Swift has no built-in heap, so every solution here uses a small <code>Heap&lt;T&gt;</code> struct that takes an ordering closure. Its full code is in problem 1: <code>Heap&lt;Int&gt;(by: &lt;)</code> is a min-heap, <code>(by: &gt;)</code> a max-heap.",
 "subtopics": [
  {
   "name": "Top k elements",
   "id": "top-k-elements",
   "count": 5
  },
  {
   "name": "Two heaps",
   "id": "two-heaps",
   "count": 3
  },
  {
   "name": "K-Way merge",
   "id": "k-way-merge",
   "count": 4
  },
  {
   "name": "Greedy + heap scheduling",
   "id": "greedy-heap-scheduling",
   "count": 9
  }
 ],
 "count": 21,
 "description": "A heap hands you the smallest (or largest) item in O(1) and takes inserts and removals in O(log n). Reach for one when you need the best k, the middle of a",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Top k elements" id="top-k-elements" ids="last-stone-weight,kth-largest-element-in-a-stream,top-k-frequent-elements,top-k-frequent-words,k-closest-points-to-origin" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>"k largest", "k most frequent", "k closest", or the k-th of something.</p></div><div><span class="t-label">Core move</span><p>keep a heap of size k whose top is the worst of the current k; push each item and pop when the size passes k.</p></div></div>

```swift {title="Template"}
// keep the k largest: min-heap
var h = Heap<Int>(by: <)
for x in a {
    h.push(x)
    if h.count > k { h.pop() }  // evict
}
// h.top = the k-th largest
```
{{< /pattern >}}

{{< pattern n="2" name="Two heaps" id="two-heaps" ids="find-median-from-data-stream,sliding-window-median,ipo" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a median, or a set split into a lower and an upper part that both change.</p></div><div><span class="t-label">Core move</span><p>max-heap for the lower half, min-heap for the upper half, sizes kept equal or the lower one bigger by one.</p></div></div>

```swift {title="Template"}
var low = Heap<Int>(by: >)   // lower half
var high = Heap<Int>(by: <)  // upper half
low.push(x)
high.push(low.pop()!)
if high.count > low.count {
    low.push(high.pop()!)
}
// median: low.top, or both tops / 2
```
{{< /pattern >}}

{{< pattern n="3" name="K-Way merge" id="k-way-merge" ids="kth-smallest-element-in-a-sorted-matrix,find-k-pairs-with-smallest-sums,merge-k-sorted-lists,smallest-range-covering-elements-from-k-lists" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>several sorted lists (or rows of a sorted grid) and the next smallest across all of them.</p></div><div><span class="t-label">Core move</span><p>seed the heap with each list's first element; pop the smallest and push the next element from the same list.</p></div></div>

```swift {title="Template"}
// (value, list, index), smallest first
var h = Heap<(Int, Int, Int)> { $0 < $1 }
for (i, l) in lists.enumerated() {
    h.push((l[0], i, 0))
}
while let t = h.pop() {
    let (i, j) = (t.1, t.2 + 1)
    if j < lists[i].count {
        h.push((lists[i][j], i, j))
    }
}
```
{{< /pattern >}}

{{< pattern n="4" name="Greedy + heap scheduling" id="greedy-heap-scheduling" ids="task-scheduler,reorganize-string,longest-happy-string,single-threaded-cpu,process-tasks-using-servers,minimum-cost-to-connect-sticks,furthest-building-you-can-reach,maximum-performance-of-a-team,minimum-cost-to-hire-k-workers" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>jobs or resources that become available over time, where you always want the best available one.</p></div><div><span class="t-label">Core move</span><p>sort by when things become available, walk a pointer to unlock them into a heap, and pop the best. A second heap ordered by finish time tracks what is busy.</p></div></div>

```swift {title="Template"}
let order = jobs.indices.sorted {
    start[$0] < start[$1]
}
var h = Heap<Int>(by: >)  // unlocked
var j = 0
// at each decision time t:
while j < order.count,
      start[order[j]] <= t {
    h.push(value[order[j]]); j += 1
}
let best = h.pop()  // greedy pick
```
{{< /pattern >}}
