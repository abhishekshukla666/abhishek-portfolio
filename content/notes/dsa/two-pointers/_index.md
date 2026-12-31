---
{
 "title": "Two Pointers",
 "layout": "dsa-chapter",
 "chapterNum": "04",
 "hue": "blue",
 "lead": "Two indices walk the data so each step rules out many candidates at once, turning O(n²) pair checks into O(n) scans. For every move, be ready to say why it can't skip the answer.",
 "subtopics": [
  {
   "name": "Converging (opposite ends)",
   "id": "converging-opposite-ends",
   "count": 11
  },
  {
   "name": "Read/Write (in-place partitioning)",
   "id": "read-write-in-place-partitioning",
   "count": 6
  },
  {
   "name": "Two sequences (parallel pointers)",
   "id": "two-sequences-parallel-pointers",
   "count": 5
  },
  {
   "name": "Expand from center",
   "id": "expand-from-center",
   "count": 1
  }
 ],
 "count": 23,
 "description": "Two indices walk the data so each step rules out many candidates at once, turning O(n²) pair checks into O(n) scans. For every move, be ready to say why it",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Converging (opposite ends)" id="converging-opposite-ends" ids="reverse-string,valid-palindrome,valid-palindrome-ii,squares-of-a-sorted-array,two-sum-ii-input-array-is-sorted,container-with-most-water,3sum,4sum,boats-to-save-people,valid-triangle-number,trapping-rain-water" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>sorted (or sortable) input, pairs or triplets against a target, or two ends that bound the answer.</p></div><div><span class="t-label">Core move</span><p>l at the start, r at the end; each step drops one end because it can't be part of a better answer.</p></div></div>

```swift {title="Template"}
var l = 0, r = a.count - 1
while l < r {
    let sum = a[l] + a[r]
    if sum == target { return [l, r] }
    if sum < target { l += 1 } else { r -= 1 }
}
```
{{< /pattern >}}

{{< pattern n="2" name="Read/Write (in-place partitioning)" id="read-write-in-place-partitioning" ids="move-zeroes,remove-element,remove-duplicates-from-sorted-array,remove-duplicates-from-sorted-array-ii,string-compression,sort-colors" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>compact, filter or partition an array in place.</p></div><div><span class="t-label">Core move</span><p>read scans everything; write marks where the next kept element goes. Everything before write is final.</p></div></div>

```swift {title="Template"}
var write = 0
for read in a.indices where keep(a[read]) {
    a[write] = a[read]
    write += 1
}
return write  // new length
```
{{< /pattern >}}

{{< pattern n="3" name="Two sequences (parallel pointers)" id="two-sequences-parallel-pointers" ids="merge-sorted-array,merge-strings-alternately,is-subsequence,valid-word-abbreviation,backspace-string-compare" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>two arrays or strings walked together: merging, matching, comparing.</p></div><div><span class="t-label">Core move</span><p>one index per sequence; advance the one the comparison says, then handle what's left over.</p></div></div>

```swift {title="Template"}
var i = 0, j = 0
while i < a.count && j < b.count {
    if a[i] == b[j] { i += 1 }  // matched
    j += 1
}
return i == a.count  // a is in b, in order
```
{{< /pattern >}}

{{< pattern n="4" name="Expand from center" id="expand-from-center" ids="longest-palindromic-substring" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>palindromes, or any span that's symmetric around a middle.</p></div><div><span class="t-label">Core move</span><p>from each of the 2n − 1 centers, move l left and r right while the ends match.</p></div></div>

```swift {title="Template"}
var l = c, r = c  // or c, c + 1
while l >= 0 && r < n && s[l] == s[r] {
    l -= 1; r += 1
}
// the palindrome is l + 1 ..< r
```
{{< /pattern >}}
