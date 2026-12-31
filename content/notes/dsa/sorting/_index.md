---
{
 "title": "Sorting",
 "layout": "dsa-chapter",
 "chapterNum": "03",
 "hue": "blue",
 "lead": "First the eight classic algorithms (costs, stability, the variants worth knowing), then two problem patterns: custom comparators, and counting or bucketing to beat O(n log n).",
 "subtopics": [
  {
   "name": "Sorting algorithms (primer)",
   "id": "sorting-algorithms-primer",
   "count": 8
  },
  {
   "name": "Custom comparators",
   "id": "custom-comparators",
   "count": 1
  },
  {
   "name": "Counting and bucketing",
   "id": "counting-and-bucketing",
   "count": 3
  }
 ],
 "count": 12,
 "description": "First the eight classic algorithms (costs, stability, the variants worth knowing), then two problem patterns: custom comparators, and counting or bucketing",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Sorting algorithms (primer)" id="sorting-algorithms-primer" ids="bubble-sort,selection-sort,insertion-sort,merge-sort,quick-sort,heap-sort,cyclic-sort,tim-sort" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>you need to explain or implement a sort, or pick one by its costs and stability.</p></div><div><span class="t-label">Core move</span><p>in practice call <code>sort(by:)</code> (a stable Timsort since Swift 5); write your own only when asked or when the data is bounded.</p></div></div>

```swift {title="Template"}
a.sort { ($0.age, $0.name)
       < ($1.age, $1.name) }  // tuples
```
{{< /pattern >}}

{{< pattern n="2" name="Custom comparators" id="custom-comparators" ids="find-the-kth-largest-integer-in-the-array" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the order isn't the natural one: by length then value, by frequency, by a computed key.</p></div><div><span class="t-label">Core move</span><p>write a strict "less than" and pass it to sort, quickselect or a heap.</p></div></div>

```swift {title="Template"}
func less(_ x: String, _ y: String) -> Bool {
    x.count != y.count ? x.count < y.count
                       : x < y
}
```
{{< /pattern >}}

{{< pattern n="3" name="Counting and bucketing" id="counting-and-bucketing" ids="sort-characters-by-frequency,maximum-gap,contains-duplicate-iii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>values or counts live in a bounded range, or only neighbouring values matter.</p></div><div><span class="t-label">Core move</span><p>skip comparisons: put items into buckets by value, count or value range, then read the buckets in order.</p></div></div>

```swift {title="Template"}
var buckets = [[Character]](
    repeating: [], count: n + 1)
for (ch, f) in freq { buckets[f].append(ch) }
// read from the highest bucket down
```
{{< /pattern >}}
