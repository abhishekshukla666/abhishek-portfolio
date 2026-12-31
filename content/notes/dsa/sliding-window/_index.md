---
{
 "title": "Sliding Window",
 "layout": "dsa-chapter",
 "chapterNum": "05",
 "hue": "blue",
 "lead": "A window [l, r] moves right through the data, updating a small summary (sum, counts, distinct values) in O(1) per step instead of recomputing it. Four shapes: fixed size, longest valid, shortest valid, and counting subarrays.",
 "subtopics": [
  {
   "name": "Fixed size window",
   "id": "fixed-size-window",
   "count": 7
  },
  {
   "name": "Variable size (longest window)",
   "id": "variable-size-longest-window",
   "count": 8
  },
  {
   "name": "Variable size (shortest window)",
   "id": "variable-size-shortest-window",
   "count": 3
  },
  {
   "name": "Counting subarrays",
   "id": "counting-subarrays",
   "count": 4
  }
 ],
 "count": 22,
 "description": "A window [l, r] moves right through the data, updating a small summary (sum, counts, distinct values) in O(1) per step instead of recomputing it. Four shap",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Fixed size window" id="fixed-size-window" ids="maximum-average-subarray-i,maximum-number-of-vowels-in-a-substring-of-given-length,maximum-sum-of-distinct-subarrays-with-length-k,find-all-anagrams-in-a-string,permutation-in-string,maximum-points-you-can-obtain-from-cards,substring-with-concatenation-of-all-words" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the window length k is given.</p></div><div><span class="t-label">Core move</span><p>add the element entering at i, remove the one leaving at i − k, and read the answer once i ≥ k − 1.</p></div></div>

```swift {title="Template"}
for i in a.indices {
    sum += a[i]                // enters
    if i >= k { sum -= a[i - k] }  // leaves
    if i >= k - 1 { best = max(best, sum) }
}
```
{{< /pattern >}}

{{< pattern n="2" name="Variable size (longest window)" id="variable-size-longest-window" ids="longest-substring-without-repeating-characters,longest-repeating-character-replacement,max-consecutive-ones-iii,fruit-into-baskets,longest-substring-with-at-most-two-distinct-characters,longest-substring-with-at-most-k-distinct-characters,frequency-of-the-most-frequent-element,longest-substring-with-at-least-k-repeating-characters" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the longest subarray or substring meeting a rule that stays true when the window shrinks.</p></div><div><span class="t-label">Core move</span><p>grow r every step; while the rule is broken, move l; then record the size.</p></div></div>

```swift {title="Template"}
var l = 0
for r in a.indices {
    add(a[r])
    while !valid() { remove(a[l]); l += 1 }
    best = max(best, r - l + 1)
}
```
{{< /pattern >}}

{{< pattern n="3" name="Variable size (shortest window)" id="variable-size-shortest-window" ids="minimum-size-subarray-sum,minimum-window-substring,minimum-window-subsequence" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the shortest window meeting a rule that stays true when the window grows.</p></div><div><span class="t-label">Core move</span><p>grow r until valid; then, while still valid, record and shrink from l.</p></div></div>

```swift {title="Template"}
var l = 0
for r in a.indices {
    add(a[r])
    while valid() {
        best = min(best, r - l + 1)
        remove(a[l]); l += 1
    }
}
```
{{< /pattern >}}

{{< pattern n="4" name="Counting subarrays" id="counting-subarrays" ids="subarray-product-less-than-k,count-number-of-nice-subarrays,subarrays-with-k-different-integers,count-subarrays-with-fixed-bounds" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>count subarrays meeting a condition; "exactly k" is hard, "at most k" is easy.</p></div><div><span class="t-label">Core move</span><p>the longest valid window ending at r adds r − l + 1 subarrays; exactly(k) = atMost(k) − atMost(k − 1).</p></div></div>

```swift {title="Template"}
for r in a.indices {
    add(a[r])
    while broken() { remove(a[l]); l += 1 }
    count += r - l + 1  // windows ending at r
}
```
{{< /pattern >}}
