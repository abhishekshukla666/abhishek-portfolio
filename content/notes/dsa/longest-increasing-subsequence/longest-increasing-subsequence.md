---
{
 "title": "Longest Increasing Subsequence",
 "lc": 300,
 "difficulty": "Medium",
 "tags": [
  "LIS",
  "Binary search",
  "Patience sorting"
 ],
 "chapter": "Longest Increasing Subsequence",
 "chapterNum": "29",
 "chapterSlug": "longest-increasing-subsequence",
 "hue": "coral",
 "subtopic": "",
 "weight": 1,
 "technique": "tails[k] = smallest possible end of an increasing run of length k + 1",
 "description": "Return the length of the longest strictly increasing subsequence of nums (elements in order, not necessarily adjacent).",
 "problem": [
  "Return the length of the longest strictly increasing subsequence of nums (elements in order, not necessarily adjacent).",
  "O(n²): dp[i] = longest run ending at i = 1 + best dp[j] with nums[j] &lt; nums[i]. O(n log n): keep tails, where tails[k] is the smallest value that can end a run of length k + 1. tails is sorted, so each new number either extends it or replaces the first tail ≥ it (binary search)."
 ],
 "constraints": [
  "1 ≤ n ≤ 2500; −10⁴ ≤ nums[i] ≤ 10⁴."
 ],
 "example": "[10, 9, 2, 5, 3, 7, 101, 18] → 4\n[0, 1, 0, 3, 2, 3] → 4\n[7, 7, 7, 7] → 1",
 "exampleNote": "First: 2, 3, 7, 101 (or 2, 5, 7, 18).",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": null,
 "next": {
  "title": "Number of Longest Increasing Subsequence",
  "url": "/notes/dsa/longest-increasing-subsequence/number-of-longest-increasing-subsequence/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Take or skip with the previous index" time="O(n²) states" space="O(n²)" >}}
<p><b>Idea.</b> f(i, prev) = longest run from i onward when the last taken element is prev. Take nums[i] only if it's larger.</p>

<ol><li>Skip: f(i + 1, prev).</li><li>Take if prev is none or nums[i] &gt; nums[prev]: 1 + f(i + 1, i).</li><li>Memoise on (i, prev).</li></ol>

```swift
func lengthOfLIS(_ nums: [Int]) -> Int {
    let n = nums.count
    var memo = [[Int]](repeating: [Int](repeating: -1, count: n + 1),
                       count: n)
    func f(_ i: Int, _ prev: Int) -> Int {  // prev = -1: none yet
        if i == n { return 0 }
        if memo[i][prev + 1] >= 0 { return memo[i][prev + 1] }
        var best = f(i + 1, prev)
        if prev < 0 || nums[i] > nums[prev] {
            best = max(best, 1 + f(i + 1, i))
        }
        memo[i][prev + 1] = best
        return best
    }
    return f(0, -1)
}
```

<p class="dsa-note">Without the memo it's O(2ⁿ).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="dp[i] = longest run ending at i" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> the run ending at i extends the best run ending at some earlier, smaller element.</p>

<ol><li>dp = all 1s.</li><li>For j &lt; i with nums[j] &lt; nums[i]: dp[i] = max(dp[i], dp[j] + 1).</li><li>Return max(dp).</li></ol>

```swift
func lengthOfLIS(_ nums: [Int]) -> Int {
    var dp = [Int](repeating: 1, count: nums.count)
    for i in nums.indices {
        for j in 0..<i where nums[j] < nums[i] {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return dp.max()!
}
```

<p class="dsa-note">The standard O(n²) DP; the base for counting variants.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Tails + binary search" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> a smaller tail is always better: it can be extended by more numbers. For x, find the first tail ≥ x: replace it, or append if none.</p>

<ol><li>Binary search for the first tails[m] ≥ x.</li><li>Found → replace; else append.</li><li>Answer = tails.count.</li></ol>

```swift
func lengthOfLIS(_ nums: [Int]) -> Int {
    var tails: [Int] = []  // sorted
    for x in nums {
        var lo = 0, hi = tails.count
        while lo < hi {  // first tail >= x
            let m = (lo + hi) / 2
            if tails[m] < x { lo = m + 1 } else { hi = m }
        }
        if lo == tails.count { tails.append(x) } else { tails[lo] = x }
    }
    return tails.count
}
```

<p class="dsa-note">tails is not itself an LIS; only its length is meaningful.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[10, 9, 2, 5, 3, 7, 101, 18] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Action</th><th>tails</th></tr></thead><tbody><tr><td>10, 9, 2</td><td>replace slot 0</td><td>2</td></tr><tr><td>5</td><td>append</td><td>2 5</td></tr><tr><td>3</td><td>replace 5</td><td>2 3</td></tr><tr><td>7, 101</td><td>append</td><td>2 3 7 101</td></tr><tr class="hit"><td>18</td><td>replace 101</td><td>2 3 7 18 → 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo (i, prev)</td><td>O(n²)</td><td>O(n²)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>dp ending at i</td><td>O(n²)</td><td>O(n)</td><td>Counting / reconstruct</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Tails</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest <b>increasing</b> (or chain-like) subsequence → dp ending at i, or tails + binary search.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal → 1 (strict) · strictly decreasing → 1 · for non-decreasing, search for the first tail &gt; x.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/longest-increasing-subsequence/number-of-longest-increasing-subsequence/">#673 Number of LIS</a> · <a href="/notes/dsa/longest-increasing-subsequence/russian-doll-envelopes/">#354 Russian Doll Envelopes</a> · #1671 Minimum Removals to Make Mountain Array</p></div><div class="tk hue-green"><span class="num">In one line</span><p>first tail ≥ x: replace, else append; answer tails.count.</p></div></div>
