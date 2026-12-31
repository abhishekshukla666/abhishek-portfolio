---
{
 "title": "Constrained Subsequence Sum",
 "lc": 1425,
 "difficulty": "Hard",
 "tags": [
  "DP",
  "Monotonic deque"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "Optimizing transitions with a deque",
 "weight": 13,
 "technique": "dp[i] = nums[i] + max(0, best dp in the last k)",
 "description": "Return the maximum sum of a non-empty subsequence where every two consecutive chosen indices are at most k apart.",
 "problem": [
  "Return the maximum sum of a non-empty subsequence where every two consecutive chosen indices are at most k apart.",
  "dp[i] = best sum of a valid subsequence ending at i = nums[i] plus the best dp among the previous k, or nothing if that best is negative (start fresh). The answer is the maximum dp. As in Jump Game VI, the window maximum comes from a monotonic deque."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴."
 ],
 "example": "[10, 2, -10, 5, 20], k = 2 → 37\n[-1, -2, -3], k = 1 → -1\n[10, -2, -10, -5, 20], k = 2 → 23",
 "exampleNote": "First: 10 + 2 + 5 + 20 (skipping −10 is a gap of 2).",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Jump Game VI",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/jump-game-vi/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan the window for each i" time="O(n · k)" space="O(n)" >}}
<p><b>Idea.</b> look back up to k positions for the best dp; add it only if positive.</p>

<ol><li>best = max(dp[i − k …&lt; i]) or 0.</li><li>dp[i] = nums[i] + max(0, best).</li><li>Return max(dp).</li></ol>

```swift
func constrainedSubsetSum(_ nums: [Int], _ k: Int) -> Int {
    var dp = nums
    for i in nums.indices {
        let best = dp[max(0, i - k)..<i].max() ?? 0
        dp[i] = nums[i] + max(0, best)  // extend, or start fresh
    }
    return dp.max()!
}
```

<p class="dsa-note">Clear, but quadratic for large k.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Max-heap of (dp, index)" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> the heap top (after dropping expired indices) is the best dp in the window.</p>

<ol><li>Pop tops with index &lt; i − k.</li><li>v = nums[i] + max(0, top or 0).</li><li>best = max(best, v); push (v, i).</li></ol>

```swift
func constrainedSubsetSum(_ nums: [Int], _ k: Int) -> Int {
    var h = Heap<(Int, Int)> { $0.0 > $1.0 }  // (dp, index)
    var best = Int.min
    for (i, x) in nums.enumerated() {
        while let t = h.top, t.1 < i - k { h.pop() }
        let v = x + max(0, h.top?.0 ?? 0)
        best = max(best, v)
        h.push((v, i))
    }
    return best
}
```

<p class="dsa-note">Same lazy deletion as Jump Game VI.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Monotonic deque" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> indices with decreasing dp; the front is the window maximum. Drop the front when it expires, pop dominated values from the back.</p>

<ol><li>Front expired → drop.</li><li>dp[i] = nums[i] + max(0, dp[front]).</li><li>Pop back ≤ dp[i]; push i; track the best.</li></ol>

```swift
func constrainedSubsetSum(_ nums: [Int], _ k: Int) -> Int {
    var dp = nums, dq: [Int] = [], head = 0, best = Int.min
    for i in nums.indices {
        if head < dq.count && dq[head] < i - k { head += 1 }
        let window = head < dq.count ? dp[dq[head]] : 0
        dp[i] = nums[i] + max(0, window)
        best = max(best, dp[i])
        while dq.count > head && dp[dq.last!] <= dp[i] {
            dq.removeLast()
        }
        dq.append(i)
    }
    return best
}
```

<p class="dsa-note">An empty deque only happens at i = 0.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[10, 2, -10, 5, 20], k = 2 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Window max</th><th>dp[i]</th><th>Deque after</th></tr></thead><tbody><tr><td>0</td><td>none</td><td>10</td><td>0</td></tr><tr><td>1</td><td>10</td><td>12</td><td>1</td></tr><tr><td>2</td><td>12</td><td>2</td><td>1 2</td></tr><tr><td>3</td><td>12</td><td>17</td><td>3</td></tr><tr class="hit"><td>4</td><td>17</td><td>37</td><td>4 → 37 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Window scan</td><td>O(n · k)</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Max-heap</td><td>O(n log n)</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Monotonic deque</td><td>O(n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Best subsequence with <b>gaps at most k</b> → dp + window max via deque; add max(0, …) to allow fresh starts.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All negative → the largest single value · k = 1 → Kadane-like · k ≥ n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/jump-game-vi/">#1696 Jump Game VI</a> · <a href="/notes/dsa/kadanes-algorithm/maximum-subarray/">#53 Maximum Subarray</a> · <a href="/notes/dsa/queues/sliding-window-maximum/">#239 Sliding Window Maximum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[i] = nums[i] + max(0, deque front); keep the deque decreasing.</p></div></div>
