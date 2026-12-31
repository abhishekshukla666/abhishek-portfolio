---
{
 "title": "Maximum Sum Circular Subarray",
 "lc": 918,
 "difficulty": "Medium",
 "tags": [
  "Kadane variant",
  "Total − min"
 ],
 "chapter": "Kadane's Algorithm",
 "chapterNum": "07",
 "chapterSlug": "kadanes-algorithm",
 "hue": "teal",
 "subtopic": "Kadane variants",
 "weight": 6,
 "technique": "max(normal, total − min)",
 "description": "The array is circular: the end wraps to the start. Return the largest sum of a non-empty subarray, using each element at most once.",
 "problem": [
  "The array is circular: the end wraps to the start. Return the largest sum of a non-empty subarray, using each element at most once.",
  "A wrapping subarray leaves out one ordinary block in the middle. So the best wrap is the total minus the smallest middle block."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 × 10⁴; −3 × 10⁴ ≤ nums[i] ≤ 3 × 10⁴."
 ],
 "example": "[1, -2, 3, -2] → 3\n[5, -3, 5]     → 10  (5 + 5, wrapping)\n[-3, -2, -3]   → -2",
 "exampleNote": "All negative: total − min would be the empty subarray, which isn't allowed.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Product Subarray",
  "url": "/notes/dsa/kadanes-algorithm/maximum-product-subarray/"
 },
 "next": {
  "title": "Longest Turbulent Subarray",
  "url": "/notes/dsa/kadanes-algorithm/longest-turbulent-subarray/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every start, every length" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, walk up to n elements with index (i + len) % n.</p>

<ol><li>Running sum around the circle.</li><li>Keep the max.</li></ol>

```swift
func maxSubarraySumCircular(_ nums: [Int]) -> Int {
    let n = nums.count
    var best = Int.min
    for i in 0..<n {
        var sum = 0
        for len in 0..<n {
            sum += nums[(i + len) % n]
            best = max(best, sum)
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix + best suffix" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> a wrapping subarray = a prefix nums[0…i] plus a suffix starting after i. Precompute the best suffix sum from each index; combine with running prefix sums. Compare with plain Kadane.</p>

<ol><li>bestSuffix[i] = max suffix sum starting at ≥ i.</li><li>For each i: prefix(0…i) + bestSuffix[i + 1].</li><li>Answer = max(Kadane, best wrap).</li></ol>

```swift
func maxSubarraySumCircular(_ nums: [Int]) -> Int {
    let n = nums.count
    var cur = nums[0], normal = nums[0]  // plain Kadane
    for x in nums.dropFirst() { cur = max(x, cur + x); normal = max(normal, cur) }
    var bestSuffix = [Int](repeating: Int.min, count: n + 1)
    var suffix = 0
    for i in stride(from: n - 1, through: 0, by: -1) {
        suffix += nums[i]
        bestSuffix[i] = max(bestSuffix[i + 1], suffix)
    }
    var best = normal, prefix = 0
    for i in 0..<(n - 1) {
        prefix += nums[i]
        best = max(best, prefix + bestSuffix[i + 1])
    }
    return best
}
```

<p class="dsa-note">Spells out what "wrapping" means.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Total minus the minimum subarray" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> run Kadane for the max and, in the same pass, for the min. The best wrap is total − min. If every number is negative, the max is the answer (the wrap would be empty).</p>

<ol><li>Max Kadane and min Kadane together.</li><li>maxSum &lt; 0 → return maxSum.</li><li>Else max(maxSum, total − minSum).</li></ol>

```swift
func maxSubarraySumCircular(_ nums: [Int]) -> Int {
    var curMax = 0, maxSum = Int.min
    var curMin = 0, minSum = Int.max
    var total = 0
    for x in nums {
        curMax = max(x, curMax + x); maxSum = max(maxSum, curMax)
        curMin = min(x, curMin + x); minSum = min(minSum, curMin)
        total += x
    }
    return maxSum < 0 ? maxSum : max(maxSum, total - minSum)
}
```

<p class="dsa-note">One pass, four variables.</p><p class="dsa-why"><b>Why check maxSum &lt; 0?</b> When everything is negative, the minimum subarray is the whole array and total − min = 0, which would mean choosing nothing.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[5, -3, 5]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>curMax</th><th>maxSum</th><th>curMin</th><th>minSum</th><th>total</th></tr></thead><tbody><tr><td>5</td><td>5</td><td>5</td><td>5</td><td>5</td><td>5</td></tr><tr><td>−3</td><td>2</td><td>5</td><td>−3</td><td>−3</td><td>2</td></tr><tr class="hit"><td>5</td><td>7</td><td>7</td><td>2</td><td>−3</td><td>7</td></tr></tbody></table></div>

<p class="dsa-note">max(7, 7 − (−3)) = 10: the wrap [5, | 5] skips −3.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix + best suffix</td><td>O(n)</td><td>O(n)</td><td>Explicit wrap</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Total − min</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Max subarray on a <b>circle</b> → max(normal Kadane, total − min Kadane), unless all negative.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All negative → max element · single element · the whole array is the best (no wrap needed).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/maximum-subarray/">#53 Maximum Subarray</a> · #2134 Minimum Swaps to Group All 1's Together II · <a href="/notes/dsa/sliding-window/maximum-points-you-can-obtain-from-cards/">#1423 Maximum Points You Can Obtain from Cards</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>One pass: max Kadane, min Kadane, total. All negative → maxSum; else max(maxSum, total − minSum).</p></div></div>
