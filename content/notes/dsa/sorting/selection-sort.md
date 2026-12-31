---
{
 "title": "Selection Sort",
 "lc": null,
 "difficulty": "Easy",
 "tags": [
  "Comparison sort",
  "Not stable",
  "In place",
  "≤ n − 1 swaps"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Sorting algorithms (primer)",
 "weight": 2,
 "technique": "Pick the minimum",
 "description": "Find the smallest value in the unsorted part and swap it to the front of that part. Repeat until the unsorted part is empty.",
 "problem": [
  "Find the <b>smallest</b> value in the unsorted part and swap it to the <b>front</b> of that part. Repeat until the unsorted part is empty.",
  "Like picking the shortest student from the queue, sending them to the front, then picking the shortest of the rest."
 ],
 "constraints": [
  "Not stable: the long-range swap can jump equal values.",
  "In place, and at most n − 1 swaps.",
  "Not adaptive: always n(n − 1)/2 comparisons."
 ],
 "example": "Input:  [64, 25, 12, 22, 11]\nOutput: [11, 12, 22, 25, 64]",
 "exampleNote": "Each pass fixes the next slot from the left.",
 "approachCount": 1,
 "best": {
  "time": "O(n²)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Bubble Sort",
  "url": "/notes/dsa/sorting/bubble-sort/"
 },
 "next": {
  "title": "Insertion Sort",
  "url": "/notes/dsa/sorting/insertion-sort/"
 }
}
---

## Implementation {#approaches}

{{< approach n="1" kind="Implementation" hue="blue" title="Swap the minimum to the front" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each position i, scan the rest for the smallest value and swap it into i. The prefix <code>a[0..&lt;i]</code> is always sorted and final.</p>

<ol><li><code>minIndex = i</code>.</li><li>Scan j &gt; i for a smaller value.</li><li><code>swapAt(i, minIndex)</code>.</li></ol>

```swift
func selectionSort<T: Comparable>(_ a: inout [T]) {
    let n = a.count
    for i in 0..<n {
        var minIndex = i
        for j in (i + 1)..<n where a[j] < a[minIndex] {
            minIndex = j
        }
        a.swapAt(i, minIndex)
    }
}
```

<p class="dsa-note">Same work whether the input is sorted or not.</p><p class="dsa-why"><b>Why it's unstable:</b> [2ᵃ, 2ᵇ, 1] → swapping 2ᵃ with 1 gives [1, 2ᵇ, 2ᵃ]. The two 2s changed order.</p>
{{< /approach >}}

## Variants {#variants}

<div class="card dsa-variant"><h3 class="t-h3">Stable selection sort</h3><p>The swap breaks stability. Remove the minimum and insert it at i instead, shifting the values in between. Stable, but O(n²) moves.</p></div>

```swift
let minValue = a.remove(at: minIndex)
a.insert(minValue, at: i)
```


<div class="card dsa-variant"><h3 class="t-h3">Min and max per pass</h3><p>Find both the minimum and the maximum in one scan and place both, shrinking the window from both ends. Half the passes, same O(n²).</p></div>


<div class="card dsa-variant"><h3 class="t-h3">Heap sort</h3><p>Heap sort is selection sort where a heap finds the maximum in O(log n) instead of an O(n) scan. That one change gives O(n log n).</p></div>


## Dry run {#dry-run}

<p class="t-mono">a = <code>[64, 25, 12, 22, 11]</code></p>

<p class="dsa-tbl dsa-legend"><span class="c set">&nbsp;</span> In final position</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Minimum found</th><th>Swap</th><th>Array after</th></tr></thead><tbody><tr><td>0</td><td class=mono>11 at index 4</td><td class=mono>swapAt(0, 4)</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">11</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">25</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">12</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">22</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">64</span><i class="r"></i></span></span></td></tr><tr><td>1</td><td class=mono>12 at index 2</td><td class=mono>swapAt(1, 2)</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">11</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">12</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">25</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">22</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">64</span><i class="r"></i></span></span></td></tr><tr><td>2</td><td class=mono>22 at index 3</td><td class=mono>swapAt(2, 3)</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">11</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">12</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">22</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">25</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">64</span><i class="r"></i></span></span></td></tr><tr><td>3</td><td class=mono>25 at index 3</td><td class=mono>no-op</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">11</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">12</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">22</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">25</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">64</span><i class="r"></i></span></span></td></tr><tr class="hit"><td>4</td><td class=mono>last value</td><td class=mono>—</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">11</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">12</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">22</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">25</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">64</span><i class="r"></i></span></span> ✓</td></tr></tbody></table></div>

<p class="dsa-note">Comparisons per pass: 4, 3, 2, 1, the same for any input.</p>

## Complexity {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable</th><th>In place</th></tr></thead><tbody><tr><td>O(n²)</td><td>O(n²)</td><td>O(n²)</td><td>O(1)</td><td>No</td><td>Yes</td></tr></tbody></table></div>

<p class="dsa-note">Always n(n − 1)/2 comparisons, but at most n − 1 swaps: the fewest writes of any simple sort.</p>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>When <b>writes are expensive</b> (flash memory, large records) and n is small: it never makes more than n − 1 swaps. Otherwise prefer insertion sort.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Not stable · not adaptive: sorted input costs the same · the inner range <code>(i + 1)..&lt;n</code> is empty on the last pass, which is fine.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element (partial selection idea)</a> · <a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a> · #1051 Height Checker</p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each i: find the minimum of the rest, swap it to i. Always O(n²) comparisons, at most n − 1 swaps, not stable, in place.</p></div></div>
