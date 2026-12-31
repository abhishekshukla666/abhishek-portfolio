---
{
 "title": "Arrays and Strings Basics",
 "layout": "dsa-chapter",
 "chapterNum": "01",
 "hue": "blue",
 "lead": "The warm-up topic: walk the data once, keep a little state, and edit in place. Four sub-topics, each with its own core move. Strings in Swift aren't random-access, so convert once with <code>Array(s)</code> or <code>Array(s.utf8)</code> when you need O(1) indexing.",
 "subtopics": [
  {
   "name": "Traversal and counting",
   "id": "traversal-and-counting",
   "count": 8
  },
  {
   "name": "In-place rearrangement",
   "id": "in-place-rearrangement",
   "count": 5
  },
  {
   "name": "Majority voting (Boyer-Moore)",
   "id": "majority-voting-boyer-moore",
   "count": 2
  },
  {
   "name": "Simulation and string building",
   "id": "simulation-and-string-building",
   "count": 8
  }
 ],
 "count": 23,
 "description": "The warm-up topic: walk the data once, keep a little state, and edit in place. Four sub-topics, each with its own core move. Strings in Swift aren't random",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Traversal and counting" id="traversal-and-counting" ids="max-consecutive-ones,length-of-last-word,longest-common-prefix,find-the-index-of-the-first-occurrence-in-a-string,third-maximum-number,missing-ranges,count-binary-substrings,number-of-zero-filled-subarrays" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the answer comes from a single pass: a run length, a best-so-far, a comparison with the previous element, or a count of something.</p></div><div><span class="t-label">Core move</span><p>one loop with a few variables (current run, best, previous) updated at each element.</p></div></div>

```swift {title="Template"}
var run = 0, best = 0
for x in nums {
    run = (x == target) ? run + 1 : 0
    best = max(best, run)
}
```
{{< /pattern >}}

{{< pattern n="2" name="In-place rearrangement" id="in-place-rearrangement" ids="shuffle-the-array,rotate-string,rotate-array,next-permutation,increasing-triplet-subsequence" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>elements must move to new positions (rotate, shuffle, next order) with O(1) extra space.</p></div><div><span class="t-label">Core move</span><p>reversals, index arithmetic and swaps instead of a second array.</p></div></div>

```swift {title="Template"}
// rotate right by k: three reversals
k %= n
a.reverse()
a[..<k].reverse()
a[k...].reverse()
```
{{< /pattern >}}

{{< pattern n="3" name="Majority voting (Boyer-Moore)" id="majority-voting-boyer-moore" ids="majority-element,majority-element-ii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>find values appearing more than n/2 (or n/3) times in O(1) space.</p></div><div><span class="t-label">Core move</span><p>pairs of different values cancel out; keep k − 1 candidates with counters, then verify them in a second pass.</p></div></div>

```swift {title="Template"}
var cand = 0, count = 0
for x in nums {
    if count == 0 { cand = x }
    count += (x == cand) ? 1 : -1
}
```
{{< /pattern >}}

{{< pattern n="4" name="Simulation and string building" id="simulation-and-string-building" ids="reverse-words-in-a-string,zigzag-conversion,count-and-say,one-edit-distance,add-bold-tag-in-string,integer-to-english-words,text-justification,guess-the-word" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the problem spells out the rules; the difficulty is following them exactly, edge cases included.</p></div><div><span class="t-label">Core move</span><p>build the output in a buffer (<code>[Character]</code> or <code>[String]</code>) and join once at the end.</p></div></div>

```swift {title="Template"}
var out: [String] = []
for part in parts where !part.isEmpty {
    out.append(transform(part))
}
return out.joined(separator: " ")
```
{{< /pattern >}}
