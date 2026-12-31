---
{
 "title": "Jump Game VI",
 "lc": 1696,
 "difficulty": "Medium",
 "tags": [
  "DP",
  "Monotonic deque",
  "Sliding window max"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "Optimizing transitions with a deque",
 "weight": 12,
 "technique": "dp[i] = nums[i] + max of the last k dp values",
 "description": "Start at index 0; from i you may jump 1 … k steps forward. Your score is the sum of the values you land on (including both ends). Return the maximum score ",
 "problem": [
  "Start at index 0; from i you may jump 1 … k steps forward. Your score is the sum of the values you land on (including both ends). Return the maximum score at the last index.",
  "dp[i] = nums[i] + max(dp[i − k … i − 1]). The work is the window maximum. A heap gives it in log time; a deque of indices with decreasing dp gives it in O(1) amortised, exactly like Sliding Window Maximum."
 ],
 "constraints": [
  "1 ≤ n, k ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴."
 ],
 "example": "[1, -1, -2, 4, -7, 3], k = 2 → 7\n[10, -5, -2, 4, 0, 3], k = 3 → 17",
 "exampleNote": "First: 1 → −1 → 4 → 3.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Number of Ways to Paint N × 3 Grid",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/number-of-ways-to-paint-n-3-grid/"
 },
 "next": {
  "title": "Constrained Subsequence Sum",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/constrained-subsequence-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan the window for each i" time="O(n · k)" space="O(n)" >}}
<p><b>Idea.</b> compute the window maximum directly every time.</p>

<ol><li>dp = nums.</li><li>dp[i] = nums[i] + max(dp[max(0, i − k) ..&lt; i]).</li><li>Return the last dp.</li></ol>

```swift
func maxResult(_ nums: [Int], _ k: Int) -> Int {
    var dp = nums
    for i in 1..<nums.count {
        dp[i] = nums[i] + dp[max(0, i - k)..<i].max()!
    }
    return dp.last!
}
```

<p class="dsa-note">10¹⁰ steps in the worst case.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Max-heap of (score, index)" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> the heap top is the best earlier score; discard tops whose index has slid out of the window.</p>

<ol><li>Push (nums[0], 0).</li><li>Pop tops with index &lt; i − k.</li><li>score = nums[i] + top; push it.</li></ol>

```swift
func maxResult(_ nums: [Int], _ k: Int) -> Int {
    var h = Heap<(Int, Int)> { $0.0 > $1.0 }  // (score, index)
    h.push((nums[0], 0))
    var score = nums[0]
    for i in 1..<nums.count {
        while h.top!.1 < i - k { h.pop() }  // too far back
        score = nums[i] + h.top!.0
        h.push((score, i))
    }
    return score
}
```

<p class="dsa-note">Lazy removal: out-of-window entries are only dropped when they surface.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Monotonic deque" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> keep indices whose dp values decrease from front to back. The front is the window maximum; a new dp value removes smaller ones from the back because they can never be the max again.</p>

<ol><li>Front index &lt; i − k → drop it.</li><li>dp[i] = nums[i] + dp[front].</li><li>Pop back while dp[back] ≤ dp[i]; push i.</li></ol>

```swift
func maxResult(_ nums: [Int], _ k: Int) -> Int {
    var dp = nums, dq = [0], head = 0  // dq: dp decreasing
    for i in 1..<nums.count {
        if dq[head] < i - k { head += 1 }  // front left the window
        dp[i] = nums[i] + dp[dq[head]]
        while dq.count > head && dp[dq.last!] <= dp[i] {
            dq.removeLast()  // dominated by i
        }
        dq.append(i)
    }
    return dp.last!
}
```

<p class="dsa-note">Array + head index works as a deque: front pops move head, back pops use removeLast.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, -1, -2, 4, -7, 3], k = 2 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>dp[i]</th><th>Deque (indices) after</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>−1 + 1 = 0</td><td>0 1</td></tr><tr><td>2</td><td>−2 + 1 = −1</td><td>0 1 2</td></tr><tr><td>3</td><td>4 + 0 = 4</td><td>3</td></tr><tr><td>4</td><td>−7 + 4 = −3</td><td>3 4</td></tr><tr class="hit"><td>5</td><td>3 + 4 = 7</td><td>5 → 7 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Window scan</td><td>O(n · k)</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Max-heap</td><td>O(n log n)</td><td>O(n)</td><td>Simple to write</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Monotonic deque</td><td>O(n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>dp[i] uses the <b>max (or min) of a sliding window</b> of earlier dp → monotonic deque.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → nums[0] · k ≥ n · all negative values (you still must land on the end).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/constrained-subsequence-sum/">#1425 Constrained Subsequence Sum</a> · <a href="/notes/dsa/queues/sliding-window-maximum/">#239 Sliding Window Maximum</a> · <a href="/notes/dsa/greedy/jump-game-vii/">#1871 Jump Game VII</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>drop expired front; dp = nums[i] + dp[front]; pop back ≤ dp[i]; push i.</p></div></div>
