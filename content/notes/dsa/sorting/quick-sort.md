---
{
 "title": "Quick Sort",
 "lc": null,
 "difficulty": "Medium",
 "tags": [
  "Divide and conquer",
  "Not stable",
  "In place",
  "Partition"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Sorting algorithms (primer)",
 "weight": 5,
 "technique": "Partition around a pivot",
 "description": "Pick a pivot. Partition the array so smaller values sit left of it and larger values right of it; the pivot is now in its final place. Recurse on both side",
 "problem": [
  "Pick a <b>pivot</b>. <b>Partition</b> the array so smaller values sit left of it and larger values right of it; the pivot is now in its final place. Recurse on both sides.",
  "Like splitting a class by height around one student: shorter to the left, taller to the right, then repeat inside each group."
 ],
 "constraints": [
  "Not stable; in place with an O(log n) stack on average.",
  "Average O(n log n); worst O(n²) when pivots are always the min or max.",
  "Usually the fastest in practice: tight loops, cache-friendly."
 ],
 "example": "Input:  [10, 80, 30, 90, 40, 50, 70]\nOutput: [10, 30, 40, 50, 70, 80, 90]",
 "exampleNote": "With pivot 70, one partition puts 70 at index 4 for good.",
 "approachCount": 1,
 "best": {
  "time": "O(n log n)",
  "space": "O(log n)"
 },
 "prev": {
  "title": "Merge Sort",
  "url": "/notes/dsa/sorting/merge-sort/"
 },
 "next": {
  "title": "Heap Sort",
  "url": "/notes/dsa/sorting/heap-sort/"
 }
}
---

## Implementation {#approaches}

{{< approach n="1" kind="Implementation" hue="blue" title="Random pivot + Lomuto partition" time="O(n log n) avg" space="O(log n)" >}}
<p><b>Idea.</b> move a random value to the end as the pivot. <code>i</code> marks where the next smaller value goes; scan with <code>j</code> and swap smaller values to <code>i</code>. Finally swap the pivot into <code>i</code>.</p>

<ol><li>Random index ↔ <code>hi</code>; <code>pivot = a[hi]</code>.</li><li><code>a[j] &lt; pivot</code> → <code>swapAt(i, j)</code>, i += 1.</li><li><code>swapAt(i, hi)</code>; recurse on both sides.</li></ol>

```swift
func quickSort<T: Comparable>(
    _ a: inout [T], _ lo: Int, _ hi: Int
) {
    guard lo < hi else { return }
    let p = lomutoPartition(&a, lo, hi)
    quickSort(&a, lo, p - 1)
    quickSort(&a, p + 1, hi)
}

func lomutoPartition<T: Comparable>(
    _ a: inout [T], _ lo: Int, _ hi: Int
) -> Int {
    a.swapAt(Int.random(in: lo...hi), hi)  // random pivot
    let pivot = a[hi]
    var i = lo  // next slot for a value < pivot
    for j in lo..<hi where a[j] < pivot {
        a.swapAt(i, j)
        i += 1
    }
    a.swapAt(i, hi)
    return i
}
// call: quickSort(&a, 0, a.count - 1)
```

<p class="dsa-note">The random pivot makes the O(n²) case vanishingly unlikely, even on sorted input.</p><p class="dsa-why"><b>Staff-level point:</b> recursing on the smaller side and looping on the larger one caps the stack at O(log n) even in bad cases. Introsort, Swift's sort before Swift 5, also switched to heap sort when recursion got too deep.</p>
{{< /approach >}}

## Variants {#variants}

<div class="card dsa-variant"><h3 class="t-h3">Hoare partition</h3><p>Two pointers move inward and swap pairs that are on the wrong side. About a third as many swaps as Lomuto; the pivot doesn't end at a fixed index.</p></div>

```swift
let pivot = a[lo + (hi - lo) / 2]
var i = lo, j = hi
while i <= j {
    while a[i] < pivot { i += 1 }
    while a[j] > pivot { j -= 1 }
    if i <= j { a.swapAt(i, j); i += 1; j -= 1 }
}
// recurse on lo...j and i...hi
```


<div class="card dsa-variant"><h3 class="t-h3">3-way partition (Dutch flag)</h3><p>Split into &lt;, ==, &gt; the pivot. Duplicates of the pivot are finished in one pass, so inputs with many equal keys stay fast. This is #75 Sort Colors.</p></div>

```swift
var lt = lo, i = lo + 1, gt = hi  // pivot = a[lo]
while i <= gt {
    if a[i] < pivot { a.swapAt(lt, i); lt += 1; i += 1 }
    else if a[i] > pivot { a.swapAt(i, gt); gt -= 1 }
    else { i += 1 }
}
// recurse on lo..<lt and (gt + 1)...hi
```


<div class="card dsa-variant"><h3 class="t-h3">Quickselect</h3><p>To find the kth smallest, partition once and recurse into the one side that contains index k. O(n) on average (#215).</p></div>


## Dry run {#dry-run}

<p class="t-mono">a = <code>[10, 80, 30, 90, 40, 50, 70]</code>; suppose the random pick is 70, already at the end · green = values &lt; pivot, amber = pivot</p>

<p class="dsa-tbl dsa-legend"><span class="c set">&nbsp;</span> Smaller than pivot <span class="c piv">&nbsp;</span> Pivot <span class="c cur">&nbsp;</span> Larger, skipped</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>j</th><th>a[j] &lt; 70?</th><th>Action</th><th>i after</th><th>Array after</th></tr></thead><tbody><tr><td>0</td><td class=mono>10 yes</td><td class=mono>swapAt(0, 0)</td><td class=mono>1</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">80</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">30</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">90</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">40</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">50</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c piv">70</span><i class="r"></i></span></span></td></tr><tr><td>1</td><td class=mono>80 no</td><td class=mono>—</td><td class=mono>1</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c cur">80</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">30</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">90</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">40</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">50</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c piv">70</span><i class="r"></i></span></span></td></tr><tr><td>2</td><td class=mono>30 yes</td><td class=mono>swapAt(1, 2)</td><td class=mono>2</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">30</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">80</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">90</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">40</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">50</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c piv">70</span><i class="r"></i></span></span></td></tr><tr><td>3</td><td class=mono>90 no</td><td class=mono>—</td><td class=mono>2</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">30</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">80</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c cur">90</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">40</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">50</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c piv">70</span><i class="r"></i></span></span></td></tr><tr><td>4</td><td class=mono>40 yes</td><td class=mono>swapAt(2, 4)</td><td class=mono>3</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">30</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">40</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">90</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">80</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">50</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c piv">70</span><i class="r"></i></span></span></td></tr><tr><td>5</td><td class=mono>50 yes</td><td class=mono>swapAt(3, 5)</td><td class=mono>4</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">30</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">40</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">50</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">80</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">90</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c piv">70</span><i class="r"></i></span></span></td></tr><tr class="hit"><td>end</td><td class=mono>—</td><td class=mono>swapAt(4, 6)</td><td class=mono>pivot at 4</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">10</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">30</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">40</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">50</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c piv">70</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">90</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">80</span><i class="r"></i></span></span> ✓</td></tr></tbody></table></div>

<p class="dsa-note">Recursion continues on [10, 30, 40, 50] and [90, 80].</p>

## Complexity {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable</th><th>In place</th></tr></thead><tbody><tr><td>O(n log n)</td><td>O(n log n)</td><td>O(n²)</td><td>O(log n)</td><td>No</td><td>Yes</td></tr></tbody></table></div>

<p class="dsa-note">Balanced splits give log n levels of O(n) partitioning. Always picking the min or max gives n levels: O(n²). A random pivot makes that astronomically unlikely.</p>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>General in-memory sorting when stability doesn't matter. Its <b>partition</b> step alone solves kth-element problems (quickselect, O(n) average).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>A fixed end pivot on sorted input → O(n²) and deep recursion · many duplicates → use 3-way · <code>lo &lt; hi</code> guard on empty ranges · not stable.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element (quickselect)</a> · <a href="/notes/dsa/two-pointers/sort-colors/">#75 Sort Colors (3-way partition)</a> · <a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a> · <a href="/notes/dsa/heaps-and-priority-queues/k-closest-points-to-origin/">#973 K Closest Points to Origin</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Random pivot to the end, partition (smaller left, larger right), pivot into place, recurse both sides. O(n log n) average, O(n²) worst, in place, not stable.</p></div></div>
