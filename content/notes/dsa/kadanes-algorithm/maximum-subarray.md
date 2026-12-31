---
{
 "title": "Maximum Subarray",
 "lc": 53,
 "difficulty": "Medium",
 "tags": [
  "Kadane",
  "Extend or restart"
 ],
 "chapter": "Kadane's Algorithm",
 "chapterNum": "07",
 "chapterSlug": "kadanes-algorithm",
 "hue": "teal",
 "subtopic": "Classic kadane",
 "weight": 2,
 "technique": "Best sum ending here",
 "description": "Return the largest sum of any non-empty contiguous subarray.",
 "problem": [
  "Return the largest sum of any non-empty contiguous subarray.",
  "Like a running streak of profits: carry yesterday's total forward while it helps. The moment the carried total is negative, start fresh from today."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴.",
  "Follow-up: divide and conquer."
 ],
 "example": "[-2, 1, -3, 4, -1, 2, 1, -5, 4]\n→ 6   ([4, -1, 2, 1])\n[1] → 1\n[5, 4, -1, 7, 8] → 23",
 "exampleNote": "All-negative arrays return their largest element.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Best Time to Buy and Sell Stock",
  "url": "/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock/"
 },
 "next": {
  "title": "Best Time to Buy and Sell Stock II",
  "url": "/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Running sum from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each start, extend and keep the best running sum.</p>

<ol><li>sum += nums[j]; best = max(best, sum).</li></ol>

```swift
func maxSubArray(_ nums: [Int]) -> Int {
    var best = nums[0]
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            best = max(best, sum)
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Divide and conquer" time="O(n log n)" space="O(log n)" >}}
<p><b>Idea.</b> the best subarray is in the left half, in the right half, or crosses the middle. The crossing one is the best suffix of the left plus the best prefix of the right.</p>

<ol><li>Recurse on both halves.</li><li>Best crossing sum: scan out from mid both ways.</li><li>Return the max of the three.</li></ol>

```swift
func maxSubArray(_ nums: [Int]) -> Int {
    func best(_ lo: Int, _ hi: Int) -> Int {
        if lo == hi { return nums[lo] }
        let mid = (lo + hi) / 2
        var sum = 0, leftBest = Int.min
        for i in stride(from: mid, through: lo, by: -1) {
            sum += nums[i]; leftBest = max(leftBest, sum)
        }
        sum = 0
        var rightBest = Int.min
        for i in (mid + 1)...hi {
            sum += nums[i]; rightBest = max(rightBest, sum)
        }
        return max(best(lo, mid), best(mid + 1, hi),
                   leftBest + rightBest)
    }
    return best(0, nums.count - 1)
}
```

<p class="dsa-note">The follow-up answer; also the idea behind segment-tree versions.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Kadane: extend or restart" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> cur = the best sum of a subarray <b>ending at i</b>. It's either nums[i] alone or nums[i] added to the best ending at i − 1, whichever is larger.</p>

<ol><li>cur = max(x, cur + x).</li><li>best = max(best, cur).</li></ol>

```swift
func maxSubArray(_ nums: [Int]) -> Int {
    var cur = nums[0], best = nums[0]
    for x in nums.dropFirst() {
        cur = max(x, cur + x)  // extend, or restart at x
        best = max(best, cur)
    }
    return best
}
```

<p class="dsa-note">Start both at nums[0] so all-negative input works.</p><p class="dsa-why"><b>It's DP in disguise:</b> dp[i] = max(nums[i], dp[i − 1] + nums[i]) only needs dp[i − 1], so one variable replaces the array. To return the subarray, remember the index where cur last restarted.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[-2, 1, -3, 4, -1, 2, 1, -5, 4]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>cur = max(x, cur + x)</th><th>best</th></tr></thead><tbody><tr><td>−2</td><td>−2 (start)</td><td>−2</td></tr><tr><td>1</td><td>1 (restart)</td><td>1</td></tr><tr><td>−3</td><td>−2</td><td>1</td></tr><tr><td>4</td><td>4 (restart)</td><td>4</td></tr><tr><td>−1, 2, 1</td><td>3, 5, 6</td><td>6</td></tr><tr class="hit"><td>−5, 4</td><td>1, 5</td><td>6 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The winning run starts at the restart on 4.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Divide and conquer</td><td>O(n log n)</td><td>O(log n)</td><td>Follow-up</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Kadane</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Best <b>contiguous</b> sum → Kadane: best ending here = max(x, previous + x).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All negative → max element · single element · zeros · don't start best at 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/maximum-product-subarray/">#152 Maximum Product Subarray</a> · <a href="/notes/dsa/kadanes-algorithm/maximum-sum-circular-subarray/">#918 Maximum Sum Circular Subarray</a> · <a href="/notes/dsa/kadanes-algorithm/maximum-subarray-sum-with-one-deletion/">#1186 Maximum Subarray Sum with One Deletion</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>cur = max(x, cur + x); best = max(best, cur); both start at nums[0]. O(n), O(1).</p></div></div>
