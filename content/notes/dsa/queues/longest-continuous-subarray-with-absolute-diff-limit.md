---
{
 "title": "Longest Continuous Subarray With Absolute Diff ≤ Limit",
 "lc": 1438,
 "difficulty": "Medium",
 "tags": [
  "Monotonic deque",
  "Sliding window"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Monotonic deque",
 "weight": 10,
 "technique": "Two deques: window max and window min",
 "description": "Return the length of the longest subarray in which every pair differs by at most limit, i.e. max − min ≤ limit.",
 "problem": [
  "Return the length of the longest subarray in which every pair differs by at most limit, i.e. max − min ≤ limit.",
  "A sliding window needs its max and min at every step. A decreasing deque gives the max at its front, an increasing deque gives the min."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ limit ≤ 10⁹."
 ],
 "example": "[8, 2, 4, 7], limit 4  → 2\n[10,1,2,4,7,2], limit 5 → 4\n[4,2,2,2,4,4,2,2], limit 0 → 3",
 "exampleNote": "In the second, [2, 4, 7, 2] has max − min = 5.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Number of People Aware of a Secret",
  "url": "/notes/dsa/queues/number-of-people-aware-of-a-secret/"
 },
 "next": {
  "title": "Continuous Subarrays",
  "url": "/notes/dsa/queues/continuous-subarrays/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every start, running max and min" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> extend each start until max − min breaks the limit.</p>

<ol><li>Track mx, mn while extending j.</li><li>Break when mx − mn &gt; limit.</li></ol>

```swift
func longestSubarray(_ nums: [Int], _ limit: Int) -> Int {
    var best = 0
    for i in nums.indices {
        var mx = nums[i], mn = nums[i]
        for j in i..<nums.count {
            mx = max(mx, nums[j]); mn = min(mn, nums[j])
            if mx - mn > limit { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}
```

<p class="dsa-note">All-equal input makes every extension run to the end.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sliding window + max deque + min deque" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> maxQ holds indices with decreasing values (front = window max); minQ increasing (front = window min). While max − min is too big, move left and drop fronts that fell out.</p>

<ol><li>Pop smaller values from maxQ's back, larger from minQ's back; push right.</li><li>While nums[maxQ front] − nums[minQ front] &gt; limit: left += 1; drop fronts &lt; left.</li><li>best = max(best, right − left + 1).</li></ol>

```swift
func longestSubarray(_ nums: [Int], _ limit: Int) -> Int {
    var maxQ: [Int] = [], minQ: [Int] = []  // indices
    var mh = 0, nh = 0, left = 0, best = 0  // front indices
    for (right, x) in nums.enumerated() {
        while maxQ.count > mh && nums[maxQ.last!] <= x {
            maxQ.removeLast()
        }
        while minQ.count > nh && nums[minQ.last!] >= x {
            minQ.removeLast()
        }
        maxQ.append(right); minQ.append(right)
        while nums[maxQ[mh]] - nums[minQ[nh]] > limit {
            left += 1  // shrink; drop fronts that left
            if maxQ[mh] < left { mh += 1 }
            if minQ[nh] < left { nh += 1 }
        }
        best = max(best, right - left + 1)
    }
    return best
}
```

<p class="dsa-note">Each index enters and leaves each deque once.</p><p class="dsa-why"><b>Swift note:</b> each deque is an Array with a front index (mh, nh): pop front = index += 1, pop back = removeLast() while count &gt; front.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[8, 2, 4, 7]</code>, limit 4 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>right, x</th><th>max / min</th><th>Shrink</th><th>Window, best</th></tr></thead><tbody><tr><td>0, 8</td><td class=mono>8 / 8</td><td class=mono></td><td class=mono>[8], 1</td></tr><tr><td>1, 2</td><td class=mono>8 / 2</td><td class=mono>left → 1</td><td class=mono>[2], 1</td></tr><tr><td>2, 4</td><td class=mono>4 / 2</td><td class=mono></td><td class=mono>[2, 4], 2</td></tr><tr class="hit"><td>3, 7</td><td class=mono>7 / 2</td><td class=mono>left → 2</td><td class=mono>[4, 7], 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All starts</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two deques</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sliding window that needs its <b>max and min</b> → two monotonic deques.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>limit = 0 (equal runs) · single element · all equal.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/sliding-window-maximum/">#239 Sliding Window Maximum</a> · <a href="/notes/dsa/queues/continuous-subarrays/">#2762 Continuous Subarrays</a> · <a href="/notes/dsa/queues/count-partitions-with-max-min-difference-at-most-k/">#3578 Count Partitions With Max-Min Difference at Most K</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>maxQ decreasing, minQ increasing; shrink while front difference &gt; limit; best = window size.</p></div></div>
