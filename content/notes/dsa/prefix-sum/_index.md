---
{
 "title": "Prefix Sum",
 "layout": "dsa-chapter",
 "chapterNum": "06",
 "hue": "teal",
 "lead": "Precompute running totals once and every range sum becomes a subtraction. Pair prefix sums with a hash map to count subarrays, run them backwards as a difference array for range updates, and extend them to 2D for grids.",
 "subtopics": [
  {
   "name": "Basic prefix sum",
   "id": "basic-prefix-sum",
   "count": 4
  },
  {
   "name": "Prefix sum + hash map",
   "id": "prefix-sum-hash-map",
   "count": 4
  },
  {
   "name": "Difference array",
   "id": "difference-array",
   "count": 4
  },
  {
   "name": "2D prefix sum",
   "id": "2d-prefix-sum",
   "count": 2
  }
 ],
 "count": 14,
 "description": "Precompute running totals once and every range sum becomes a subtraction. Pair prefix sums with a hash map to count subarrays, run them backwards as a diff",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Basic prefix sum" id="basic-prefix-sum" ids="running-sum-of-1d-array,range-sum-query-immutable,find-pivot-index,product-of-array-except-self" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>many range sums, or "everything left / right of i".</p></div><div><span class="t-label">Core move</span><p>prefix[i] = sum of the first i values (prefix[0] = 0); any range is prefix[r + 1] − prefix[l].</p></div></div>

```swift {title="Template"}
var prefix = [0]
for x in a { prefix.append(prefix.last! + x) }
// sum of a[l...r]
let s = prefix[r + 1] - prefix[l]
```
{{< /pattern >}}

{{< pattern n="2" name="Prefix sum + hash map" id="prefix-sum-hash-map" ids="subarray-sum-equals-k,contiguous-array,subarray-sums-divisible-by-k,continuous-subarray-sum" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>count or find the longest subarray with a target sum, balance or remainder, negatives allowed.</p></div><div><span class="t-label">Core move</span><p>a subarray is prefix[j] − prefix[i]; keep earlier prefixes in a map (counts or first index) and look up the partner.</p></div></div>

```swift {title="Template"}
var seen = [0: 1]  // prefix → count
var sum = 0, count = 0
for x in a {
    sum += x
    count += seen[sum - k, default: 0]
    seen[sum, default: 0] += 1
}
```
{{< /pattern >}}

{{< pattern n="3" name="Difference array" id="difference-array" ids="maximum-population-year,range-addition,car-pooling,increment-submatrices-by-one" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>many range updates (or intervals adding load), then one read of the result.</p></div><div><span class="t-label">Core move</span><p>+v at the start, −v just past the end; one running sum rebuilds every value.</p></div></div>

```swift {title="Template"}
var diff = [Int](repeating: 0, count: n + 1)
for (l, r, v) in updates {
    diff[l] += v; diff[r + 1] -= v
}
// running sum of diff = final array
```
{{< /pattern >}}

{{< pattern n="4" name="2D prefix sum" id="2d-prefix-sum" ids="range-sum-query-2d-immutable,matrix-block-sum" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>rectangle sums in a grid, many times.</p></div><div><span class="t-label">Core move</span><p>P[r+1][c+1] = cell + up + left − diagonal; a rectangle is four lookups (inclusion–exclusion).</p></div></div>

```swift {title="Template"}
P[r + 1][c + 1] = m[r][c] + P[r][c + 1]
                + P[r + 1][c] - P[r][c]
// rect = P[r2+1][c2+1] - P[r1][c2+1]
//      - P[r2+1][c1] + P[r1][c1]
```
{{< /pattern >}}
