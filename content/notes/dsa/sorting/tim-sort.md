---
{
 "title": "Tim Sort",
 "lc": null,
 "difficulty": "Hard",
 "tags": [
  "Hybrid: insertion + merge",
  "Stable",
  "Adaptive",
  "Swift's sort()"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Sorting algorithms (primer)",
 "weight": 8,
 "technique": "Natural runs, then merge",
 "description": "Real data often contains stretches that are already in order. Tim sort finds these runs, extends short ones to a minimum length with insertion sort, then m",
 "problem": [
  "Real data often contains stretches that are already in order. Tim sort finds these <b>runs</b>, extends short ones to a minimum length with <b>insertion sort</b>, then <b>merges</b> runs like merge sort.",
  "Like tidying bookshelves where some shelves are already in order: keep those as they are, fix the short messy bits, then merge shelves together."
 ],
 "constraints": [
  "Stable; O(n) on sorted input, O(n log n) worst case, O(n) extra space.",
  "Descending runs are reversed, but only <b>strictly</b> descending ones, to stay stable.",
  "Swift's <code>sort()</code> has been a modified Tim sort since Swift 5."
 ],
 "example": "Input:  [1, 2, 3, 9, 8, 7, 4, 5, 6]\nRuns:   [1 2 3 9] [8 7 4 ↘] [5 6]\nOutput: [1, 2, 3, 4, 5, 6, 7, 8, 9]",
 "exampleNote": "The descending run 8, 7, 4 is reversed to 4, 7, 8 in place: no comparisons wasted.",
 "approachCount": 1,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Cyclic Sort",
  "url": "/notes/dsa/sorting/cyclic-sort/"
 },
 "next": {
  "title": "Find the Kth Largest Integer in the Array",
  "url": "/notes/dsa/sorting/find-the-kth-largest-integer-in-the-array/"
 }
}
---

## Implementation {#approaches}

{{< approach n="1" kind="Implementation" hue="blue" title="Natural runs + insertion + merge" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> scan for runs that are ascending, or strictly descending (reverse those). Extend short runs to <code>minRun</code> with insertion sort, then merge neighbouring runs until one is left.</p>

<ol><li>Find a run; reverse it if strictly descending.</li><li>Extend it to <code>minRun</code> with insertion sort.</li><li>Merge neighbours pairwise until one run.</li></ol>

```swift
func timSort<T: Comparable>(
    _ a: inout [T], minRun: Int = 32
) {
    let n = a.count
    var runs: [Range<Int>] = []
    var lo = 0
    while lo < n {
        var hi = lo + 1
        if hi < n && a[hi] < a[lo] {  // strictly descending
            while hi < n && a[hi] < a[hi - 1] { hi += 1 }
            a[lo..<hi].reverse()
        } else {
            while hi < n && a[hi] >= a[hi - 1] { hi += 1 }
        }
        let end = min(max(hi, lo + minRun), n)
        insertionSort(&a, lo, end)  // extend short runs
        runs.append(lo..<end)
        lo = end
    }
    while runs.count > 1 {
        var next: [Range<Int>] = []
        for k in stride(from: 0, to: runs.count, by: 2) {
            guard k + 1 < runs.count else {
                next.append(runs[k]); continue
            }
            let l = runs[k], r = runs[k + 1]
            merge(&a, l.lowerBound, l.upperBound, r.upperBound)
            next.append(l.lowerBound..<r.upperBound)
        }
        runs = next
    }
}
```

<p class="dsa-note">Sorted input is a single run: O(n), no merging. Helpers below.</p><p class="dsa-why"><b>Why copy only the left run?</b> Right-run values are read just before they are overwritten, so the merge needs a buffer the size of one run, not the whole array. Real Tim sort copies whichever run is smaller.</p>
{{< /approach >}}

## Variants {#variants}

<div class="card dsa-variant"><h3 class="t-h3">Fixed blocks of 32</h3><p>The common tutorial version: insertion-sort fixed blocks, then merge bottom-up. Simpler, but blind to order that already exists, so it never reaches O(n).</p></div>


<div class="card dsa-variant"><h3 class="t-h3">Real Tim sort</h3><p>Keeps a <b>stack of pending runs</b> with size rules so merges stay balanced, picks minRun between 32 and 64 from n, and uses <b>galloping</b> (exponential search) when one run keeps winning the merge.</p></div>


<div class="card dsa-variant"><h3 class="t-h3">Swift's sort()</h3><p>Since Swift 5, <code>sort()</code> is a modified Tim sort and stable in practice; SE-0372 made that stability part of the documentation. Before Swift 5 it was an unstable introsort.</p></div>

```swift
players.sort { $0.score > $1.score }
// equal scores keep their input order
```


## Dry run {#dry-run}

<p class="t-mono">a = <code>[1, 2, 3, 9, 8, 7, 4, 5, 6]</code> · brackets show the runs</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>What happens</th><th>Array after</th></tr></thead><tbody><tr><td>Run 1</td><td class=mono>1, 2, 3, 9 ascending; length 4 = minRun</td><td class=mono>[1 2 3 9] 8 7 4 5 6</td></tr><tr><td>Run 2</td><td class=mono>8, 7, 4 strictly descending → reverse to 4, 7, 8; extend with 5 by insertion sort</td><td class=mono>[1 2 3 9] [4 5 7 8] 6</td></tr><tr><td>Run 3</td><td class=mono>only 6 is left</td><td class=mono>[1 2 3 9] [4 5 7 8] [6]</td></tr><tr><td>Merge</td><td class=mono>runs 1 + 2</td><td class=mono>[1 2 3 4 5 7 8 9] [6]</td></tr><tr class="hit"><td>Merge</td><td class=mono>result + run 3</td><td class=mono>[1 2 3 4 5 6 7 8 9] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Two runs came almost for free; merging did the rest.</p>

## Complexity {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable</th><th>In place</th></tr></thead><tbody><tr><td>O(n)</td><td>O(n log n)</td><td>O(n log n)</td><td>O(n)</td><td>Yes</td><td>No</td></tr></tbody></table></div>

<p class="dsa-note">Sorted input is one run: one scan, no merges. Random input gives n / minRun short runs, merged in log levels like merge sort.</p>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Real-world data with existing order (appended logs, mostly sorted lists), anything that must be <b>stable</b>, multi-key sorts done as successive stable sorts. It's what you get from <code>sort()</code>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Reversing runs with equal values breaks stability (reverse only strictly descending) · the merge must take left on ties · minRun is typically 32–64 · O(n) extra memory, unlike heap or quick sort.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a> · <a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals (sort, then sweep)</a> · #1636 Sort Array by Increasing Frequency · #179 Largest Number (custom comparator)</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Find natural runs (reverse strictly descending ones), extend short runs with insertion sort, merge runs stably. O(n) best, O(n log n) worst, stable. Swift's sort() since Swift 5.</p></div></div>
