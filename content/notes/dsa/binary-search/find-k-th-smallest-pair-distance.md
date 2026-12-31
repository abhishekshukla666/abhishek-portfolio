---
{
 "title": "Find K-th Smallest Pair Distance",
 "lc": 719,
 "difficulty": "Hard",
 "tags": [
  "Search the answer",
  "Count with two pointers"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search advanced",
 "weight": 24,
 "technique": "Count pairs ≤ d, search d",
 "description": "The distance of a pair (i k-th smallest distance among all pairs.",
 "problem": [
  "The distance of a pair (i &lt; j) is |nums[i] − nums[j]|. Return the <b>k-th smallest</b> distance among all pairs.",
  "Don't list the n² distances. Instead, guess a distance d and count how many pairs are within d; the answer is the smallest d with at least k pairs."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁴; 0 ≤ nums[i] ≤ 10⁶; 1 ≤ k ≤ n(n − 1)/2."
 ],
 "example": "[1, 3, 1], k = 1 → 0   (1, 1)\n[1, 1, 1], k = 2 → 0\n[1, 6, 1], k = 3 → 5",
 "exampleNote": "Distances of [1, 6, 1]: 0, 5, 5.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n + n log W)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Median of Two Sorted Arrays",
  "url": "/notes/dsa/binary-search/median-of-two-sorted-arrays/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="List and sort every distance" time="O(n² log n)" space="O(n²)" >}}
<p><b>Idea.</b> compute all pair distances, sort, take the k-th.</p>

<ol><li>n(n − 1)/2 distances.</li><li>Sort; index k − 1.</li></ol>

```swift
func smallestDistancePair(_ nums: [Int], _ k: Int) -> Int {
    var all: [Int] = []
    for i in nums.indices {
        for j in (i + 1)..<nums.count { all.append(abs(nums[i] - nums[j])) }
    }
    return all.sorted()[k - 1]
}
```

<p class="dsa-note">5 × 10⁷ distances at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Count distances in buckets" time="O(n² + W)" space="O(W)" >}}
<p><b>Idea.</b> distances are 0…W where W = max − min. Count each distance in an array, then walk until k are used up.</p>

<ol><li>count[d] += 1 for every pair.</li><li>Subtract counts from k until it reaches ≤ 0.</li></ol>

```swift
func smallestDistancePair(_ nums: [Int], _ k: Int) -> Int {
    let w = nums.max()! - nums.min()!
    var count = [Int](repeating: 0, count: w + 1)
    for i in nums.indices {
        for j in (i + 1)..<nums.count { count[abs(nums[i] - nums[j])] += 1 }
    }
    var left = k
    for d in 0...w {
        left -= count[d]
        if left <= 0 { return d }
    }
    return w
}
```

<p class="dsa-note">Still visits every pair.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Binary search d, count pairs with a window" time="O(n log n + n log W)" space="O(1) extra" >}}
<p><b>Idea.</b> after sorting, pairs with distance ≤ d ending at r are those with l in a window: move l right while a[r] − a[l] &gt; d. That counts all pairs ≤ d in O(n). Then binary search the first d with count ≥ k.</p>

<ol><li>Sort; lo = 0, hi = max − min.</li><li>count(mid) ≥ k → hi = mid; else lo = mid + 1.</li><li>count: sliding window adding r − l per r.</li></ol>

```swift
func smallestDistancePair(_ nums: [Int], _ k: Int) -> Int {
    let a = nums.sorted()
    func pairs(within d: Int) -> Int {  // pairs with distance <= d
        var count = 0, l = 0
        for r in a.indices {
            while a[r] - a[l] > d { l += 1 }
            count += r - l
        }
        return count
    }
    var lo = 0, hi = a.last! - a[0]
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if pairs(within: mid) >= k { hi = mid } else { lo = mid + 1 }
    }
    return lo
}
```

<p class="dsa-note">Search on the answer + a sliding-window check.</p><p class="dsa-why"><b>Why is lo always a real distance?</b> The first d with count ≥ k is exactly the k-th smallest: count(d − 1) &lt; k ≤ count(d) means some pair has distance exactly d.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 6, 1]</code> → sorted [1, 1, 6], k = 3 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>Pairs ≤ mid</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>5</td><td>2</td><td>1</td><td>&lt; 3 → lo = 3</td></tr><tr><td>3</td><td>5</td><td>4</td><td>1</td><td>lo = 5</td></tr><tr class="hit"><td>5</td><td>5</td><td>—</td><td>—</td><td>→ 5 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Only the pair (1, 1) is within 4; all three pairs are within 5.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort all distances</td><td>O(n² log n)</td><td>O(n²)</td><td>Small n</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Bucket counts</td><td>O(n² + W)</td><td>O(W)</td><td>Small values</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Search + window count</td><td>O(n log n + n log W)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"<b>k-th smallest</b>" of something you can't list cheaply → binary search the value, count how many are ≤ it.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicates (distance 0) · k = 1 · k = all pairs → max − min.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/kth-smallest-element-in-a-sorted-matrix/">#378 Kth Smallest Element in a Sorted Matrix</a> · #668 Kth Smallest Number in Multiplication Table · <a href="/notes/dsa/binary-search/median-of-two-sorted-arrays/">#4 Median of Two Sorted Arrays</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; search d in [0, max − min]; count pairs ≤ d with a window (count += r − l); first d with count ≥ k.</p></div></div>
