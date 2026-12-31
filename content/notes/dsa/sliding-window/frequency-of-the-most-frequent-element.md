---
{
 "title": "Frequency of the Most Frequent Element",
 "lc": 1838,
 "difficulty": "Medium",
 "tags": [
  "Sort + window",
  "Cost formula"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (longest window)",
 "weight": 14,
 "technique": "a[r] · len − sum ≤ k",
 "description": "One operation adds 1 to any element. With at most k operations, what's the highest frequency any value can reach?",
 "problem": [
  "One operation adds 1 to any element. With at most <b>k</b> operations, what's the highest frequency any value can reach?",
  "Like topping up glasses to the level of the fullest one in a group: after sorting, the cheapest group to level up is a run of neighbours just below the target."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ 10⁵; 1 ≤ k ≤ 10⁵.",
  "Values can only go up."
 ],
 "example": "[1, 2, 4],     k = 5 → 3   (all to 4)\n[1, 4, 8, 13], k = 5 → 2\n[3, 9, 6],     k = 2 → 1",
 "exampleNote": "Raising 1 and 2 to 4 costs 3 + 2 = 5.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Longest Substring with At Most K Distinct Characters",
  "url": "/notes/dsa/sliding-window/longest-substring-with-at-most-k-distinct-characters/"
 },
 "next": {
  "title": "Longest Substring with At Least K Repeating Characters",
  "url": "/notes/dsa/sliding-window/longest-substring-with-at-least-k-repeating-characters/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort, grow left from each target" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> after sorting, for each target a[r], include smaller neighbours from right to left while the total raise fits in k.</p>

<ol><li>Sort.</li><li>For each r: add a[r] − a[l] for l = r − 1, r − 2… while within k.</li></ol>

```swift
func maxFrequency(_ nums: [Int], _ k: Int) -> Int {
    let a = nums.sorted()
    var best = 0
    for r in a.indices {
        var cost = 0, l = r
        while l > 0 && cost + (a[r] - a[l - 1]) <= k {
            cost += a[r] - a[l - 1]
            l -= 1
        }
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">Quadratic after the sort.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix sums + binary search the left edge" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> the cost to raise a[l…r] to a[r] is a[r] · (r − l + 1) − sum(l…r). It shrinks as l moves right, so binary search the smallest affordable l.</p>

<ol><li>Sort; prefix sums.</li><li>Binary search l in 0…r.</li><li>best = max(best, r − l + 1).</li></ol>

```swift
func maxFrequency(_ nums: [Int], _ k: Int) -> Int {
    let a = nums.sorted()
    var prefix = [0]
    for x in a { prefix.append(prefix.last! + x) }
    var best = 0
    for r in a.indices {
        var lo = 0, hi = r  // smallest affordable l
        while lo < hi {
            let mid = (lo + hi) / 2
            let cost = a[r] * (r - mid + 1) - (prefix[r + 1] - prefix[mid])
            if cost <= k { hi = mid } else { lo = mid + 1 }
        }
        best = max(best, r - lo + 1)
    }
    return best
}
```

<p class="dsa-note">No window state; each r is independent.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort + sliding window on the cost" time="O(n log n)" space="O(1)" >}}
<p><b>Idea.</b> as r moves right the target grows, so the best l never moves left. Keep the window sum; shrink while a[r] · len − sum &gt; k.</p>

<ol><li>Sort.</li><li>sum += a[r].</li><li>While a[r] · len − sum &gt; k: sum −= a[l], l += 1.</li></ol>

```swift
func maxFrequency(_ nums: [Int], _ k: Int) -> Int {
    let a = nums.sorted()
    var l = 0, sum = 0, best = 0
    for r in a.indices {
        sum += a[r]
        while a[r] * (r - l + 1) - sum > k {  // too costly
            sum -= a[l]
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">The sort dominates; the window is O(n).</p><p class="dsa-why"><b>Why neighbours in sorted order?</b> To make m values equal to a[r], the cheapest choice is the m − 1 largest values below it, i.e. the ones right before it. <b>Overflow:</b> a[r] · len ≤ 10¹⁰, fine for a 64-bit Int.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 4, 8, 13]</code>, k = 5 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>a[r]</th><th>Cost of window</th><th>l after</th><th>best</th></tr></thead><tbody><tr><td>0</td><td class=mono>1</td><td class=mono>0</td><td class=mono>0</td><td class=mono>1</td></tr><tr><td>1</td><td class=mono>4</td><td class=mono>4 · 2 − 5 = 3</td><td class=mono>0</td><td class=mono>2</td></tr><tr><td>2</td><td class=mono>8</td><td class=mono>8 · 3 − 13 = 11 → shrink → 4</td><td class=mono>1</td><td class=mono>2</td></tr><tr class="hit"><td>3</td><td class=mono>13</td><td class=mono>13 · 3 − 25 = 14 → shrink → 5</td><td class=mono>2</td><td class=mono>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each window of two costs ≤ 5; no window of three does.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Grow left per target</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Binary search</td><td>O(n log n)</td><td>O(n)</td><td>Independent queries</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sliding window</td><td>O(n log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Make values equal with limited increments" → <b>sort</b>, then a window where <b>target · len − sum ≤ budget</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k large enough for all → n · all equal → n · overflow of a[r] · len in 32-bit languages.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#2968 Apply Operations to Maximize Frequency Score · <a href="/notes/dsa/sliding-window/max-consecutive-ones-iii/">#1004 Max Consecutive Ones III</a> · #2009 Minimum Number of Operations to Make Array Continuous</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; sum += a[r]; while a[r] · len − sum > k: sum −= a[l], l++; best = max(len). O(n log n).</p></div></div>
