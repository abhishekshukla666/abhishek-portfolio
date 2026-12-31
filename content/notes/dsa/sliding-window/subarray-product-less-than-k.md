---
{
 "title": "Subarray Product Less Than K",
 "lc": 713,
 "difficulty": "Medium",
 "tags": [
  "Counting window",
  "r − l + 1"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Counting subarrays",
 "weight": 19,
 "technique": "Each r adds r − l + 1",
 "description": "Count the contiguous subarrays whose product is strictly less than k. All values are positive.",
 "problem": [
  "Count the contiguous subarrays whose <b>product</b> is strictly less than <code>k</code>. All values are positive.",
  "Like counting affordable baskets on a conveyor: for each new item, every basket ending at it that stays under budget counts. If [l…r] is under budget, so is every shorter basket ending at r."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 × 10⁴; 1 ≤ nums[i] ≤ 1000; 0 ≤ k ≤ 10⁶."
 ],
 "example": "nums = [10, 5, 2, 6], k = 100 → 8\nnums = [1, 2, 3],     k = 0   → 0",
 "exampleNote": "[10, 5, 2] has product 100, which isn't less than 100.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Minimum Window Subsequence",
  "url": "/notes/dsa/sliding-window/minimum-window-subsequence/"
 },
 "next": {
  "title": "Count Number of Nice Subarrays",
  "url": "/notes/dsa/sliding-window/count-number-of-nice-subarrays/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Extend from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, multiply forward and count while the product stays below k; stop at the first failure (values ≥ 1 never bring it back down).</p>

<ol><li>product *= a[j].</li><li>≥ k → stop; else count += 1.</li></ol>

```swift
func numSubarrayProductLessThanK(_ nums: [Int],
                                 _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var product = 1
        for j in i..<nums.count {
            product *= nums[j]
            if product >= k { break }
            count += 1
        }
    }
    return count
}
```

<p class="dsa-note">The early stop also keeps the product small: no overflow.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Window, count by right end" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep the longest window ending at r with product &lt; k. Every subarray ending at r inside it also qualifies: that's r − l + 1 subarrays.</p>

<ol><li>k ≤ 1 → 0 (no product of positive Ints is &lt; 1).</li><li>product *= a[r]; while ≥ k: product /= a[l], l += 1.</li><li>count += r − l + 1.</li></ol>

```swift
func numSubarrayProductLessThanK(_ nums: [Int],
                                 _ k: Int) -> Int {
    guard k > 1 else { return 0 }
    var product = 1, l = 0, count = 0
    for r in nums.indices {
        product *= nums[r]
        while product >= k {
            product /= nums[l]
            l += 1
        }
        count += r - l + 1  // subarrays ending at r
    }
    return count
}
```

<p class="dsa-note">Division is exact because a[l] is a factor of the product.</p><p class="dsa-why"><b>Why guard k ≤ 1?</b> With k = 1 a single element already fails, and the while loop would divide down past an empty window (l &gt; r). The guard avoids that.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[10, 5, 2, 6]</code>, k = 100 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>x</th><th>Product after shrink</th><th>l</th><th>Added</th><th>count</th></tr></thead><tbody><tr><td>0</td><td>10</td><td>10</td><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>5</td><td>50</td><td>0</td><td>2</td><td>3</td></tr><tr><td>2</td><td>2</td><td>100 → 10</td><td>1</td><td>2</td><td>5</td></tr><tr class="hit"><td>3</td><td>6</td><td>60</td><td>1</td><td>3</td><td>8 ✓</td></tr></tbody></table></div>

<p class="dsa-note">At r = 3: [6], [2, 6], [5, 2, 6].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Extend from each start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Count by right end</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Count subarrays with a monotone property" → longest valid window ending at r contributes <b>r − l + 1</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k ≤ 1 → 0 · single elements ≥ k · all ones (every subarray counts).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/minimum-size-subarray-sum/">#209 Minimum Size Subarray Sum</a> · #2302 Count Subarrays With Score Less Than K · <a href="/notes/dsa/sliding-window/count-number-of-nice-subarrays/">#1248 Count Number of Nice Subarrays</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>k ≤ 1 → 0. product *= a[r]; while ≥ k: product /= a[l], l++. count += r − l + 1. O(n).</p></div></div>
