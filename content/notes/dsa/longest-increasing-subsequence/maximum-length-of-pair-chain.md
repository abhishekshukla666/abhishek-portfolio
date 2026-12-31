---
{
 "title": "Maximum Length of Pair Chain",
 "lc": 646,
 "difficulty": "Medium",
 "tags": [
  "LIS",
  "Greedy",
  "Intervals"
 ],
 "chapter": "Longest Increasing Subsequence",
 "chapterNum": "29",
 "chapterSlug": "longest-increasing-subsequence",
 "hue": "coral",
 "subtopic": "",
 "weight": 4,
 "technique": "Sort by end; take every pair that starts after the last end",
 "description": "Pair [c, d] can follow [a, b] if b < c. Using pairs in any order, return the length of the longest chain.",
 "problem": [
  "Pair [c, d] can follow [a, b] if b &lt; c. Using pairs in any order, return the length of the longest chain.",
  "The DP view: sort by start and run LIS where \"increasing\" means p[j].end &lt; p[i].start. The greedy view: this is activity selection. Sort by end and keep taking the pair that finishes earliest among those that can follow."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; −1000 ≤ a &lt; b ≤ 1000."
 ],
 "example": "[[1, 2], [2, 3], [3, 4]] → 2\n[[1, 2], [7, 8], [4, 5]] → 3",
 "exampleNote": "First: [1, 2] → [3, 4]; [2, 3] can't follow [1, 2] (2 is not &lt; 2).",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Longest String Chain",
  "url": "/notes/dsa/longest-increasing-subsequence/longest-string-chain/"
 },
 "next": {
  "title": "Longest Arithmetic Subsequence",
  "url": "/notes/dsa/longest-increasing-subsequence/longest-arithmetic-subsequence/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="LIS-style DP" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> after sorting by start, dp[i] = longest chain ending with pair i = 1 + best dp[j] whose end is before pair i's start.</p>

<ol><li>Sort by start.</li><li>dp[i] = max(dp[j] + 1) for p[j][1] &lt; p[i][0].</li><li>Return max(dp).</li></ol>

```swift
func findLongestChain(_ pairs: [[Int]]) -> Int {
    let p = pairs.sorted { $0[0] < $1[0] }
    var dp = [Int](repeating: 1, count: p.count)
    for i in p.indices {
        for j in 0..<i where p[j][1] < p[i][0] {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return dp.max()!
}
```

<p class="dsa-note">Direct reuse of the LIS DP.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Greedy by earliest end" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> ending as early as possible leaves the most room for later pairs, so taking the earliest-ending compatible pair is never worse.</p>

<ol><li>Sort by end.</li><li>Take a pair if its start &gt; the last taken end.</li><li>Count the taken pairs.</li></ol>

```swift
func findLongestChain(_ pairs: [[Int]]) -> Int {
    var end = Int.min, count = 0
    for p in pairs.sorted(by: { $0[1] < $1[1] }) where p[0] > end {
        count += 1
        end = p[1]  // finish as early as possible
    }
    return count
}
```

<p class="dsa-note">Same proof as Non-overlapping Intervals.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 2], [7, 8], [4, 5]] · approach 2 (sorted by end)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pair</th><th>start &gt; end?</th><th>count</th><th>end</th></tr></thead><tbody><tr><td>[1, 2]</td><td>yes (−∞)</td><td>1</td><td>2</td></tr><tr><td>[4, 5]</td><td>4 &gt; 2 yes</td><td>2</td><td>5</td></tr><tr class="hit"><td>[7, 8]</td><td>7 &gt; 5 yes</td><td>3 ✓</td><td>8</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>LIS DP</td><td>O(n²)</td><td>O(n)</td><td>Pattern practice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Greedy by end</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest chain of <b>intervals</b> where each starts after the previous ends → greedy by end (or LIS DP).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One pair → 1 · touching ends don't chain (strict) · negative values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/non-overlapping-intervals/">#435 Non-overlapping Intervals</a> · <a href="/notes/dsa/longest-increasing-subsequence/longest-increasing-subsequence/">#300 Longest Increasing Subsequence</a> · <a href="/notes/dsa/intervals/minimum-number-of-arrows-to-burst-balloons/">#452 Minimum Arrows to Burst Balloons</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by end; take if start &gt; last end.</p></div></div>
