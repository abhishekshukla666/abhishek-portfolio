---
{
 "title": "Shortest Subarray with Sum at Least K",
 "lc": 862,
 "difficulty": "Hard",
 "tags": [
  "Prefix sum",
  "Monotonic deque"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Monotonic deque",
 "weight": 15,
 "technique": "Increasing deque of prefix indices",
 "description": "Return the length of the shortest non-empty subarray with sum ≥ k, or −1. Values can be negative.",
 "problem": [
  "Return the length of the shortest non-empty subarray with sum ≥ k, or −1. Values can be negative.",
  "Negatives break the usual sliding window. Use prefix sums: you want j − i minimal with pre[j] − pre[i] ≥ k. Keep candidate starts i in a deque with increasing prefix values."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; −10⁵ ≤ nums[i] ≤ 10⁵; 1 ≤ k ≤ 10⁹."
 ],
 "example": "[1], k = 1        → 1\n[1, 2], k = 4     → -1\n[2, -1, 2], k = 3 → 3",
 "exampleNote": "With negatives, a longer window can have a bigger sum than a shorter one inside it.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Sliding Window Maximum",
  "url": "/notes/dsa/queues/sliding-window-maximum/"
 },
 "next": {
  "title": "Max Value of Equation",
  "url": "/notes/dsa/queues/max-value-of-equation/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every start, first end that reaches k" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each start, add values until the sum reaches k.</p>

<ol><li>Running sum from i.</li><li>First j with sum ≥ k → j − i + 1.</li></ol>

```swift
func shortestSubarray(_ nums: [Int], _ k: Int) -> Int {
    var best = Int.max
    for i in nums.indices {
        var s = 0
        for j in i..<nums.count {
            s += nums[j]
            if s >= k { best = min(best, j - i + 1); break }
        }
    }
    return best == Int.max ? -1 : best
}
```

<p class="dsa-note">Too slow for 10⁵.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Prefix sums + increasing deque" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> for each end j: while the front start gives sum ≥ k, record it and pop it (a later j can't do better with that start). Then pop from the back any start whose prefix ≥ pre[j]: j is a later and lower start, always better.</p>

<ol><li>pre[0] = 0; pre[i + 1] = pre[i] + nums[i].</li><li>Front: pre[j] − pre[front] ≥ k → record, pop.</li><li>Back: pre[back] ≥ pre[j] → pop.</li><li>Push j.</li></ol>

```swift
func shortestSubarray(_ nums: [Int], _ k: Int) -> Int {
    var pre = [0]
    for x in nums { pre.append(pre.last! + x) }
    var q: [Int] = [], head = 0, best = Int.max
    for j in pre.indices {
        while q.count > head && pre[j] - pre[q[head]] >= k {
            best = min(best, j - q[head])  // answered
            head += 1
        }
        while q.count > head && pre[q.last!] >= pre[j] {
            q.removeLast()  // j is a later, lower start
        }
        q.append(j)
    }
    return best == Int.max ? -1 : best
}
```

<p class="dsa-note">Both pops are safe for different reasons: answered, or dominated.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[2, −1, 2]</code>, k = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>j</th><th>pre[j]</th><th>Answered</th><th>Deque (pre)</th></tr></thead><tbody><tr><td>0</td><td>0</td><td></td><td>0</td></tr><tr><td>1</td><td>2</td><td></td><td>0 2</td></tr><tr><td>2</td><td>1</td><td></td><td>0 1 (2 popped)</td></tr><tr class="hit"><td>3</td><td>3</td><td>3 − 0 ≥ 3 → length 3</td><td>1 3 → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All starts</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix + deque</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest subarray with sum ≥ k <b>with negatives</b> → prefix sums + <b>increasing deque</b> of starts.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No answer (−1) · a single element ≥ k · all negative.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/minimum-size-subarray-sum/">#209 Minimum Size Subarray Sum</a> · <a href="/notes/dsa/queues/sliding-window-maximum/">#239 Sliding Window Maximum</a> · <a href="/notes/dsa/queues/max-value-of-equation/">#1499 Max Value of Equation</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Front: while pre[j] − pre[front] ≥ k record and pop; back: pop while pre[back] ≥ pre[j]; push j.</p></div></div>
