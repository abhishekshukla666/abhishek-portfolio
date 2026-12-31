---
{
 "title": "Minimum Size Subarray Sum",
 "lc": 209,
 "difficulty": "Medium",
 "tags": [
  "Shortest window",
  "Positive values"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (shortest window)",
 "weight": 16,
 "technique": "Grow until valid, shrink while valid",
 "description": "All values are positive. Return the length of the shortest subarray with sum ≥ target, or 0 if none exists.",
 "problem": [
  "All values are <b>positive</b>. Return the length of the shortest subarray with sum ≥ <code>target</code>, or 0 if none exists.",
  "Like filling a bag to a target weight with items in a row: add items on the right until heavy enough, then take items off the left while it stays heavy enough."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ 10⁴; 1 ≤ target ≤ 10⁹.",
  "Follow-up: an O(n log n) solution too."
 ],
 "example": "target = 7, [2, 3, 1, 2, 4, 3] → 2\n  ([4, 3])\ntarget = 4, [1, 4, 4]          → 1\ntarget = 11, [1, 1, 1, 1, 1]   → 0",
 "exampleNote": "Positive values make the sum grow with the window, which is what the window needs.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Longest Substring with At Least K Repeating Characters",
  "url": "/notes/dsa/sliding-window/longest-substring-with-at-least-k-repeating-characters/"
 },
 "next": {
  "title": "Minimum Window Substring",
  "url": "/notes/dsa/sliding-window/minimum-window-substring/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend until the sum reaches the target; that's the shortest window starting there.</p>

<ol><li>Running sum per start.</li><li>Stop at the first sum ≥ target; record the length.</li></ol>

```swift
func minSubArrayLen(_ target: Int, _ nums: [Int]) -> Int {
    var best = Int.max
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            if sum >= target { best = min(best, j - i + 1); break }
        }
    }
    return best == Int.max ? 0 : best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix sums + binary search" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> prefix sums are strictly increasing (values are positive). For each start i, binary search the first end with prefix[j] ≥ prefix[i] + target.</p>

<ol><li>Build prefix sums.</li><li>Lower bound of prefix[i] + target.</li><li>Found → length j − i.</li></ol>

```swift
func minSubArrayLen(_ target: Int, _ nums: [Int]) -> Int {
    var prefix = [0]
    for x in nums { prefix.append(prefix.last! + x) }
    var best = Int.max
    for i in nums.indices {
        let want = prefix[i] + target
        var lo = i + 1, hi = prefix.count  // first prefix >= want
        while lo < hi {
            let mid = (lo + hi) / 2
            if prefix[mid] < want { lo = mid + 1 } else { hi = mid }
        }
        if lo < prefix.count { best = min(best, lo - i) }
    }
    return best == Int.max ? 0 : best
}
```

<p class="dsa-note">The follow-up answer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Shrink while the sum is enough" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> grow r. Whenever the sum reaches the target, record the length and drop from the left, repeating while it still holds.</p>

<ol><li>sum += a[r].</li><li>While sum ≥ target: record r − l + 1; sum −= a[l]; l += 1.</li><li>No record → 0.</li></ol>

```swift
func minSubArrayLen(_ target: Int, _ nums: [Int]) -> Int {
    var l = 0, sum = 0, best = Int.max
    for r in nums.indices {
        sum += nums[r]
        while sum >= target {  // valid: record, then shrink
            best = min(best, r - l + 1)
            sum -= nums[l]
            l += 1
        }
    }
    return best == Int.max ? 0 : best
}
```

<p class="dsa-note">The shortest-window template.</p><p class="dsa-why"><b>Why positive values matter:</b> with negatives, removing from the left could raise the sum, so "shrink while valid" stops being safe. Then you'd need prefix sums with a monotonic deque (#862).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">target = 7, nums = <code>[2, 3, 1, 2, 4, 3]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>sum</th><th>Shrink steps (length recorded)</th><th>best</th></tr></thead><tbody><tr><td>0–2</td><td>6</td><td>—</td><td>∞</td></tr><tr><td>3</td><td>8</td><td>[2, 3, 1, 2] = 4</td><td>4</td></tr><tr><td>4</td><td>10</td><td>[3, 1, 2, 4] = 4, [1, 2, 4] = 3</td><td>3</td></tr><tr class="hit"><td>5</td><td>9</td><td>[2, 4, 3] = 3, [4, 3] = 2</td><td>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each element is added once and removed at most once.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Grow from each start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix + binary search</td><td>O(n log n)</td><td>O(n)</td><td>Follow-up</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Shrink while valid</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Shortest subarray with sum ≥ target", <b>positive</b> values → grow until valid, shrink while valid.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No answer → 0 · one element ≥ target → 1 · whole array needed · negatives break the window (#862).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/shortest-subarray-with-sum-at-least-k/">#862 Shortest Subarray with Sum at Least K</a> · <a href="/notes/dsa/sliding-window/minimum-window-substring/">#76 Minimum Window Substring</a> · #1658 Minimum Operations to Reduce X to Zero</p></div><div class="tk hue-green"><span class="num">In one line</span><p>sum += a[r]; while sum ≥ target: best = min(len), sum −= a[l], l++. Return best or 0. O(n).</p></div></div>
