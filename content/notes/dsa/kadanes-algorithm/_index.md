---
{
 "title": "Kadane's Algorithm",
 "layout": "dsa-chapter",
 "chapterNum": "07",
 "hue": "teal",
 "lead": "Scan once, keeping the best answer that <b>ends at the current index</b>: extend the previous one or restart here. Variants carry extra states: a minimum for products, a deletion token, an up/down direction, or the best left part of a pair.",
 "subtopics": [
  {
   "name": "Classic kadane",
   "id": "classic-kadane",
   "count": 4
  },
  {
   "name": "Kadane variants",
   "id": "kadane-variants",
   "count": 5
  }
 ],
 "count": 9,
 "description": "Scan once, keeping the best answer that ends at the current index: extend the previous one or restart here. Variants carry extra states: a minimum for prod",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Classic kadane" id="classic-kadane" ids="best-time-to-buy-and-sell-stock,maximum-subarray,best-time-to-buy-and-sell-stock-ii,best-sightseeing-pair" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>best contiguous sum, or the best pair (buy, sell) / (i, j) in one left-to-right pass.</p></div><div><span class="t-label">Core move</span><p>carry the best value ending here (or the best left part so far); update the answer at every step.</p></div></div>

```swift {title="Template"}
var cur = a[0], best = a[0]
for x in a.dropFirst() {
    cur = max(x, cur + x)  // extend or restart
    best = max(best, cur)
}
```
{{< /pattern >}}

{{< pattern n="2" name="Kadane variants" id="kadane-variants" ids="maximum-product-subarray,maximum-sum-circular-subarray,longest-turbulent-subarray,maximum-subarray-sum-with-one-deletion,maximum-absolute-sum-of-any-subarray" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>Kadane plus a twist: products, a circular array, alternating steps, one deletion, absolute values.</p></div><div><span class="t-label">Core move</span><p>add one more state (min product, min sum, up/down, deletion used) and update the states together each step.</p></div></div>

```swift {title="Template"}
// e.g. products: track both extremes
if x < 0 { swap(&hi, &lo) }
hi = max(x, hi * x)
lo = min(x, lo * x)
best = max(best, hi)
```
{{< /pattern >}}
