---
{
 "title": "Russian Doll Envelopes",
 "lc": 354,
 "difficulty": "Hard",
 "tags": [
  "LIS in 2-D",
  "Sorting trick",
  "Binary search"
 ],
 "chapter": "Longest Increasing Subsequence",
 "chapterNum": "29",
 "chapterSlug": "longest-increasing-subsequence",
 "hue": "coral",
 "subtopic": "",
 "weight": 6,
 "technique": "Sort by width ↑, height ↓; then LIS on heights",
 "description": "An envelope fits inside another if both its width and height are strictly smaller. Return the most envelopes you can nest.",
 "problem": [
  "An envelope fits inside another if both its width and height are strictly smaller. Return the most envelopes you can nest.",
  "Sorting by width reduces the problem to LIS on heights, except equal widths can't nest. Sorting equal widths by height descending stops them from forming an increasing run with each other, so a plain strict LIS on heights is the answer."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 1 ≤ w, h ≤ 10⁵."
 ],
 "example": "[[5, 4], [6, 4], [6, 7], [2, 3]] → 3\n[[1, 1], [1, 1], [1, 1]] → 1",
 "exampleNote": "First: [2, 3] → [5, 4] → [6, 7].",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Longest Arithmetic Subsequence",
  "url": "/notes/dsa/longest-increasing-subsequence/longest-arithmetic-subsequence/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort, then O(n²) DP" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> after sorting by width, dp[i] = most envelopes nested ending with i, checking both dimensions for every earlier j.</p>

<ol><li>Sort by (w, h).</li><li>dp[i] = max(dp[j] + 1) where both dimensions are smaller.</li><li>Return max(dp).</li></ol>

```swift
func maxEnvelopes(_ envelopes: [[Int]]) -> Int {
    let e = envelopes.sorted { ($0[0], $0[1]) < ($1[0], $1[1]) }
    var dp = [Int](repeating: 1, count: e.count)
    for i in e.indices {
        for j in 0..<i where e[j][0] < e[i][0] && e[j][1] < e[i][1] {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return dp.max()!
}
```

<p class="dsa-note">Times out at n = 10⁵.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Width ↑, height ↓, LIS with tails" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> with equal widths in decreasing height, at most one of them can be in any increasing height run. So strict LIS on heights counts only valid nestings.</p>

<ol><li>Sort by w ascending, h descending.</li><li>tails over heights: replace the first ≥ h, else append.</li><li>Return tails.count.</li></ol>

```swift
func maxEnvelopes(_ envelopes: [[Int]]) -> Int {
    let e = envelopes.sorted {
        $0[0] != $1[0] ? $0[0] < $1[0] : $0[1] > $1[1]
    }
    var tails: [Int] = []
    for env in e {
        let h = env[1]
        var lo = 0, hi = tails.count
        while lo < hi {  // first tail >= h
            let m = (lo + hi) / 2
            if tails[m] < h { lo = m + 1 } else { hi = m }
        }
        if lo == tails.count { tails.append(h) } else { tails[lo] = h }
    }
    return tails.count
}
```

<p class="dsa-note">The descending tie-break is the whole trick.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[5, 4], [6, 4], [6, 7], [2, 3]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Sorted</th><th>h</th><th>tails</th></tr></thead><tbody><tr><td>[2, 3]</td><td>3</td><td>3</td></tr><tr><td>[5, 4]</td><td>4</td><td>3 4</td></tr><tr><td>[6, 7]</td><td>7</td><td>3 4 7</td></tr><tr class="hit"><td>[6, 4]</td><td>4</td><td>3 4 7 (4 replaces 4) → 3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Sorted with h ascending, [6, 4] then [6, 7] would wrongly give 4.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort + O(n²)</td><td>O(n²)</td><td>O(n)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>w ↑ h ↓ + tails</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Nest items <b>strictly in two dimensions</b> → sort one ascending with ties descending, LIS on the other.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All identical → 1 · equal widths · equal heights.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/longest-increasing-subsequence/longest-increasing-subsequence/">#300 Longest Increasing Subsequence</a> · #1691 Maximum Height by Stacking Cuboids · <a href="/notes/dsa/longest-increasing-subsequence/maximum-length-of-pair-chain/">#646 Maximum Length of Pair Chain</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort (w ↑, h ↓); LIS on h with tails.</p></div></div>
