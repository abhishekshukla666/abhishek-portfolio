---
{
 "title": "Sort an Array",
 "lc": 912,
 "difficulty": "Medium",
 "tags": [
  "Merge sort",
  "Quick sort",
  "No built-ins"
 ],
 "chapter": "Divide and Conquer",
 "chapterNum": "16",
 "chapterSlug": "divide-and-conquer",
 "hue": "purple",
 "subtopic": "Merge sort and quick sort",
 "weight": 1,
 "technique": "Split, sort halves, merge",
 "description": "Sort an integer array in ascending order in O(n log n), without using the built-in sort.",
 "problem": [
  "Sort an integer array in ascending order in O(n log n), without using the built-in sort.",
  "Divide and conquer in its purest form: merge sort splits in half and merges; quick sort partitions around a pivot and recurses on each side."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 · 10⁴; −5 · 10⁴ ≤ values ≤ 5 · 10⁴.",
  "Inputs include many duplicates and sorted arrays."
 ],
 "example": "[5, 2, 3, 1]       → [1, 2, 3, 5]\n[5, 1, 1, 2, 0, 0] → [0, 0, 1, 1, 2, 5]",
 "exampleNote": "A plain quick sort with a fixed pivot degrades to O(n²) on sorted or all-equal input.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n) expected",
  "space": "O(log n) stack"
 },
 "prev": null,
 "next": {
  "title": "Sort List",
  "url": "/notes/dsa/divide-and-conquer/sort-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Insertion sort" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> grow a sorted prefix; slide each new value left into place.</p>

<ol><li>x = a[i].</li><li>Shift bigger values right.</li><li>Drop x into the gap.</li></ol>

```swift
func sortArray(_ nums: [Int]) -> [Int] {
    var a = nums
    for i in 1..<a.count {
        let x = a[i]
        var j = i - 1
        while j >= 0 && a[j] > x { a[j + 1] = a[j]; j -= 1 }
        a[j + 1] = x
    }
    return a
}
```

<p class="dsa-note">Fast on nearly sorted data, too slow at n = 5 · 10⁴ in general.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Merge sort" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sort the left half, sort the right half, then merge two sorted runs with two pointers.</p>

<ol><li>Range of size ≤ 1 is sorted.</li><li>Recurse on [lo, mid) and [mid, hi).</li><li>Merge into tmp; copy back.</li></ol>

```swift
func sortArray(_ nums: [Int]) -> [Int] {
    var a = nums, tmp = nums
    func mergeSort(_ lo: Int, _ hi: Int) {  // a[lo..<hi]
        guard hi - lo > 1 else { return }
        let mid = (lo + hi) / 2
        mergeSort(lo, mid)
        mergeSort(mid, hi)
        var i = lo, j = mid, k = lo  // merge a[lo..<mid], a[mid..<hi]
        while i < mid || j < hi {
            if j == hi || (i < mid && a[i] <= a[j]) {
                tmp[k] = a[i]; i += 1
            } else {
                tmp[k] = a[j]; j += 1
            }
            k += 1
        }
        for t in lo..<hi { a[t] = tmp[t] }
    }
    mergeSort(0, a.count)
    return a
}
```

<p class="dsa-note">Guaranteed O(n log n) and stable; needs a buffer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Randomised 3-way quick sort" time="O(n log n) expected" space="O(log n) stack" >}}
<p><b>Idea.</b> pick a random pivot and partition into &lt; pivot, == pivot, &gt; pivot (Dutch flag). Recurse only on the two outer parts.</p>

<ol><li>pivot = random element.</li><li>lt, i, gt sweep: smaller → front, bigger → back.</li><li>Recurse on [lo, lt − 1] and [gt + 1, hi].</li></ol>

```swift
func sortArray(_ nums: [Int]) -> [Int] {
    var a = nums
    func quickSort(_ lo: Int, _ hi: Int) {  // a[lo...hi]
        guard lo < hi else { return }
        let pivot = a[Int.random(in: lo...hi)]
        var lt = lo, i = lo, gt = hi
        while i <= gt {  // < pivot | == pivot | ? | > pivot
            if a[i] < pivot { a.swapAt(lt, i); lt += 1; i += 1 }
            else if a[i] > pivot { a.swapAt(i, gt); gt -= 1 }
            else { i += 1 }
        }
        quickSort(lo, lt - 1)
        quickSort(gt + 1, hi)
    }
    quickSort(0, a.count - 1)
    return a
}
```

<p class="dsa-note">Random pivots defeat sorted inputs; the == block defeats duplicates.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[5, 2, 3, 1]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Level</th><th>Pieces</th></tr></thead><tbody><tr><td>Split</td><td class=mono>[5, 2] [3, 1]</td></tr><tr><td>Split</td><td class=mono>[5] [2] [3] [1]</td></tr><tr><td>Merge</td><td class=mono>[2, 5] [1, 3]</td></tr><tr class="hit"><td>Merge</td><td class=mono>[1, 2, 3, 5] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Insertion sort</td><td>O(n²)</td><td>O(1)</td><td>Tiny / nearly sorted</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Merge sort</td><td>O(n log n)</td><td>O(n)</td><td>Guaranteed, stable</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>3-way quick sort</td><td>O(n log n) exp.</td><td>O(log n)</td><td>In place</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sort without built-ins → <b>merge sort</b> (guaranteed) or <b>randomised 3-way quick sort</b> (in place).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal · already sorted · reversed · negatives.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/sort-list/">#148 Sort List</a> · <a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element in an Array</a> · <a href="/notes/dsa/divide-and-conquer/reverse-pairs/">#493 Reverse Pairs</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>mergeSort(lo, mid), mergeSort(mid, hi), merge; or random pivot, 3-way partition, recurse outside the == block.</p></div></div>
