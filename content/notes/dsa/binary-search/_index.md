---
{
 "title": "Binary Search",
 "layout": "dsa-chapter",
 "chapterNum": "08",
 "hue": "teal",
 "lead": "Whenever one comparison lets you throw away half of what's left, binary search applies: a sorted array, a rotated one, a slope, or a range of possible answers with a yes/no check. Learn two templates, closed [lo, hi] for exact matches and half-open \"first true\", and state the invariant every time.",
 "subtopics": [
  {
   "name": "Standard binary search",
   "id": "standard-binary-search",
   "count": 7
  },
  {
   "name": "Modified binary search",
   "id": "modified-binary-search",
   "count": 5
  },
  {
   "name": "Binary search on answer",
   "id": "binary-search-on-answer",
   "count": 5
  },
  {
   "name": "Binary search on matrix",
   "id": "binary-search-on-matrix",
   "count": 2
  },
  {
   "name": "Binary search advanced",
   "id": "binary-search-advanced",
   "count": 5
  }
 ],
 "count": 24,
 "description": "Whenever one comparison lets you throw away half of what's left, binary search applies: a sorted array, a rotated one, a slope, or a range of possible answ",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Standard binary search" id="standard-binary-search" ids="binary-search,valid-perfect-square,search-insert-position,first-bad-version,guess-number-higher-or-lower,find-smallest-letter-greater-than-target,find-first-and-last-position-of-element-in-sorted-array" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a sorted array (or number range) and an exact value, an insert position, or a boundary.</p></div><div><span class="t-label">Core move</span><p>closed [lo, hi] for exact matches; half-open "first index where the condition is true" for bounds.</p></div></div>

```swift {title="Template"}
var lo = 0, hi = n  // first true in [lo, hi)
while lo < hi {
    let mid = lo + (hi - lo) / 2
    if ok(mid) { hi = mid }
    else { lo = mid + 1 }
}
return lo
```
{{< /pattern >}}

{{< pattern n="2" name="Modified binary search" id="modified-binary-search" ids="search-in-rotated-sorted-array,search-in-rotated-sorted-array-ii,find-minimum-in-rotated-sorted-array,find-peak-element,find-in-mountain-array" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>not fully sorted, but each step can still prove which side holds the answer: rotated arrays, peaks, mountains.</p></div><div><span class="t-label">Core move</span><p>compare mid with an end (or mid + 1) to find the side that's ordered or rising, and keep only the side that can contain the answer.</p></div></div>

```swift {title="Template"}
while lo < hi {
    let mid = lo + (hi - lo) / 2
    if a[mid] > a[hi] { lo = mid + 1 }
    else { hi = mid }  // min of rotated array
}
```
{{< /pattern >}}

{{< pattern n="3" name="Binary search on answer" id="binary-search-on-answer" ids="koko-eating-bananas,capacity-to-ship-packages-within-d-days,minimum-number-of-days-to-make-m-bouquets,magnetic-force-between-two-balls,split-array-largest-sum" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>"minimum X such that…" or "maximise the minimum", with a check that only flips once as X grows.</p></div><div><span class="t-label">Core move</span><p>search X in [lowest possible, highest possible]; each step runs a greedy O(n) feasibility check.</p></div></div>

```swift {title="Template"}
var lo = minAnswer, hi = maxAnswer
while lo < hi {
    let mid = lo + (hi - lo) / 2
    if feasible(mid) { hi = mid }
    else { lo = mid + 1 }
}
```
{{< /pattern >}}

{{< pattern n="4" name="Binary search on matrix" id="binary-search-on-matrix" ids="search-a-2d-matrix,search-a-2d-matrix-ii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a grid with sorted rows (and maybe columns).</p></div><div><span class="t-label">Core move</span><p>rows continue each other → one array via (k / n, k % n); otherwise a staircase from a corner.</p></div></div>

```swift {title="Template"}
let v = matrix[mid / n][mid % n]
// or staircase from the top-right:
if v > target { c -= 1 } else { r += 1 }
```
{{< /pattern >}}

{{< pattern n="5" name="Binary search advanced" id="binary-search-advanced" ids="random-pick-with-weight,find-k-closest-elements,heaters,median-of-two-sorted-arrays,find-k-th-smallest-pair-distance" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>binary search as one step of a bigger idea: weighted random, windows, nearest neighbours, partitions, k-th smallest by counting.</p></div><div><span class="t-label">Core move</span><p>find what's monotone (prefix sums, a window start, a cut, a count ≤ d) and search that.</p></div></div>

```swift {title="Template"}
// k-th smallest by counting
while lo < hi {
    let mid = lo + (hi - lo) / 2
    if count(atMost: mid) >= k { hi = mid }
    else { lo = mid + 1 }
}
```
{{< /pattern >}}
