---
{
 "title": "Merge Sorted Array",
 "lc": 88,
 "difficulty": "Easy",
 "tags": [
  "Merge",
  "Fill from the back"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Two sequences (parallel pointers)",
 "weight": 18,
 "technique": "Three pointers from the end",
 "description": "nums1 holds m sorted values followed by n empty slots (zeros); nums2 holds n sorted values. Merge nums2 into nums1 in place so nums1 ends up sorted.",
 "problem": [
  "<code>nums1</code> holds m sorted values followed by n empty slots (zeros); <code>nums2</code> holds n sorted values. Merge nums2 into nums1 <b>in place</b> so nums1 ends up sorted.",
  "Like merging two sorted queues into a row of seats: start filling the <b>last</b> seat with the tallest person, so nobody already seated gets bumped."
 ],
 "constraints": [
  "0 ≤ m, n ≤ 200; nums1.count = m + n.",
  "Follow-up: O(m + n) time."
 ],
 "example": "nums1 = [1, 2, 3, 0, 0, 0], m = 3\nnums2 = [2, 5, 6],          n = 3\nnums1 → [1, 2, 2, 3, 5, 6]",
 "exampleNote": "The trailing zeros are just space, not values.",
 "approachCount": 3,
 "best": {
  "time": "O(m + n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Sort Colors",
  "url": "/notes/dsa/two-pointers/sort-colors/"
 },
 "next": {
  "title": "Merge Strings Alternately",
  "url": "/notes/dsa/two-pointers/merge-strings-alternately/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Copy in, then sort" time="O((m + n) log(m + n))" space="O(m + n)" >}}
<p><b>Idea.</b> put nums2 into the empty slots and sort the whole array.</p>

<ol><li>nums1 = first m values + nums2.</li><li>Sort.</li></ol>

```swift
func merge(_ nums1: inout [Int], _ m: Int,
           _ nums2: [Int], _ n: Int) {
    nums1 = Array(nums1[..<m]) + nums2
    nums1.sort()
}
```

<p class="dsa-note">Ignores that both inputs are already sorted.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Merge forward from a copy" time="O(m + n)" space="O(m)" >}}
<p><b>Idea.</b> copy nums1's real values aside, then do the classic merge into nums1 from the front.</p>

<ol><li><code>a</code> = copy of the first m values.</li><li>Take the smaller front of a or nums2 into nums1[k].</li></ol>

```swift
func merge(_ nums1: inout [Int], _ m: Int,
           _ nums2: [Int], _ n: Int) {
    let a = Array(nums1[..<m])
    var i = 0, j = 0
    for k in 0..<(m + n) {
        if j == n || (i < m && a[i] <= nums2[j]) {
            nums1[k] = a[i]; i += 1
        } else {
            nums1[k] = nums2[j]; j += 1
        }
    }
}
```

<p class="dsa-note">Linear, but needs the copy: writing forward would overwrite unread values.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Merge backward into the free space" time="O(m + n)" space="O(1)" >}}
<p><b>Idea.</b> the free slots are at the <b>end</b>. Fill from the back with the larger of the two last values; the write position never overtakes an unread value of nums1.</p>

<ol><li>i = m − 1, j = n − 1, k = m + n − 1.</li><li>Larger of nums1[i], nums2[j] goes to k.</li><li>Stop when nums2 is used up.</li></ol>

```swift
func merge(_ nums1: inout [Int], _ m: Int,
           _ nums2: [Int], _ n: Int) {
    var i = m - 1, j = n - 1, k = m + n - 1
    while j >= 0 {
        if i >= 0 && nums1[i] > nums2[j] {
            nums1[k] = nums1[i]; i -= 1
        } else {
            nums1[k] = nums2[j]; j -= 1
        }
        k -= 1
    }
}
```

<p class="dsa-note">Leftover nums1 values are already in place.</p><p class="dsa-why"><b>Why the loop stops at j &lt; 0:</b> once nums2 is placed, the remaining nums1[0…i] are already sorted and already where they belong. <b>Why it's safe:</b> k − i = j + 1 ≥ 1 while nums2 has values left, so k is always ahead of i.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>k</th><th>nums1[i]</th><th>nums2[j]</th><th>Placed</th><th>nums1 after</th></tr></thead><tbody><tr><td>5</td><td class=mono>3</td><td class=mono>6</td><td class=mono>6</td><td class=mono>[1, 2, 3, 0, 0, 6]</td></tr><tr><td>4</td><td class=mono>3</td><td class=mono>5</td><td class=mono>5</td><td class=mono>[1, 2, 3, 0, 5, 6]</td></tr><tr><td>3</td><td class=mono>3</td><td class=mono>2</td><td class=mono>3</td><td class=mono>[1, 2, 3, 3, 5, 6]</td></tr><tr class="hit"><td>2</td><td class=mono>2</td><td class=mono>2</td><td class=mono>2 (from nums2)</td><td class=mono>[1, 2, 2, 3, 5, 6] ✓</td></tr></tbody></table></div>

<p class="dsa-note">On a tie nums2's value goes first; j becomes −1 and the loop stops.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Copy + sort</td><td>O((m+n) log)</td><td>O(m + n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Forward merge</td><td>O(m + n)</td><td>O(m)</td><td>Classic merge</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Backward merge</td><td>O(m + n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Merge into an array that has <b>free space at the end</b> → fill from the back, largest first.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>m = 0 (copy nums2 in) · n = 0 (nothing to do) · equal values · all of nums2 smaller than nums1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/merge-two-sorted-lists/">#21 Merge Two Sorted Lists</a> · <a href="/notes/dsa/two-pointers/squares-of-a-sorted-array/">#977 Squares of a Sorted Array</a> · #1213 Intersection of Three Sorted Arrays</p></div><div class="tk hue-green"><span class="num">In one line</span><p>i = m − 1, j = n − 1, k = end. While j ≥ 0: put the larger of nums1[i], nums2[j] at k. O(m + n), O(1).</p></div></div>
