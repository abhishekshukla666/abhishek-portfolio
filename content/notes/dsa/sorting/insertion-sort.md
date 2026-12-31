---
{
 "title": "Insertion Sort",
 "lc": null,
 "difficulty": "Easy",
 "tags": [
  "Comparison sort",
  "Stable",
  "In place",
  "Adaptive",
  "Online"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Sorting algorithms (primer)",
 "weight": 3,
 "technique": "Grow a sorted prefix",
 "description": "Keep a sorted prefix. Take the next value and slide it left past every larger value until it fits.",
 "problem": [
  "Keep a <b>sorted prefix</b>. Take the next value and slide it left past every larger value until it fits.",
  "Like sorting playing cards in your hand: pick up a card and slide it into place among the cards you already hold."
 ],
 "constraints": [
  "Stable and in place.",
  "Adaptive: O(n + number of inversions), so nearly sorted input is fast.",
  "Online: it can sort values as they arrive."
 ],
 "example": "Input:  [12, 11, 13, 5, 6]\nOutput: [5, 6, 11, 12, 13]",
 "exampleNote": "Hybrid sorts, Tim sort included, use it for short runs because it's so fast on small inputs.",
 "approachCount": 1,
 "best": {
  "time": "O(n²)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Selection Sort",
  "url": "/notes/dsa/sorting/selection-sort/"
 },
 "next": {
  "title": "Merge Sort",
  "url": "/notes/dsa/sorting/merge-sort/"
 }
}
---

## Implementation {#approaches}

{{< approach n="1" kind="Implementation" hue="blue" title="Hold the key, shift, write once" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> lift the value out as <code>key</code>, shift every larger value in the prefix one slot right, then drop the key into the gap.</p>

<ol><li><code>key = a[i]</code>.</li><li>While <code>a[j] &gt; key</code>: <code>a[j + 1] = a[j]</code>.</li><li><code>a[j + 1] = key</code>.</li></ol>

```swift
func insertionSort<T: Comparable>(_ a: inout [T]) {
    for i in a.indices.dropFirst() {
        let key = a[i]
        var j = i - 1
        while j >= 0 && a[j] > key {
            a[j + 1] = a[j]  // shift right
            j -= 1
        }
        a[j + 1] = key
    }
}
```

<p class="dsa-note">One write per shift instead of a 3-write swap.</p><p class="dsa-why"><b>Why <code>&gt;</code> and not <code>&gt;=</code>?</b> Stopping at an equal value leaves the key <i>after</i> it, which keeps equal values in their original order.</p>
{{< /approach >}}

## Variants {#variants}

<div class="card dsa-variant"><h3 class="t-h3">Binary insertion sort</h3><p>The prefix is sorted, so binary-search the slot: O(n log n) comparisons, still O(n²) moves. Tim sort uses it for short runs. Use <code>&lt;=</code> to land after equal values.</p></div>

```swift
var lo = 0, hi = i  // first index with a[idx] > key
while lo < hi {
    let mid = (lo + hi) / 2
    if a[mid] <= key { lo = mid + 1 } else { hi = mid }
}
```


<div class="card dsa-variant"><h3 class="t-h3">Shell sort</h3><p>Run insertion sort on elements a gap apart (for example n/2, n/4, …, 1). Far-away values move early, so the final gap-1 pass has little to do. Not stable.</p></div>


<div class="card dsa-variant"><h3 class="t-h3">Linked lists (#147)</h3><p>No shifting needed: unlink the node and splice it into the sorted part. A dummy head makes inserting at the front easy.</p></div>


## Dry run {#dry-run}

<p class="t-mono">a = <code>[12, 11, 13, 5, 6]</code> · green = sorted prefix, blue = where the key landed</p>

<p class="dsa-tbl dsa-legend"><span class="c set">&nbsp;</span> Sorted prefix <span class="c cur">&nbsp;</span> Key just inserted</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>key</th><th>Shifted right</th><th>Array after</th></tr></thead><tbody><tr><td>1</td><td class=mono>11</td><td class=mono>12</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c cur">11</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">12</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">13</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">6</span><i class="r"></i></span></span></td></tr><tr><td>2</td><td class=mono>13</td><td class=mono>—</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">11</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">12</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c cur">13</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">6</span><i class="r"></i></span></span></td></tr><tr><td>3</td><td class=mono>5</td><td class=mono>13, 12, 11</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c cur">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">11</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">12</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">13</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">6</span><i class="r"></i></span></span></td></tr><tr class="hit"><td>4</td><td class=mono>6</td><td class=mono>13, 12, 11</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c cur">6</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">11</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">12</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">13</span><i class="r"></i></span></span> ✓</td></tr></tbody></table></div>

<p class="dsa-note">i = 2 costs one comparison: 13 is already bigger than everything before it.</p>

## Complexity {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable</th><th>In place</th></tr></thead><tbody><tr><td>O(n)</td><td>O(n²)</td><td>O(n²)</td><td>O(1)</td><td>Yes</td><td>Yes</td></tr></tbody></table></div>

<p class="dsa-note">Work = n + number of inversions (pairs out of order). Sorted input has none; reverse-sorted has n(n − 1)/2.</p>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Small n (up to roughly 16–64), <b>nearly sorted</b> data, or values arriving one at a time. It's the base case inside hybrid sorts.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p><code>&gt;=</code> breaks stability · check <code>j &gt;= 0</code> before reading <code>a[j]</code> · reverse-sorted input is the worst case.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#147 Insertion Sort List · <a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a> · <a href="/notes/dsa/intervals/insert-interval/">#57 Insert Interval</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Lift key = a[i]; shift bigger values right; drop the key into the gap. O(n²) worst, O(n) on sorted input, stable, in place, online.</p></div></div>
