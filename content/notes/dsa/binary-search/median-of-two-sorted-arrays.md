---
{
 "title": "Median of Two Sorted Arrays",
 "lc": 4,
 "difficulty": "Hard",
 "tags": [
  "Partition search",
  "log(min(m, n))"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search advanced",
 "weight": 23,
 "technique": "Cut both arrays so lefts ≤ rights",
 "description": "Two sorted arrays of sizes m and n. Return the median of all m + n values in O(log(m + n)).",
 "problem": [
  "Two sorted arrays of sizes m and n. Return the median of all m + n values in <b>O(log(m + n))</b>.",
  "Cut both arrays so the left pieces together hold half the values, and every left value ≤ every right value. Then the median sits right at the cut."
 ],
 "constraints": [
  "0 ≤ m, n ≤ 1000; 1 ≤ m + n ≤ 2000.",
  "Return a Double."
 ],
 "example": "[1, 3], [2]    → 2.0\n[1, 2], [3, 4] → 2.5",
 "exampleNote": "Even total: average of the two middle values.",
 "approachCount": 3,
 "best": {
  "time": "O(log min(m, n))",
  "space": "O(1)"
 },
 "prev": {
  "title": "Heaters",
  "url": "/notes/dsa/binary-search/heaters/"
 },
 "next": {
  "title": "Find K-th Smallest Pair Distance",
  "url": "/notes/dsa/binary-search/find-k-th-smallest-pair-distance/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Merge everything" time="O(m + n)" space="O(m + n)" >}}
<p><b>Idea.</b> merge into one sorted array and read the middle.</p>

<ol><li>Merge (or concatenate and sort).</li><li>Middle value(s).</li></ol>

```swift
func findMedianSortedArrays(_ a: [Int], _ b: [Int]) -> Double {
    let all = (a + b).sorted(), n = all.count
    return n % 2 == 1 ? Double(all[n / 2])
        : Double(all[n / 2 - 1] + all[n / 2]) / 2
}
```

<p class="dsa-note">Simple; misses the required log time.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Walk to the middle, two pointers" time="O(m + n)" space="O(1)" >}}
<p><b>Idea.</b> merge virtually, stopping at the middle; keep the last two values seen.</p>

<ol><li>Take the smaller head (m + n) / 2 + 1 times.</li><li>Odd → current; even → (previous + current) / 2.</li></ol>

```swift
func findMedianSortedArrays(_ a: [Int], _ b: [Int]) -> Double {
    let total = a.count + b.count
    var i = 0, j = 0, prev = 0, cur = 0
    for _ in 0...(total / 2) {
        prev = cur
        if j >= b.count || (i < a.count && a[i] <= b[j]) {
            cur = a[i]; i += 1
        } else {
            cur = b[j]; j += 1
        }
    }
    return total % 2 == 1 ? Double(cur) : Double(prev + cur) / 2
}
```

<p class="dsa-note">No extra array.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Binary search the partition of the shorter array" time="O(log min(m, n))" space="O(1)" >}}
<p><b>Idea.</b> take i values from a (the shorter) and j = half − i from b. The cut is right when a[i − 1] ≤ b[j] and b[j − 1] ≤ a[i]. Too far right in a → move left; too far left → move right.</p>

<ol><li>Ensure a is shorter; half = (m + n + 1) / 2.</li><li>Binary search i in 0…m; j = half − i.</li><li>Valid cut → median from max(lefts) and min(rights).</li></ol>

```swift
func findMedianSortedArrays(_ nums1: [Int],
                            _ nums2: [Int]) -> Double {
    let (a, b) = nums1.count <= nums2.count
        ? (nums1, nums2) : (nums2, nums1)
    let m = a.count, n = b.count, half = (m + n + 1) / 2
    var lo = 0, hi = m
    while true {
        let i = (lo + hi) / 2, j = half - i  // left takes i + j
        let aL = i > 0 ? a[i - 1] : Int.min
        let aR = i < m ? a[i] : Int.max
        let bL = j > 0 ? b[j - 1] : Int.min
        let bR = j < n ? b[j] : Int.max
        if aL <= bR && bL <= aR {  // a valid cut
            if (m + n) % 2 == 1 { return Double(max(aL, bL)) }
            return Double(max(aL, bL) + min(aR, bR)) / 2
        }
        if aL > bR { hi = i - 1 } else { lo = i + 1 }
    }
}
```

<p class="dsa-note">Missing neighbours count as ±∞.</p><p class="dsa-why"><b>Why search the shorter array?</b> Then j = half − i is always between 0 and n, so b's indices stay valid. It also makes the search O(log min(m, n)).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">a = [1, 2], b = [3, 4], half = 2 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>j</th><th>aL, aR</th><th>bL, bR</th><th>Valid?</th><th>Action</th></tr></thead><tbody><tr><td>1</td><td>1</td><td>1, 2</td><td>3, 4</td><td>bL 3 &gt; aR 2</td><td>lo = 2</td></tr><tr class="hit"><td>2</td><td>0</td><td>2, +∞</td><td>−∞, 3</td><td>yes</td><td>(max(2, −∞) + min(∞, 3)) / 2 = 2.5 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Left side {1, 2}, right side {3, 4}.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Merge</td><td>O(m + n)</td><td>O(m + n)</td><td>Simplest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Walk to middle</td><td>O(m + n)</td><td>O(1)</td><td>No extra memory</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Partition search</td><td>O(log min)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Median / k-th of <b>two sorted arrays</b> in log time → binary search a cut so lefts ≤ rights.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One array empty · arrays not overlapping · all equal · odd vs even total.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/find-median-from-data-stream/">#295 Find Median from Data Stream</a> · <a href="/notes/dsa/binary-search/find-k-th-smallest-pair-distance/">#719 Find K-th Smallest Pair Distance</a> · #2040 Kth Smallest Product of Two Sorted Arrays</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Shorter a; half = (m+n+1)/2; i in 0…m, j = half − i; valid when aL ≤ bR and bL ≤ aR; else move i.</p></div></div>
