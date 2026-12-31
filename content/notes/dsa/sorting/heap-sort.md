---
{
 "title": "Heap Sort",
 "lc": null,
 "difficulty": "Medium",
 "tags": [
  "Selection with a heap",
  "Not stable",
  "In place",
  "Always n log n"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Sorting algorithms (primer)",
 "weight": 6,
 "technique": "Max-heap, extract to the end",
 "description": "Turn the array into a max-heap (every parent ≥ its children). Swap the root, the maximum, to the end; shrink the heap by one; sift the new root down. Repea",
 "problem": [
  "Turn the array into a <b>max-heap</b> (every parent ≥ its children). Swap the root, the maximum, to the end; shrink the heap by one; <b>sift</b> the new root down. Repeat.",
  "Like a knockout tournament: the champion retires to the end of the line, and only one path of the bracket is replayed to find the next champion."
 ],
 "constraints": [
  "Not stable; in place with O(1) extra space.",
  "O(n log n) in every case, with no bad inputs.",
  "Children of i sit at 2i + 1 and 2i + 2; its parent at (i − 1) / 2."
 ],
 "example": "Input:  [4, 10, 3, 5, 1]\nOutput: [1, 3, 4, 5, 10]",
 "exampleNote": "After building the heap the array is [10, 5, 3, 4, 1]: the max is at index 0.",
 "approachCount": 1,
 "best": {
  "time": "O(n log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Quick Sort",
  "url": "/notes/dsa/sorting/quick-sort/"
 },
 "next": {
  "title": "Cyclic Sort",
  "url": "/notes/dsa/sorting/cyclic-sort/"
 }
}
---

## Implementation {#approaches}

{{< approach n="1" kind="Implementation" hue="blue" title="Floyd heapify + extract" time="O(n log n)" space="O(1)" >}}
<p><b>Idea.</b> build the heap by sifting <b>down</b> from the last parent back to the root. Then n − 1 times: swap the max to the end, shrink the heap, sift the new root down.</p>

<ol><li>For i = n/2 − 1 down to 0: <code>siftDown(i, n)</code>.</li><li>Swap root with <code>end</code>.</li><li><code>siftDown(0, end)</code>.</li></ol>

```swift
func heapSort<T: Comparable>(_ a: inout [T]) {
    let n = a.count
    for i in stride(from: n / 2 - 1, through: 0, by: -1) {
        siftDown(&a, i, n)  // heapify: O(n) total
    }
    for end in stride(from: n - 1, to: 0, by: -1) {
        a.swapAt(0, end)    // max to its final slot
        siftDown(&a, 0, end)
    }
}

func siftDown<T: Comparable>(
    _ a: inout [T], _ start: Int, _ end: Int
) {
    var parent = start
    while true {
        let l = 2 * parent + 1, r = l + 1
        var largest = parent
        if l < end && a[l] > a[largest] { largest = l }
        if r < end && a[r] > a[largest] { largest = r }
        if largest == parent { return }
        a.swapAt(parent, largest)
        parent = largest
    }
}
```

<p class="dsa-note">The heap occupies <code>a[0..&lt;end]</code>; the sorted tail grows from the right.</p><p class="dsa-why"><b>Why is the build O(n)?</b> Half the nodes are leaves (0 moves), a quarter move at most 1 level, an eighth at most 2… The sum n/4 · 1 + n/8 · 2 + … stays under n.</p>
{{< /approach >}}

## Variants {#variants}

<div class="card dsa-variant"><h3 class="t-h3">Build by sifting up</h3><p>Insert values one by one, sifting each <b>up</b>. Correct, but the build costs O(n log n) instead of O(n). A classic follow-up: "can you build the heap faster?"</p></div>


<div class="card dsa-variant"><h3 class="t-h3">Sift down with a hole</h3><p>Lift the value out, move bigger children up into the hole, write the value once at the end: one write per level instead of a 3-write swap.</p></div>

```swift
let value = a[start]; var hole = start
// while a bigger child exists:
//   a[hole] = a[child]; hole = child
a[hole] = value
```


<div class="card dsa-variant"><h3 class="t-h3">Heaps for top-k</h3><p>A min-heap of size k keeps the k largest values seen so far in O(n log k). Swift has no built-in heap; swift-collections ships <code>Heap</code>.</p></div>


## Dry run {#dry-run}

<p class="t-mono">a = <code>[4, 10, 3, 5, 1]</code> · green = sorted tail, blue = heap root</p>

<p class="dsa-tbl dsa-legend"><span class="c set">&nbsp;</span> Sorted tail <span class="c cur">&nbsp;</span> Heap root</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Phase</th><th>Action</th><th>Array after</th></tr></thead><tbody><tr><td>Heapify</td><td class=mono>i = 1: 10 ≥ children 5, 1 → no change</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c ">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">10</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span></span></td></tr><tr><td>Heapify</td><td class=mono>i = 0: 4 sinks past 10, then past 5</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c cur">10</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span></span></td></tr><tr><td>Extract</td><td class=mono>10 to the end; 1 sinks past 5, 4</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c cur">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span></span></td></tr><tr><td>Extract</td><td class=mono>5 to the end; 1 sinks past 4</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c cur">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span></span></td></tr><tr><td>Extract</td><td class=mono>4 to the end; 3 stays</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c cur">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span></span></td></tr><tr class="hit"><td>Extract</td><td class=mono>3 to the end</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span></span> ✓</td></tr></tbody></table></div>

<p class="dsa-note">The heap shrinks by one each extract; the sorted tail grows from the right.</p>

## Complexity {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable</th><th>In place</th></tr></thead><tbody><tr><td>O(n log n)</td><td>O(n log n)</td><td>O(n log n)</td><td>O(1)</td><td>No</td><td>Yes</td></tr></tbody></table></div>

<p class="dsa-note">O(n) to build, then n − 1 extracts at O(log n) each. No input can make it worse, and it never allocates.</p>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>You need a <b>guaranteed</b> O(n log n) with <b>O(1) extra space</b> (embedded code, introsort's fallback). The heap itself powers top-k and streaming problems.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Child indices 2i + 1, 2i + 2 (0-based) · forgetting to shrink <code>end</code> · start heapify at n/2 − 1 · usually slower than quick sort because jumps to children hurt the cache.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element</a> · <a href="/notes/dsa/heaps-and-priority-queues/top-k-frequent-elements/">#347 Top K Frequent Elements</a> · <a href="/notes/dsa/heaps-and-priority-queues/last-stone-weight/">#1046 Last Stone Weight</a> · <a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Heapify from n/2 − 1 down (O(n)). Then n − 1 times: swap root to end, shrink, sift down. O(n log n) always, O(1) space, not stable.</p></div></div>
