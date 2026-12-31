---
{
 "title": "Maximum Absolute Sum of Any Subarray",
 "lc": 1749,
 "difficulty": "Medium",
 "tags": [
  "Kadane max + min",
  "Prefix range"
 ],
 "chapter": "Kadane's Algorithm",
 "chapterNum": "07",
 "chapterSlug": "kadanes-algorithm",
 "hue": "teal",
 "subtopic": "Kadane variants",
 "weight": 9,
 "technique": "max prefix − min prefix",
 "description": "Return the largest absolute value of any subarray sum (an empty subarray counts as 0).",
 "problem": [
  "Return the largest <b>absolute value</b> of any subarray sum (an empty subarray counts as 0).",
  "Either the most positive or the most negative subarray wins. Even simpler: a subarray sum is the gap between two prefix sums, so take the highest prefix minus the lowest."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴."
 ],
 "example": "[1, -3, 2, 3, -4]   → 5   ([2, 3])\n[2, -5, 1, -4, 3, -2] → 8\n  ([-5, 1, -4])",
 "exampleNote": "|−8| beats the best positive sum.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Subarray Sum with One Deletion",
  "url": "/notes/dsa/kadanes-algorithm/maximum-subarray-sum-with-one-deletion/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Running sum from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each start, extend and track |sum|.</p>

<ol><li>best = max(best, abs(sum)).</li></ol>

```swift
func maxAbsoluteSum(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            best = max(best, abs(sum))
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Kadane for max and min together" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the answer is max(largest subarray sum, −smallest subarray sum). Run both Kadanes in one pass; starting at 0 allows the empty subarray.</p>

<ol><li>curMax = max(x, curMax + x).</li><li>curMin = min(x, curMin + x).</li><li>best = max(best, curMax, −curMin).</li></ol>

```swift
func maxAbsoluteSum(_ nums: [Int]) -> Int {
    var curMax = 0, curMin = 0, best = 0
    for x in nums {
        curMax = max(x, curMax + x)
        curMin = min(x, curMin + x)
        best = max(best, curMax, -curMin)
    }
    return best
}
```

<p class="dsa-note">Reuses the Circular Subarray pass.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Highest prefix minus lowest prefix" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> every subarray sum is prefix[j] − prefix[i]. Its absolute value is largest when the two prefixes are the highest and lowest seen; order doesn't matter because we take the absolute value.</p>

<ol><li>Running prefix sum, starting at 0.</li><li>Track its max and min.</li><li>Return max − min.</li></ol>

```swift
func maxAbsoluteSum(_ nums: [Int]) -> Int {
    var prefix = 0, hi = 0, lo = 0  // include the empty prefix
    for x in nums {
        prefix += x
        hi = max(hi, prefix)
        lo = min(lo, prefix)
    }
    return hi - lo
}
```

<p class="dsa-note">No Kadane at all.</p><p class="dsa-why"><b>Why can we ignore which comes first?</b> If the high prefix comes after the low one, that subarray has a big positive sum; if before, a big negative sum. Either way its absolute value is hi − lo.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[2, -5, 1, -4, 3, -2]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>prefix</th><th>hi</th><th>lo</th></tr></thead><tbody><tr><td>2</td><td>2</td><td>2</td><td>0</td></tr><tr><td>−5</td><td>−3</td><td>2</td><td>−3</td></tr><tr><td>1</td><td>−2</td><td>2</td><td>−3</td></tr><tr><td>−4</td><td>−6</td><td>2</td><td>−6</td></tr><tr class="hit"><td>3, −2</td><td>−3, −5</td><td>2</td><td>−6 → 2 − (−6) = 8 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The subarray between prefix 2 (after index 0) and prefix −6 (after index 3) is [−5, 1, −4].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Max + min Kadane</td><td>O(n)</td><td>O(1)</td><td>Kadane view</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix max − min</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Largest <b>|subarray sum|</b> → max prefix − min prefix (or max and min Kadane).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All positive → total · all negative → |total| · include prefix 0 (empty prefix).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/maximum-subarray/">#53 Maximum Subarray</a> · <a href="/notes/dsa/kadanes-algorithm/maximum-sum-circular-subarray/">#918 Maximum Sum Circular Subarray</a> · <a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock/">#121 Best Time to Buy and Sell Stock</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>prefix += x; hi = max, lo = min (both start at 0); answer hi − lo. O(n), O(1).</p></div></div>
