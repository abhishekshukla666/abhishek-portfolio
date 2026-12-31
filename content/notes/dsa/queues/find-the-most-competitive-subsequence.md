---
{
 "title": "Find the Most Competitive Subsequence",
 "lc": 1673,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Greedy"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Monotonic deque",
 "weight": 12,
 "technique": "Pop bigger values while you can still afford it",
 "description": "Return the lexicographically smallest subsequence of nums of length k.",
 "problem": [
  "Return the lexicographically smallest subsequence of nums of length k.",
  "Remove K Digits with numbers: you may drop n − k values. A smaller value pops bigger ones before it, as long as enough values remain."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵."
 ],
 "example": "[3, 5, 2, 6], k = 2       → [2, 6]\n[2,4,3,3,5,4,9,6], k = 4  → [2, 3, 3, 4]",
 "exampleNote": "Smallest first value wins, then the next, and so on.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Continuous Subarrays",
  "url": "/notes/dsa/queues/continuous-subarrays/"
 },
 "next": {
  "title": "Count Partitions With Max-Min Difference at Most K",
  "url": "/notes/dsa/queues/count-partitions-with-max-min-difference-at-most-k/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Pick each position from a window" time="O(n · k)" space="O(k)" >}}
<p><b>Idea.</b> position p can use any index that still leaves enough values after it; choose the leftmost minimum there.</p>

<ol><li>Window = start…n − remaining.</li><li>Take its leftmost minimum; start = that index + 1.</li></ol>

```swift
func mostCompetitive(_ nums: [Int], _ k: Int) -> [Int] {
    var out: [Int] = [], start = 0
    for remaining in stride(from: k, to: 0, by: -1) {
        var best = start  // leftmost min that leaves enough
        for j in start...(nums.count - remaining)
        where nums[j] < nums[best] { best = j }
        out.append(nums[best]); start = best + 1
    }
    return out
}
```

<p class="dsa-note">Rescans a window for every output value.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Increasing stack with a drop budget" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> drop = n − k values may be discarded. Each new value pops larger values from the stack while drops remain; then take the first k.</p>

<ol><li>While drop &gt; 0 and top &gt; x: pop, drop −= 1.</li><li>Push x.</li><li>Return the first k.</li></ol>

```swift
func mostCompetitive(_ nums: [Int], _ k: Int) -> [Int] {
    var stack: [Int] = [], drop = nums.count - k
    for x in nums {
        while drop > 0, let top = stack.last, top > x {
            stack.removeLast(); drop -= 1
        }
        stack.append(x)
    }
    return Array(stack.prefix(k))
}
```

<p class="dsa-note">Equivalent to "pop while stack.count + remaining &gt; k".</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3, 5, 2, 6]</code>, k = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Popped</th><th>drop left</th><th>Stack</th></tr></thead><tbody><tr><td>3</td><td></td><td>2</td><td>3</td></tr><tr><td>5</td><td></td><td>2</td><td>3 5</td></tr><tr class="hit"><td>2</td><td>5, 3</td><td>0</td><td>2</td></tr><tr><td>6</td><td></td><td>0</td><td>2 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Window min</td><td>O(n · k)</td><td>O(k)</td><td>Greedy, slow</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack + budget</td><td>O(n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Smallest subsequence of length k → <b>monotonic stack</b> with a budget of n − k pops.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = n · k = 1 (the minimum) · duplicates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/remove-k-digits/">#402 Remove K Digits</a> · <a href="/notes/dsa/stacks/remove-duplicate-letters/">#316 Remove Duplicate Letters</a> · <a href="/notes/dsa/stacks/create-maximum-number/">#321 Create Maximum Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>drop = n − k; pop bigger tops while drop &gt; 0; push; take first k.</p></div></div>
