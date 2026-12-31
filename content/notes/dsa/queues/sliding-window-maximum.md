---
{
 "title": "Sliding Window Maximum",
 "lc": 239,
 "difficulty": "Hard",
 "tags": [
  "Monotonic deque",
  "Sliding window"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Monotonic deque",
 "weight": 14,
 "technique": "Deque of indices, values decreasing",
 "description": "Return the maximum of every window of size k as it slides from left to right.",
 "problem": [
  "Return the maximum of every window of size k as it slides from left to right.",
  "A value that has a bigger value after it in the window can never be the maximum again, so throw it away. What's left is decreasing, and its front is the answer."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵."
 ],
 "example": "[1,3,-1,-3,5,3,6,7], k = 3\n→ [3, 3, 5, 5, 6, 7]",
 "exampleNote": "6 windows for n = 8, k = 3.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Count Partitions With Max-Min Difference at Most K",
  "url": "/notes/dsa/queues/count-partitions-with-max-min-difference-at-most-k/"
 },
 "next": {
  "title": "Shortest Subarray with Sum at Least K",
  "url": "/notes/dsa/queues/shortest-subarray-with-sum-at-least-k/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Max of every window" time="O(n · k)" space="O(1) extra" >}}
<p><b>Idea.</b> compute each window's max directly.</p>

<ol><li>For each start: max of nums[i..&lt;i + k].</li></ol>

```swift
func maxSlidingWindow(_ nums: [Int], _ k: Int) -> [Int] {
    (0...(nums.count - k)).map { i in
        nums[i..<(i + k)].max()!
    }
}
```

<p class="dsa-note">10¹⁰ steps at the limits.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Block prefix / suffix maxima" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> cut the array into blocks of k. Every window covers the end of one block and the start of the next: its max is suffixMax[i] combined with prefixMax[i + k − 1].</p>

<ol><li>left[i] = max from the block start to i.</li><li>right[i] = max from i to the block end.</li><li>Answer = max(right[i], left[i + k − 1]).</li></ol>

```swift
func maxSlidingWindow(_ nums: [Int], _ k: Int) -> [Int] {
    let n = nums.count
    var left = nums, right = nums  // within-block maxima
    for i in 1..<n where i % k != 0 {
        left[i] = max(left[i - 1], nums[i])
    }
    for i in stride(from: n - 2, through: 0, by: -1)
    where (i + 1) % k != 0 {
        right[i] = max(right[i + 1], nums[i])
    }
    return (0...(n - k)).map { max(right[$0], left[$0 + k - 1]) }
}
```

<p class="dsa-note">No deque at all: two passes and a lookup.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Monotonic deque" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep indices whose values decrease from front to back. A new value removes smaller ones from the back; the front leaves when it slides out of the window.</p>

<ol><li>Pop back while nums[back] ≤ x; push i.</li><li>Front ≤ i − k → pop front.</li><li>i ≥ k − 1 → record nums[front].</li></ol>

```swift
func maxSlidingWindow(_ nums: [Int], _ k: Int) -> [Int] {
    var q: [Int] = [], head = 0  // indices, values falling
    var result: [Int] = []
    for (i, x) in nums.enumerated() {
        while q.count > head && nums[q.last!] <= x {
            q.removeLast()  // can never be a max again
        }
        q.append(i)
        if q[head] <= i - k { head += 1 }  // slid out
        if i >= k - 1 { result.append(nums[q[head]]) }
    }
    return result
}
```

<p class="dsa-note">Each index is pushed and popped once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,3,-1,-3,5,3,6,7]</code>, k = 3 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i, x</th><th>Deque (values)</th><th>Window max</th></tr></thead><tbody><tr><td>0–2</td><td class=mono>3 −1</td><td class=mono>3</td></tr><tr><td>3, −3</td><td class=mono>3 −1 −3</td><td class=mono>3</td></tr><tr class="hit"><td>4, 5</td><td class=mono>5 (3 slid out, others popped)</td><td class=mono>5</td></tr><tr><td>5, 3</td><td class=mono>5 3</td><td class=mono>5</td></tr><tr><td>6, 6</td><td class=mono>6</td><td class=mono>6</td></tr><tr><td>7, 7</td><td class=mono>7</td><td class=mono>7 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Per window</td><td>O(n · k)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Block maxima</td><td>O(n)</td><td>O(n)</td><td>No deque</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Deque</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Max (or min) of every fixed window → <b>monotonic deque</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 · k = n · duplicates (pop on ≤) · negatives.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/longest-continuous-subarray-with-absolute-diff-limit/">#1438 Longest Continuous Subarray With Absolute Diff ≤ Limit</a> · <a href="/notes/dsa/queues/shortest-subarray-with-sum-at-least-k/">#862 Shortest Subarray with Sum at Least K</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/jump-game-vi/">#1696 Jump Game VI</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Pop back while ≤ x; push i; drop front if ≤ i − k; record front from i = k − 1.</p></div></div>
