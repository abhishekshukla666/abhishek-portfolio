---
{
 "title": "Divide and Conquer",
 "layout": "dsa-chapter",
 "chapterNum": "16",
 "hue": "purple",
 "lead": "Divide and conquer splits a problem into independent halves, solves each recursively, and <b>combines</b> the answers. Merge sort and quick sort are the models: O(n log n) because there are log n levels and each does O(n) work. The powerful extension is <b>counting during the merge</b>: while both halves are sorted, pairs across the middle can be counted with two pointers.",
 "subtopics": [
  {
   "name": "Merge sort and quick sort",
   "id": "merge-sort-and-quick-sort",
   "count": 3
  },
  {
   "name": "Divide and conquer problems",
   "id": "divide-and-conquer-problems",
   "count": 3
  }
 ],
 "count": 6,
 "description": "Divide and conquer splits a problem into independent halves, solves each recursively, and combines the answers. Merge sort and quick sort are the models: O",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Merge sort and quick sort" id="merge-sort-and-quick-sort" ids="sort-an-array,sort-list,kth-largest-element-in-an-array" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>sort without built-ins, sort a linked list, or select the k-th element.</p></div><div><span class="t-label">Core move</span><p>merge sort: split, recurse, merge with two pointers. Quick sort / select: random pivot, 3-way partition, recurse into the side you need.</p></div></div>

```swift {title="Template"}
func sort(_ lo: Int, _ hi: Int) {
    guard hi - lo > 1 else { return }
    let mid = (lo + hi) / 2
    sort(lo, mid); sort(mid, hi)
    merge(lo, mid, hi)  // two pointers
}
```
{{< /pattern >}}

{{< pattern n="2" name="Divide and conquer problems" id="divide-and-conquer-problems" ids="longest-nice-substring,reverse-pairs,count-of-range-sum" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>count pairs i &lt; j with a condition, or a breaking element that splits the problem.</p></div><div><span class="t-label">Core move</span><p>recurse on halves, then count across the middle while both halves are sorted (pointers only move forward), then merge.</p></div></div>

```swift {title="Template"}
func count(_ lo: Int, _ hi: Int) -> Int {
    guard hi - lo > 1 else { return 0 }
    let mid = (lo + hi) / 2
    var c = count(lo, mid) + count(mid, hi)
    var j = mid
    for i in lo..<mid {
        while j < hi && cond(a[i], a[j]) {
            j += 1
        }
        c += j - mid
    }
    merge(lo, mid, hi)
    return c
}
```
{{< /pattern >}}
