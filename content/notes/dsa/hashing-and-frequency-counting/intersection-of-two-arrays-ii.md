---
{
 "title": "Intersection of Two Arrays II",
 "lc": 350,
 "difficulty": "Easy",
 "tags": [
  "Counting",
  "Two pointers"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Lookup and complement",
 "weight": 5,
 "technique": "Count the smaller array",
 "description": "Return the intersection of two arrays, keeping multiplicity: a value appears as many times as it appears in both. Any order.",
 "problem": [
  "Return the intersection of two arrays, <b>keeping multiplicity</b>: a value appears as many times as it appears in both. Any order.",
  "Like matching socks from two drawers: you get as many pairs of a colour as the drawer with fewer of that colour allows."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 1000; 0 ≤ values ≤ 1000.",
  "Follow-ups: sorted input? one array much smaller? one too big for memory?"
 ],
 "example": "nums1 = [1, 2, 2, 1], nums2 = [2, 2]\n→ [2, 2]\n\nnums1 = [4, 9, 5], nums2 = [9, 4, 9, 8, 4]\n→ [4, 9] (any order)",
 "exampleNote": "2 appears twice in both, so twice in the answer.",
 "approachCount": 3,
 "best": {
  "time": "O(m + n)",
  "space": "O(min(m, n))"
 },
 "prev": {
  "title": "Contains Duplicate II",
  "url": "/notes/dsa/hashing-and-frequency-counting/contains-duplicate-ii/"
 },
 "next": {
  "title": "Longest Consecutive Sequence",
  "url": "/notes/dsa/hashing-and-frequency-counting/longest-consecutive-sequence/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Find and remove in the other array" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> for each value of nums1, find a matching value in a copy of nums2 and remove it so it can't be reused.</p>

<ol><li>Found in the pool → add to the result, remove from the pool.</li></ol>

```swift
func intersect(_ nums1: [Int], _ nums2: [Int]) -> [Int] {
    var pool = nums2
    var result: [Int] = []
    for x in nums1 {
        if let i = pool.firstIndex(of: x) {
            result.append(x)
            pool.remove(at: i)
        }
    }
    return result
}
```

<p class="dsa-note">Each search and removal is linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort both, two pointers" time="O(m log m + n log n)" space="O(m + n)" >}}
<p><b>Idea.</b> walk two sorted arrays together: advance the smaller side, and take the value when both are equal.</p>

<ol><li>Sort both.</li><li>a &lt; b → i += 1; a &gt; b → j += 1; equal → take, advance both.</li></ol>

```swift
func intersect(_ nums1: [Int], _ nums2: [Int]) -> [Int] {
    let a = nums1.sorted(), b = nums2.sorted()
    var i = 0, j = 0
    var result: [Int] = []
    while i < a.count && j < b.count {
        if a[i] < b[j] { i += 1 }
        else if a[i] > b[j] { j += 1 }
        else { result.append(a[i]); i += 1; j += 1 }
    }
    return result
}
```

<p class="dsa-note">The answer to "what if the arrays are already sorted?": O(m + n), O(1).</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Count the smaller array" time="O(m + n)" space="O(min(m, n))" >}}
<p><b>Idea.</b> count the smaller array in a dictionary, then walk the larger one and spend those counts.</p>

<ol><li>Count the smaller array.</li><li>For each x of the other: count &gt; 0 → take it, decrement.</li></ol>

```swift
func intersect(_ nums1: [Int], _ nums2: [Int]) -> [Int] {
    let (small, large) = nums1.count <= nums2.count
        ? (nums1, nums2) : (nums2, nums1)
    var count: [Int: Int] = [:]
    for x in small { count[x, default: 0] += 1 }
    var result: [Int] = []
    for x in large where count[x, default: 0] > 0 {
        result.append(x)
        count[x]! -= 1
    }
    return result
}
```

<p class="dsa-note">Memory depends only on the smaller array.</p><p class="dsa-why"><b>Follow-up, the big array on disk:</b> count the array that fits in memory, then stream the other one in chunks through the same loop. If neither fits, sort both externally and use two pointers.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums1 = <code>[1, 2, 2, 1]</code>, nums2 = <code>[2, 2]</code> · approach 3 (count the smaller: {2: 2})</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x (from nums1)</th><th>count[x] before</th><th>Taken?</th><th>result</th></tr></thead><tbody><tr><td>1</td><td>0</td><td>no</td><td>[]</td></tr><tr><td>2</td><td>2</td><td>yes</td><td>[2]</td></tr><tr><td>2</td><td>1</td><td>yes</td><td>[2, 2]</td></tr><tr class="hit"><td>1</td><td>0</td><td>no</td><td>[2, 2] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each 2 in the smaller array is used once.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Find and remove</td><td>O(m · n)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort + two pointers</td><td>O(m log m + n log n)</td><td>O(m + n)</td><td>Input already sorted</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Count the smaller</td><td>O(m + n)</td><td>O(min)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Intersection <b>with counts</b> → count one side, spend on the other. Sorted input → two pointers.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No common values → [] · one array a subset of the other · many repeats of one value.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#349 Intersection of Two Arrays · #1002 Find Common Characters · #2215 Find the Difference of Two Arrays</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Count the smaller array; for each x in the larger, if count[x] > 0 take it and decrement. O(m + n).</p></div></div>
