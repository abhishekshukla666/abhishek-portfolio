---
{
 "title": "Non-overlapping Intervals",
 "lc": 435,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Sort by end",
  "DP"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Greedy selection",
 "weight": 7,
 "technique": "Keep the interval that ends earliest",
 "description": "Return the minimum number of intervals to remove so the rest don't overlap. Touching intervals like [1, 2] and [2, 3] are fine.",
 "problem": [
  "Return the minimum number of intervals to remove so the rest don't overlap. Touching intervals like [1, 2] and [2, 3] are fine.",
  "Removing the fewest means keeping the most. The interval that ends first leaves the most room for the rest, so pick it, skip everything that overlaps it, repeat. That's the activity-selection greedy."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; −5 · 10⁴ ≤ start &lt; end ≤ 5 · 10⁴."
 ],
 "example": "[[1,2],[2,3],[3,4],[1,3]] → 1\n[[1,2],[1,2],[1,2]] → 2\n[[1,2],[2,3]] → 0",
 "exampleNote": "First: remove [1, 3].",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Interval List Intersections",
  "url": "/notes/dsa/intervals/interval-list-intersections/"
 },
 "next": {
  "title": "Minimum Number of Arrows to Burst Balloons",
  "url": "/notes/dsa/intervals/minimum-number-of-arrows-to-burst-balloons/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DP: longest chain of non-overlapping" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> sort by start; dp[i] = longest chain ending with interval i (like longest increasing subsequence). Answer = n − max dp.</p>

<ol><li>Sort by start.</li><li>dp[i] = 1 + max dp[j] with end_j ≤ start_i.</li><li>n − max(dp).</li></ol>

```swift
func eraseOverlapIntervals(_ intervals: [[Int]]) -> Int {
    let s = intervals.sorted { $0[0] < $1[0] }
    var dp = [Int](repeating: 1, count: s.count)
    for i in s.indices {
        for j in 0..<i where s[j][1] <= s[i][0] {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return s.count - dp.max()!
}
```

<p class="dsa-note">Correct but quadratic; times out at 10⁵.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort by end, keep greedily" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> walk by increasing end; keep an interval if it starts at or after the last kept end.</p>

<ol><li>Sort by end.</li><li>start ≥ end → keep; end = its end.</li><li>Return n − kept.</li></ol>

```swift
func eraseOverlapIntervals(_ intervals: [[Int]]) -> Int {
    var kept = 0, end = Int.min
    for iv in intervals.sorted(by: { $0[1] < $1[1] })
    where iv[0] >= end {
        kept += 1
        end = iv[1]
    }
    return intervals.count - kept
}
```

<p class="dsa-note">Exchange argument: swapping any first choice for the earliest-ending one never hurts.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort by start, drop the longer on overlap" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sort by start. On an overlap, one of the two must go; drop the one that ends later by keeping end = min(end, current end).</p>

<ol><li>Sort by start; end = first end.</li><li>start &lt; end → removed += 1; end = min(end, e).</li><li>Else end = e.</li></ol>

```swift
func eraseOverlapIntervals(_ intervals: [[Int]]) -> Int {
    let s = intervals.sorted { $0[0] < $1[0] }
    var removed = 0, end = s[0][1]
    for iv in s.dropFirst() {
        if iv[0] < end {  // overlap: keep the one ending first
            removed += 1
            end = min(end, iv[1])
        } else {
            end = iv[1]
        }
    }
    return removed
}
```

<p class="dsa-note">The same greedy seen from the other side.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 2], [2, 3], [3, 4], [1, 3]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>By end</th><th>Last kept end</th><th>Keep?</th><th>kept</th></tr></thead><tbody><tr><td>[1, 2]</td><td>−∞</td><td>yes</td><td>1</td></tr><tr><td>[2, 3]</td><td>2</td><td>yes (2 ≥ 2)</td><td>2</td></tr><tr><td>[1, 3]</td><td>3</td><td>no</td><td>2</td></tr><tr class="hit"><td>[3, 4]</td><td>3</td><td>yes</td><td>3 → remove 4 − 3 = 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>LIS-style DP</td><td>O(n²)</td><td>O(n)</td><td>Weighted variants</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort by end</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort by start</td><td>O(n log n)</td><td>O(n)</td><td>Same greedy</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Keep the most non-overlapping intervals (or remove the fewest) → <b>sort by end</b>, keep if start ≥ last end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Touching is allowed · identical intervals · one interval → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/minimum-number-of-arrows-to-burst-balloons/">#452 Minimum Number of Arrows to Burst Balloons</a> · <a href="/notes/dsa/longest-increasing-subsequence/maximum-length-of-pair-chain/">#646 Maximum Length of Pair Chain</a> · #1235 Maximum Profit in Job Scheduling</p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by end; start ≥ lastEnd → keep; answer n − kept.</p></div></div>
