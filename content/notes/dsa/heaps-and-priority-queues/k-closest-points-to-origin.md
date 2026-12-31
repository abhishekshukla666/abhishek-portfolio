---
{
 "title": "K Closest Points to Origin",
 "lc": 973,
 "difficulty": "Medium",
 "tags": [
  "Max-heap of size k",
  "Quickselect"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Top k elements",
 "weight": 5,
 "technique": "Compare squared distances, never sqrt",
 "description": "Return the k points closest to (0, 0), in any order. Distance is Euclidean; the answer is unique.",
 "problem": [
  "Return the k points closest to (0, 0), in any order. Distance is Euclidean; the answer is unique.",
  "Only the order of distances matters, so compare x² + y² and skip the square root. Keeping the k closest means evicting the farthest, so a max-heap of size k."
 ],
 "constraints": [
  "1 ≤ k ≤ points.length ≤ 10⁴; −10⁴ ≤ x, y ≤ 10⁴."
 ],
 "example": "[[1, 3], [-2, 2]], k = 1\n→ [[-2, 2]]\n[[3, 3], [5, -1], [-2, 4]], k = 2\n→ [[3, 3], [-2, 4]]",
 "exampleNote": "Squared distances in the second: 18, 26, 20.",
 "approachCount": 3,
 "best": {
  "time": "O(n) avg",
  "space": "O(n)"
 },
 "prev": {
  "title": "Top K Frequent Words",
  "url": "/notes/dsa/heaps-and-priority-queues/top-k-frequent-words/"
 },
 "next": {
  "title": "Find Median from Data Stream",
  "url": "/notes/dsa/heaps-and-priority-queues/find-median-from-data-stream/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort by distance" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sort all points by x² + y² and take the first k.</p>

<ol><li>Sort with d(p) = x² + y².</li><li>Return the first k.</li></ol>

```swift
func kClosest(_ points: [[Int]], _ k: Int) -> [[Int]] {
    Array(points.sorted { d($0) < d($1) }.prefix(k))
}

private func d(_ p: [Int]) -> Int { p[0] * p[0] + p[1] * p[1] }
```

<p class="dsa-note">Sorts points that will never be returned.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Max-heap of the k closest" time="O(n log k)" space="O(k)" >}}
<p><b>Idea.</b> the farthest of the current k sits on top; when a closer point arrives and the heap exceeds k, the farthest leaves.</p>

<ol><li>Push p.</li><li>count &gt; k → pop (the farthest).</li><li>Return what's left.</li></ol>

```swift
func kClosest(_ points: [[Int]], _ k: Int) -> [[Int]] {
    var h = Heap<[Int]> { d($0) > d($1) }  // farthest on top
    for p in points {
        h.push(p)
        if h.count > k { h.pop() }
    }
    var out: [[Int]] = []
    while let p = h.pop() { out.append(p) }
    return out
}
```

<p class="dsa-note">Works on a stream of points too.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Quickselect on distance" time="O(n) avg" space="O(n)" >}}
<p><b>Idea.</b> partition around a random pivot distance until the pivot lands at index k − 1; everything left of it is closer.</p>

<ol><li>Random pivot → swap to hi.</li><li>Lomuto: closer than pivot goes left.</li><li>Pivot at k − 1 → done; else narrow to one side.</li></ol>

```swift
func kClosest(_ points: [[Int]], _ k: Int) -> [[Int]] {
    var p = points
    var lo = 0, hi = p.count - 1
    while lo < hi {
        p.swapAt(Int.random(in: lo...hi), hi)  // random pivot
        let pivot = d(p[hi])
        var store = lo
        for i in lo..<hi where d(p[i]) < pivot {
            p.swapAt(i, store); store += 1
        }
        p.swapAt(store, hi)  // pivot in its sorted place
        if store == k - 1 { break }
        if store < k - 1 { lo = store + 1 } else { hi = store - 1 }
    }
    return Array(p.prefix(k))
}
```

<p class="dsa-note">O(n²) worst case, made unlikely by the random pivot.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[3, 3], [5, -1], [-2, 4]], k = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Push</th><th>d</th><th>Heap (farthest first)</th><th>Popped</th></tr></thead><tbody><tr><td>[3, 3]</td><td>18</td><td>18</td><td></td></tr><tr><td>[5, -1]</td><td>26</td><td>26 18</td><td></td></tr><tr><td>[-2, 4]</td><td>20</td><td>26 20 18</td><td>26 → [5, -1]</td></tr><tr class="hit"><td></td><td></td><td>20 18</td><td>answer ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort</td><td>O(n log n)</td><td>O(n)</td><td>Simplest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Heap of k</td><td>O(n log k)</td><td>O(k)</td><td>Streams, small k</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Quickselect</td><td>O(n) avg</td><td>O(n)</td><td>Fastest offline</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"k closest / k smallest" → <b>max-heap of k</b> (evict the worst) or <b>quickselect</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = n · ties at the boundary (answer unique) · negative coordinates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element in an Array</a> · <a href="/notes/dsa/heaps-and-priority-queues/top-k-frequent-elements/">#347 Top K Frequent Elements</a> · <a href="/notes/dsa/binary-search/find-k-closest-elements/">#658 Find K Closest Elements</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>d = x² + y²; max-heap by d, pop when &gt; k; or quickselect until pivot index = k − 1.</p></div></div>
