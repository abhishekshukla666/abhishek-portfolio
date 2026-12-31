---
{
 "title": "Find K Closest Elements",
 "lc": 658,
 "difficulty": "Medium",
 "tags": [
  "Binary search a window",
  "Two pointers"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search advanced",
 "weight": 21,
 "technique": "Search the window's left edge",
 "description": "arr is sorted. Return the k elements closest to x, sorted ascending. On a tie, the smaller element wins.",
 "problem": [
  "<code>arr</code> is sorted. Return the <b>k</b> elements closest to <code>x</code>, sorted ascending. On a tie, the smaller element wins.",
  "The answer is one contiguous window of length k. Slide a k-wide frame along the sorted array and compare what it would drop on the left with what it would gain on the right."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁴; values and x in ±10⁴."
 ],
 "example": "[1, 2, 3, 4, 5], k = 4, x = 3\n→ [1, 2, 3, 4]\n[1, 1, 2, 3, 4, 5], k = 4, x = -1\n→ [1, 1, 2, 3]",
 "exampleNote": "|1 − 3| = |5 − 3|; the tie keeps 1.",
 "approachCount": 3,
 "best": {
  "time": "O(log(n − k) + k)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Random Pick with Weight",
  "url": "/notes/dsa/binary-search/random-pick-with-weight/"
 },
 "next": {
  "title": "Heaters",
  "url": "/notes/dsa/binary-search/heaters/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort by distance" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sort by (|a − x|, a), take k, sort those back.</p>

<ol><li>Sort by distance then value.</li><li>Prefix k, sorted.</li></ol>

```swift
func findClosestElements(_ arr: [Int], _ k: Int,
                         _ x: Int) -> [Int] {
    let byDistance = arr.sorted {
        (abs($0 - x), $0) < (abs($1 - x), $1)
    }
    return Array(byDistance.prefix(k)).sorted()
}
```

<p class="dsa-note">Ignores that arr is already sorted.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Shrink from both ends" time="O(n − k)" space="O(1)" >}}
<p><b>Idea.</b> start with the whole array and drop the farther end until k remain; on a tie drop the right end.</p>

<ol><li>|arr[l] − x| &gt; |arr[r] − x| → l += 1; else r −= 1.</li><li>Stop at length k.</li></ol>

```swift
func findClosestElements(_ arr: [Int], _ k: Int,
                         _ x: Int) -> [Int] {
    var l = 0, r = arr.count - 1
    while r - l + 1 > k {
        if abs(arr[l] - x) > abs(arr[r] - x) { l += 1 }
        else { r -= 1 }  // tie: keep the smaller (left) one
    }
    return Array(arr[l...r])
}
```

<p class="dsa-note">Linear in how much is removed.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Binary search the window's left edge" time="O(log(n − k) + k)" space="O(1)" >}}
<p><b>Idea.</b> the answer starts somewhere in 0…n − k. For start mid, compare x − arr[mid] (what the left end loses) with arr[mid + k] − x (what moving right gains). If the left end is farther, the window should move right.</p>

<ol><li>lo = 0, hi = n − k.</li><li>x − arr[mid] &gt; arr[mid + k] − x → lo = mid + 1; else hi = mid.</li><li>Return arr[lo..&lt;lo + k].</li></ol>

```swift
func findClosestElements(_ arr: [Int], _ k: Int,
                         _ x: Int) -> [Int] {
    var lo = 0, hi = arr.count - k
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if x - arr[mid] > arr[mid + k] - x {
            lo = mid + 1  // left end is farther: shift right
        } else {
            hi = mid
        }
    }
    return Array(arr[lo..<(lo + k)])
}
```

<p class="dsa-note">Comparing without abs() handles x outside the window correctly.</p><p class="dsa-why"><b>Why no abs()?</b> If x is right of both arr[mid] and arr[mid + k], x − arr[mid] is larger, so we shift right, which is correct. With abs() that case would compare the wrong way when duplicates are involved.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">arr = <code>[1, 2, 3, 4, 5]</code>, k = 4, x = 3 · approach 3 (lo = 0, hi = 1)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>x − arr[mid]</th><th>arr[mid + k] − x</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>0</td><td>2</td><td>2</td><td>not greater → hi = 0</td></tr><tr class="hit"><td>0</td><td>0</td><td>—</td><td>—</td><td>—</td><td>→ [1, 2, 3, 4] ✓</td></tr></tbody></table></div>

<p class="dsa-note">The tie keeps the window on the left (smaller values).</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort by distance</td><td>O(n log n)</td><td>O(n)</td><td>Unsorted input</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Shrink both ends</td><td>O(n − k)</td><td>O(1)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Search left edge</td><td>O(log(n − k) + k)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"k closest in a sorted array" → the answer is a window; <b>binary search its start</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>x below all values · x above all values · duplicates · ties favour smaller values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/heaters/">#475 Heaters</a> · #1385 Find the Distance Value Between Two Arrays · <a href="/notes/dsa/heaps-and-priority-queues/k-closest-points-to-origin/">#973 K Closest Points to Origin</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = 0, hi = n − k; x − arr[mid] > arr[mid + k] − x ? lo = mid + 1 : hi = mid. Return arr[lo..<lo+k].</p></div></div>
