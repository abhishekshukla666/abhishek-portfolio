---
{
 "title": "Continuous Subarrays",
 "lc": 2762,
 "difficulty": "Medium",
 "tags": [
  "Monotonic deque",
  "Sliding window",
  "Counting"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Monotonic deque",
 "weight": 11,
 "technique": "Count windows ending at right",
 "description": "A subarray is continuous if every pair in it differs by at most 2. Count all continuous subarrays.",
 "problem": [
  "A subarray is continuous if every pair in it differs by at most 2. Count all continuous subarrays.",
  "For each right end, the valid starts are left…right, so add right − left + 1. The window itself is #1438 with limit 2."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵.",
  "The answer can exceed 32 bits."
 ],
 "example": "[5, 4, 2, 4] → 8\n[1, 2, 3]    → 6",
 "exampleNote": "[5, 4, 2] fails: 5 − 2 = 3.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Longest Continuous Subarray With Absolute Diff ≤ Limit",
  "url": "/notes/dsa/queues/longest-continuous-subarray-with-absolute-diff-limit/"
 },
 "next": {
  "title": "Find the Most Competitive Subsequence",
  "url": "/notes/dsa/queues/find-the-most-competitive-subsequence/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every start, stop when it breaks" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> extend each start, counting until max − min &gt; 2.</p>

<ol><li>Track mx, mn.</li><li>Break on mx − mn &gt; 2; else count += 1.</li></ol>

```swift
func continuousSubarrays(_ nums: [Int]) -> Int {
    var total = 0
    for i in nums.indices {
        var mx = nums[i], mn = nums[i]
        for j in i..<nums.count {
            mx = max(mx, nums[j]); mn = min(mn, nums[j])
            if mx - mn > 2 { break }
            total += 1
        }
    }
    return total
}
```

<p class="dsa-note">All-equal arrays make it quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Window with max / min deques, count per right" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep the longest valid window ending at right; every start inside it gives a valid subarray.</p>

<ol><li>Maintain both deques as in #1438.</li><li>Shrink while max − min &gt; 2.</li><li>total += right − left + 1.</li></ol>

```swift
func continuousSubarrays(_ nums: [Int]) -> Int {
    var maxQ: [Int] = [], minQ: [Int] = []
    var mh = 0, nh = 0, left = 0, total = 0
    for (right, x) in nums.enumerated() {
        while maxQ.count > mh && nums[maxQ.last!] <= x {
            maxQ.removeLast()
        }
        while minQ.count > nh && nums[minQ.last!] >= x {
            minQ.removeLast()
        }
        maxQ.append(right); minQ.append(right)
        while nums[maxQ[mh]] - nums[minQ[nh]] > 2 {
            left += 1
            if maxQ[mh] < left { mh += 1 }
            if minQ[nh] < left { nh += 1 }
        }
        total += right - left + 1  // starts left…right
    }
    return total
}
```

<p class="dsa-note">"Count subarrays" = sum of window sizes.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[5, 4, 2, 4]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>right, x</th><th>Window</th><th>Adds</th><th>total</th></tr></thead><tbody><tr><td>0, 5</td><td>[5]</td><td>1</td><td>1</td></tr><tr><td>1, 4</td><td>[5, 4]</td><td>2</td><td>3</td></tr><tr><td>2, 2</td><td>[4, 2] (5 − 2 &gt; 2)</td><td>2</td><td>5</td></tr><tr class="hit"><td>3, 4</td><td>[4, 2, 4]</td><td>3</td><td>8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All starts</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Deques + count</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count subarrays with max − min ≤ k → shrinkable window with <b>max / min deques</b>, add the window size.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single element · all equal (n(n + 1)/2) · alternating big jumps.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/longest-continuous-subarray-with-absolute-diff-limit/">#1438 Longest Continuous Subarray With Absolute Diff ≤ Limit</a> · <a href="/notes/dsa/queues/count-partitions-with-max-min-difference-at-most-k/">#3578 Count Partitions With Max-Min Difference at Most K</a> · <a href="/notes/dsa/sliding-window/subarray-product-less-than-k/">#713 Subarray Product Less Than K</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Same window as #1438 with limit 2; total += right − left + 1.</p></div></div>
