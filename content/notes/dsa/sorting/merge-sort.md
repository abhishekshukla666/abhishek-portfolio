---
{
 "title": "Merge Sort",
 "lc": null,
 "difficulty": "Medium",
 "tags": [
  "Divide and conquer",
  "Stable",
  "O(n) extra",
  "Always n log n"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Sorting algorithms (primer)",
 "weight": 4,
 "technique": "Split, sort, merge",
 "description": "Split the array in half, sort each half, then merge the two sorted halves by repeatedly taking the smaller front value.",
 "problem": [
  "<b>Split</b> the array in half, sort each half, then <b>merge</b> the two sorted halves by repeatedly taking the smaller front value.",
  "Like merging two sorted piles of exam papers: compare the top sheets and always take the smaller one."
 ],
 "constraints": [
  "Stable when ties take from the left half.",
  "O(n log n) in every case: log n levels, O(n) merge work per level.",
  "Needs O(n) extra space for arrays; O(1) for linked lists."
 ],
 "example": "Input:  [38, 27, 43, 3, 9, 82, 10]\nOutput: [3, 9, 10, 27, 38, 43, 82]",
 "exampleNote": "The split always halves the array, so the work never degrades like quick sort's can.",
 "approachCount": 1,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Insertion Sort",
  "url": "/notes/dsa/sorting/insertion-sort/"
 },
 "next": {
  "title": "Quick Sort",
  "url": "/notes/dsa/sorting/quick-sort/"
 }
}
---

## Implementation {#approaches}

{{< approach n="1" kind="Implementation" hue="blue" title="Top-down with one shared buffer" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sort index ranges of the original array, and reuse <b>one</b> buffer for every merge instead of allocating new arrays at each level.</p>

<ol><li>Allocate <code>buffer</code> once.</li><li>Recurse on <code>lo..&lt;mid</code> and <code>mid..&lt;hi</code>.</li><li>Merge into the buffer (left on ties), copy back.</li></ol>

```swift
func mergeSort<T: Comparable>(_ a: inout [T]) {
    let n = a.count
    var buffer = a
    sortRange(&a, &buffer, 0, n)
}

private func sortRange<T: Comparable>(
    _ a: inout [T], _ buf: inout [T], _ lo: Int, _ hi: Int
) {
    guard hi - lo > 1 else { return }
    let mid = (lo + hi) / 2
    sortRange(&a, &buf, lo, mid)
    sortRange(&a, &buf, mid, hi)
    var i = lo, j = mid
    for k in lo..<hi {
        if j >= hi || (i < mid && a[i] <= a[j]) {
            buf[k] = a[i]; i += 1  // <= keeps it stable
        } else {
            buf[k] = a[j]; j += 1
        }
    }
    for k in lo..<hi { a[k] = buf[k] }
}
```

<p class="dsa-note">One allocation for the whole sort.</p><p class="dsa-why"><b>Why <code>let n = a.count</code> first?</b> Writing <code>sortRange(&amp;a, &amp;buffer, 0, a.count)</code> reads <code>a</code> while it's being passed <code>inout</code>, which Swift's exclusivity checking rejects.</p>
{{< /approach >}}

## Variants {#variants}

<div class="card dsa-variant"><h3 class="t-h3">Bottom-up (no recursion)</h3><p>Merge runs of width 1, 2, 4, 8, …, swapping the source and destination buffers each round so nothing is copied back. No call stack; Tim sort merges the same way.</p></div>


<div class="card dsa-variant"><h3 class="t-h3">Linked lists (#148)</h3><p>Find the middle with slow and fast pointers, sort both halves, merge by relinking nodes. No buffer, so O(1) extra space besides recursion. The go-to sort for lists.</p></div>


<div class="card dsa-variant"><h3 class="t-h3">Counting during the merge</h3><p>When a right-run value is taken before left values remain, it is smaller than all of them. Counting those during the merge solves inversion problems (#315, #493) in O(n log n).</p></div>


## Dry run {#dry-run}

<p class="t-mono">a = <code>[38, 27, 43, 3, 9, 82, 10]</code> · merges in the order the recursion runs them</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>#</th><th>Left run</th><th>Right run</th><th>Merged</th></tr></thead><tbody><tr><td>1</td><td class=mono>[38] → split [27] [43]</td><td class=mono>—</td><td class=mono>[27 43]</td></tr><tr><td>2</td><td class=mono>[38]</td><td class=mono>[27 43]</td><td class=mono>[27 38 43]</td></tr><tr><td>3</td><td class=mono>[3]</td><td class=mono>[9]</td><td class=mono>[3 9]</td></tr><tr><td>4</td><td class=mono>[82]</td><td class=mono>[10]</td><td class=mono>[10 82]</td></tr><tr><td>5</td><td class=mono>[3 9]</td><td class=mono>[10 82]</td><td class=mono>[3 9 10 82]</td></tr><tr class="hit"><td>6</td><td class=mono>[27 38 43]</td><td class=mono>[3 9 10 82]</td><td class=mono>[3 9 10 27 38 43 82] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Merge 1 joins [27] and [43]; the first split was [38 27 43] | [3 9 82 10].</p>

## Complexity {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable</th><th>In place</th></tr></thead><tbody><tr><td>O(n log n)</td><td>O(n log n)</td><td>O(n log n)</td><td>O(n)</td><td>Yes</td><td>No</td></tr></tbody></table></div>

<p class="dsa-note">⌈log₂ n⌉ levels of halving, and each level merges all n values once. Input order never changes that.</p>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>You need a <b>stable</b>, guaranteed O(n log n) sort; sorting <b>linked lists</b>; external sorting of data that doesn't fit in memory; counting inversions during the merge.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p><code>&lt;</code> instead of <code>&lt;=</code> in the merge breaks stability · forgetting the leftovers of one run · reading <code>a.count</code> in the same call as <code>&amp;a</code> · recursion depth is only log n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/sort-list/">#148 Sort List</a> · <a href="/notes/dsa/two-pointers/merge-sorted-array/">#88 Merge Sorted Array</a> · <a href="/notes/dsa/advanced-data-structures/count-of-smaller-numbers-after-self/">#315 Count of Smaller Numbers After Self</a> · <a href="/notes/dsa/divide-and-conquer/reverse-pairs/">#493 Reverse Pairs</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Split in half, sort both, merge by taking the smaller front (left on ties). log n levels × O(n) merge = O(n log n) always. Stable, O(n) extra.</p></div></div>
