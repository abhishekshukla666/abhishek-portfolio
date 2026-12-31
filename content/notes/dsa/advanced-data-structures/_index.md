---
{
 "title": "Advanced Data Structures",
 "layout": "dsa-chapter",
 "chapterNum": "33",
 "hue": "blue",
 "lead": "Fenwick trees and segment trees answer range queries while the data changes. A <b>Fenwick tree</b> does point updates and prefix sums in a few lines. A <b>segment tree</b> handles any associative combine (sum, max, min), and with lazy tags it also takes range updates. Both often run over compressed coordinates or are filled offline in a clever order.",
 "subtopics": [
  {
   "name": "Fenwick and segment trees",
   "id": "fenwick-and-segment-trees",
   "count": 7
  }
 ],
 "count": 7,
 "description": "Fenwick trees and segment trees answer range queries while the data changes. A Fenwick tree does point updates and prefix sums in a few lines. A segment tr",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Fenwick and segment trees" id="fenwick-and-segment-trees" ids="range-sum-query-mutable,range-sum-query-2d-mutable,count-of-smaller-numbers-after-self,falling-squares,block-placement-queries,longest-balanced-subarray-ii,number-of-pairs-satisfying-inequality" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>range sums, maxima or counts with updates in between; counting earlier elements smaller than this one; range assignments over coordinates.</p></div><div><span class="t-label">Core move</span><p>pick the tree by the operations needed: Fenwick for point update + prefix sum, segment tree (lazy if updates cover ranges) for everything else.</p></div></div>

```swift {title="Template"}
func add(_ i: Int, _ d: Int) {   // 1-based
    var i = i
    while i < tree.count { tree[i] += d; i += i & -i }
}
func prefix(_ i: Int) -> Int {
    var i = i, s = 0
    while i > 0 { s += tree[i]; i -= i & -i }
    return s
}
```
{{< /pattern >}}
