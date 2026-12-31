# Topic 19 · Heaps and Priority Queues (AlgoMaster AM-600, sub-topic layout). 21 problems.
import hp_a, hp_b

TOPIC = {
    "num": "19",
    "name": "Heaps and Priority Queues",
    "slug": "heaps",
    "lead": "A heap hands you the smallest (or largest) item in O(1) and takes inserts and removals in O(log n). Reach for one when you need the <b>best k</b>, the <b>middle</b> of a changing set, the next item across <b>k sorted lists</b>, or the best option that is <b>available right now</b>. Swift has no built-in heap, so every solution here uses a small <code>Heap&lt;T&gt;</code> struct that takes an ordering closure. Its full code is in problem 1: <code>Heap&lt;Int&gt;(by: &lt;)</code> is a min-heap, <code>(by: &gt;)</code> a max-heap.",
    "subtopics": [
        {"name": "Top K Elements",
         "spot": "\"k largest\", \"k most frequent\", \"k closest\", or the k-th of something.",
         "move": "keep a heap of size k whose top is the worst of the current k; push each item and pop when the size passes k.",
         "template": """// keep the k largest: min-heap
var h = Heap<Int>(by: <)
for x in a {
    h.push(x)
    if h.count > k { h.pop() }  // evict
}
// h.top = the k-th largest""",
         "ids": [p["id"] for p in hp_a.TOP_K]},
        {"name": "Two Heaps",
         "spot": "a median, or a set split into a lower and an upper part that both change.",
         "move": "max-heap for the lower half, min-heap for the upper half, sizes kept equal or the lower one bigger by one.",
         "template": """var low = Heap<Int>(by: >)   // lower half
var high = Heap<Int>(by: <)  // upper half
low.push(x)
high.push(low.pop()!)
if high.count > low.count {
    low.push(high.pop()!)
}
// median: low.top, or both tops / 2""",
         "ids": [p["id"] for p in hp_a.TWO_HEAPS]},
        {"name": "K-Way Merge",
         "spot": "several sorted lists (or rows of a sorted grid) and the next smallest across all of them.",
         "move": "seed the heap with each list's first element; pop the smallest and push the next element from the same list.",
         "template": """// (value, list, index), smallest first
var h = Heap<(Int, Int, Int)> { $0 < $1 }
for (i, l) in lists.enumerated() {
    h.push((l[0], i, 0))
}
while let t = h.pop() {
    let (i, j) = (t.1, t.2 + 1)
    if j < lists[i].count {
        h.push((lists[i][j], i, j))
    }
}""",
         "ids": [p["id"] for p in hp_a.K_WAY]},
        {"name": "Greedy + Heap Scheduling",
         "spot": "jobs or resources that become available over time, where you always want the best available one.",
         "move": "sort by when things become available, walk a pointer to unlock them into a heap, and pop the best. A second heap ordered by finish time tracks what is busy.",
         "template": """let order = jobs.indices.sorted {
    start[$0] < start[$1]
}
var h = Heap<Int>(by: >)  // unlocked
var j = 0
// at each decision time t:
while j < order.count,
      start[order[j]] <= t {
    h.push(value[order[j]]); j += 1
}
let best = h.pop()  // greedy pick""",
         "ids": [p["id"] for p in hp_b.SCHEDULING]},
    ],
}

PROBLEMS = hp_a.TOP_K + hp_a.TWO_HEAPS + hp_a.K_WAY + hp_b.SCHEDULING
