---
{
 "title": "Count Subarrays With Fixed Bounds",
 "lc": 2444,
 "difficulty": "Hard",
 "tags": [
  "Last-seen indices",
  "Count ending here"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Counting subarrays",
 "weight": 22,
 "technique": "Track last min, max and bad",
 "description": "Count subarrays whose minimum is exactly minK and maximum is exactly maxK.",
 "problem": [
  "Count subarrays whose minimum is exactly <code>minK</code> and maximum is exactly <code>maxK</code>.",
  "Like choosing a stretch of a mountain trail that dips to exactly the lowest allowed point and climbs to exactly the highest, with no spot outside the allowed range."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; 1 ≤ nums[i], minK, maxK ≤ 10⁶."
 ],
 "example": "nums = [1, 3, 5, 2, 7, 5]\nminK = 1, maxK = 5 → 2\n  [1, 3, 5], [1, 3, 5, 2]\n\nnums = [1, 1, 1, 1], minK = maxK = 1\n→ 10",
 "exampleNote": "7 is out of range, so nothing can cross index 4.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Subarrays with K Different Integers",
  "url": "/notes/dsa/sliding-window/subarrays-with-k-different-integers/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Extend from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend right while values stay within [minK, maxK]; once both minK and maxK have appeared, every extension counts.</p>

<ol><li>Out-of-range value → stop.</li><li>Track whether minK and maxK were seen.</li><li>Both seen → count += 1.</li></ol>

```swift
func countSubarrays(_ nums: [Int],
                    _ minK: Int, _ maxK: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var hasMin = false, hasMax = false
        for j in i..<nums.count {
            if nums[j] < minK || nums[j] > maxK { break }
            if nums[j] == minK { hasMin = true }
            if nums[j] == maxK { hasMax = true }
            if hasMin && hasMax { count += 1 }
        }
    }
    return count
}
```

<p class="dsa-note">Fine for small n only.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Split into segments, inclusion–exclusion" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> out-of-range values split nums into segments. Inside one, valid = all − (no minK) − (no maxK) + (neither). Each "no X" count is a run-length sum.</p>

<ol><li>Cut at out-of-range values (sentinel at the end).</li><li><code>avoiding</code> counts subarrays with no bad value.</li><li>Combine the four counts.</li></ol>

```swift
func countSubarrays(_ nums: [Int],
                    _ minK: Int, _ maxK: Int) -> Int {
    var total = 0, start = 0
    for end in 0...nums.count {
        let x = end < nums.count ? nums[end] : minK - 1
        if x < minK || x > maxK {  // segment ends here
            let seg = Array(nums[start..<end])
            func avoiding(_ bad: (Int) -> Bool) -> Int {
                var res = 0, run = 0
                for v in seg { run = bad(v) ? 0 : run + 1; res += run }
                return res
            }
            let n = seg.count
            total += n * (n + 1) / 2
                - avoiding { $0 == minK } - avoiding { $0 == maxK }
                + avoiding { $0 == minK || $0 == maxK }
            start = end + 1
        }
    }
    return total
}
```

<p class="dsa-note">Works even when minK == maxK.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Last positions of min, max and bad" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> count subarrays <b>ending at i</b>. A start works if it's after the last out-of-range index and at or before both the last minK and the last maxK.</p>

<ol><li>Update lastBad, lastMin, lastMax.</li><li>Valid starts: lastBad + 1 … min(lastMin, lastMax).</li><li>Add max(0, min(lastMin, lastMax) − lastBad).</li></ol>

```swift
func countSubarrays(_ nums: [Int],
                    _ minK: Int, _ maxK: Int) -> Int {
    var lastMin = -1, lastMax = -1, lastBad = -1
    var total = 0
    for (i, x) in nums.enumerated() {
        if x < minK || x > maxK { lastBad = i }
        if x == minK { lastMin = i }
        if x == maxK { lastMax = i }
        // starts in (lastBad, min(lastMin, lastMax)] work
        total += max(0, min(lastMin, lastMax) - lastBad)
    }
    return total
}
```

<p class="dsa-note">One pass, three integers.</p><p class="dsa-why"><b>Why count by end index?</b> Every subarray has exactly one end, so summing "valid starts for this end" counts each once. The latest minK and maxK give the most starts; anything before lastBad is cut off.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 3, 5, 2, 7, 5]</code>, minK = 1, maxK = 5 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>lastMin</th><th>lastMax</th><th>lastBad</th><th>Added</th><th>Total</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>0</td><td>−1</td><td>−1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>3</td><td>0</td><td>−1</td><td>−1</td><td>0</td><td>0</td></tr><tr><td>2</td><td>5</td><td>0</td><td>2</td><td>−1</td><td>0 − (−1) = 1</td><td>1</td></tr><tr><td>3</td><td>2</td><td>0</td><td>2</td><td>−1</td><td>1</td><td>2</td></tr><tr><td>4</td><td>7</td><td>0</td><td>2</td><td>4</td><td>0 (bad)</td><td>2</td></tr><tr class="hit"><td>5</td><td>5</td><td>0</td><td>5</td><td>4</td><td>0</td><td>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">At i = 5 the latest minK (index 0) is before the bad 7, so nothing counts.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Extend from every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Segments + incl.–excl.</td><td>O(n)</td><td>O(n)</td><td>Counting practice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Last positions</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count subarrays that must <b>contain</b> certain values and <b>avoid</b> others → for each end, track the last index of each requirement and blocker.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>minK == maxK · minK &gt; maxK is impossible (0) · no out-of-range values · minK or maxK never appears → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#795 Number of Subarrays with Bounded Maximum · #2962 Count Subarrays Where Max Element Appears at Least K Times · <a href="/notes/dsa/sliding-window/subarrays-with-k-different-integers/">#992 Subarrays with K Different Integers</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Track lastMin, lastMax, lastBad; at each i add max(0, min(lastMin, lastMax) − lastBad). O(n), O(1).</p></div></div>
