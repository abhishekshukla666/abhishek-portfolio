---
{
 "title": "Bubble Sort",
 "lc": null,
 "difficulty": "Easy",
 "tags": [
  "Comparison sort",
  "Stable",
  "In place",
  "Adaptive"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Sorting algorithms (primer)",
 "weight": 1,
 "technique": "Swap adjacent pairs",
 "description": "Walk through the array comparing neighbours; swap any pair that is out of order. After each pass the largest remaining value has bubbled to the end. Stop w",
 "problem": [
  "Walk through the array comparing <b>neighbours</b>; swap any pair that is out of order. After each pass the <b>largest</b> remaining value has bubbled to the end. Stop when a pass makes no swap.",
  "Like bubbles in a glass of soda: the biggest one rises to the top first, then the next biggest, and so on."
 ],
 "constraints": [
  "Stable: equal values are never swapped past each other.",
  "In place: O(1) extra space.",
  "Each pass fixes one more value at the end."
 ],
 "example": "Input:  [5, 1, 4, 2, 8]\nOutput: [1, 2, 4, 5, 8]",
 "exampleNote": "Three passes: the third swaps nothing, so the loop stops.",
 "approachCount": 1,
 "best": {
  "time": "O(n²)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Selection Sort",
  "url": "/notes/dsa/sorting/selection-sort/"
 }
}
---

## Implementation {#approaches}

{{< approach n="1" kind="Implementation" hue="blue" title="Swap neighbours, stop when a pass is clean" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> each pass pushes the largest unsorted value to <code>end</code>. A <code>swapped</code> flag notices a pass with no swaps, which means the array is sorted.</p>

<ol><li><code>swapped = false</code> at the start of a pass.</li><li>Swap any <code>a[j] &gt; a[j + 1]</code>; set the flag.</li><li><code>end -= 1</code>; stop on a clean pass.</li></ol>

```swift
func bubbleSort<T: Comparable>(_ a: inout [T]) {
    var end = a.count - 1
    var swapped = true
    while swapped && end > 0 {
        swapped = false
        for j in 0..<end where a[j] > a[j + 1] {
            a.swapAt(j, j + 1)
            swapped = true
        }
        end -= 1
    }
}
```

<p class="dsa-note">The flag is what makes the best case O(n).</p><p class="dsa-why"><b>Swift detail:</b> the <code>where</code> clause is checked on every iteration against the current array, so it sees swaps made earlier in the same pass.</p>
{{< /approach >}}

## Variants {#variants}

<div class="card dsa-variant"><h3 class="t-h3">Shrink to the last swap</h3><p>Everything after the last swap of a pass is already sorted, so jump the boundary straight there instead of moving it by one.</p></div>

```swift
var lastSwap = 0  // set inside the swap
// after the pass:
end = lastSwap
```


<div class="card dsa-variant"><h3 class="t-h3">Cocktail shaker sort</h3><p>Alternate a left-to-right pass with a right-to-left pass. Small values near the end ("turtles") move left quickly instead of one slot per pass. Still O(n²).</p></div>


## Dry run {#dry-run}

<p class="t-mono">a = <code>[5, 1, 4, 2, 8]</code></p>

<p class="dsa-tbl dsa-legend"><span class="c set">&nbsp;</span> In final position</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pass</th><th>Comparisons</th><th>Swaps</th><th>Array after</th><th>Next</th></tr></thead><tbody><tr><td>Start</td><td class=mono>—</td><td class=mono>—</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c ">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">2</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">8</span><i class="r"></i></span></span></td><td class=mono>end = 4</td></tr><tr><td>1</td><td class=mono>4</td><td class=mono>3</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">2</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">8</span><i class="r"></i></span></span></td><td class=mono>end = 3</td></tr><tr><td>2</td><td class=mono>3</td><td class=mono>1</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">2</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">8</span><i class="r"></i></span></span></td><td class=mono>end = 2</td></tr><tr class="hit"><td>3</td><td class=mono>2</td><td class=mono>0</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">2</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">8</span><i class="r"></i></span></span></td><td class=mono>clean pass → done ✓</td></tr></tbody></table></div>

<p class="dsa-note">Without the flag, a fourth pass would run for nothing.</p>

## Complexity {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable</th><th>In place</th></tr></thead><tbody><tr><td>O(n)</td><td>O(n²)</td><td>O(n²)</td><td>O(1)</td><td>Yes</td><td>Yes</td></tr></tbody></table></div>

<p class="dsa-note">Best case: already sorted, one clean pass. Worst case: reverse sorted, n(n − 1)/2 comparisons and swaps.</p>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Tiny or nearly sorted arrays, checking sortedness in one pass, and teaching. Never for large or random data.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p><code>&gt;=</code> swaps equal values and breaks stability · forgetting the flag loses the O(n) best case · reverse-sorted input is the worst case.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array (bubble sort times out: a useful baseline)</a> · <a href="/notes/dsa/two-pointers/sort-colors/">#75 Sort Colors</a> · #2418 Sort the People</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Swap neighbours that are out of order; the largest bubbles to the end each pass. Stop on a pass with no swap. O(n²) worst, O(n) best, stable, in place.</p></div></div>
