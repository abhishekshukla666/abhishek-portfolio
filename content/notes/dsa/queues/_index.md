---
{
 "title": "Queues",
 "layout": "dsa-chapter",
 "chapterNum": "14",
 "hue": "purple",
 "lead": "A queue serves things in arrival order: first in, first out. Use it for <b>simulations</b> (lines, rounds, time windows), <b>fixed-capacity buffers</b>, and, as a <b>monotonic deque</b>, for the max or min of a sliding window in O(1) per step. Swift has no built-in queue or deque, so these notes use an Array with a head index: pop front = <code>head += 1</code>, pop back = <code>removeLast()</code>. <code>removeFirst()</code> is O(n).",
 "subtopics": [
  {
   "name": "Queue simulation and design",
   "id": "queue-simulation-and-design",
   "count": 9
  },
  {
   "name": "Monotonic deque",
   "id": "monotonic-deque",
   "count": 7
  }
 ],
 "count": 16,
 "description": "A queue serves things in arrival order: first in, first out. Use it for simulations (lines, rounds, time windows), fixed-capacity buffers, and, as a monoto",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Queue simulation and design" id="queue-simulation-and-design" ids="number-of-recent-calls,moving-average-from-data-stream,time-needed-to-buy-tickets,reveal-cards-in-increasing-order,find-the-winner-of-the-circular-game,first-unique-number,design-circular-queue,design-circular-deque,number-of-people-aware-of-a-secret" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>lines, rounds, "the last T seconds", fixed-size buffers, or anything served in arrival order.</p></div><div><span class="t-label">Core move</span><p>append at the back, consume from the front with a head index, or use a ring buffer (head + count, indices mod capacity).</p></div></div>

```swift {title="Template"}
var q: [Int] = [], head = 0
q.append(x)              // enqueue
let front = q[head]      // peek
head += 1                // dequeue, O(1)
let size = q.count - head
// ring: buf[(head + count) % k]
```
{{< /pattern >}}

{{< pattern n="2" name="Monotonic deque" id="monotonic-deque" ids="longest-continuous-subarray-with-absolute-diff-limit,continuous-subarrays,find-the-most-competitive-subsequence,count-partitions-with-max-min-difference-at-most-k,sliding-window-maximum,shortest-subarray-with-sum-at-least-k,max-value-of-equation" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the max or min of a sliding window, or the best candidate within a distance.</p></div><div><span class="t-label">Core move</span><p>keep indices whose values stay sorted: pop the back when the new value beats it, pop the front when it leaves the window. The front is the answer.</p></div></div>

```swift {title="Template"}
for (i, x) in a.enumerated() {
    while q.count > head
          && a[q.last!] <= x {
        q.removeLast()
    }
    q.append(i)
    if q[head] <= i - k { head += 1 }
    // a[q[head]] = window max
}
```
{{< /pattern >}}
