---
{
 "title": "Number of Pairs Satisfying Inequality",
 "lc": 2426,
 "difficulty": "Hard",
 "tags": [
  "Fenwick tree",
  "Algebra"
 ],
 "chapter": "Advanced Data Structures",
 "chapterNum": "33",
 "chapterSlug": "advanced-data-structures",
 "hue": "blue",
 "subtopic": "Fenwick and segment trees",
 "weight": 7,
 "technique": "Rewrite to d[i] ≤ d[j] + diff",
 "description": "Count pairs i nums1[i] − nums1[j] ≤ nums2[i] − nums2[j] + diff.",
 "problem": [
  "Count pairs i &lt; j with <code>nums1[i] − nums1[j] ≤ nums2[i] − nums2[j] + diff</code>.",
  "Move the i terms to one side: with d = nums1 − nums2, the condition is d[i] ≤ d[j] + diff. So for each j, count earlier d values at most d[j] + diff: a prefix count over the value axis, kept in a Fenwick tree."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; −10⁴ ≤ nums1[i], nums2[i], diff ≤ 10⁴."
 ],
 "example": "nums1 = [3, 2, 5], nums2 = [2, 2, 1], diff = 1 → 3\nnums1 = [3, −1], nums2 = [−2, 2], diff = −1 → 0",
 "exampleNote": "d = [1, 0, 4]; every pair has d[i] ≤ d[j] + 1.",
 "approachCount": 2,
 "best": {
  "time": "O(n log V)",
  "space": "O(V)"
 },
 "prev": {
  "title": "Longest Balanced Subarray II",
  "url": "/notes/dsa/advanced-data-structures/longest-balanced-subarray-ii/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> test the inequality for all i &lt; j.</p>

<ol><li>Two loops; count the pairs that hold.</li></ol>

```swift
func numberOfPairs(_ nums1: [Int], _ nums2: [Int],
                   _ diff: Int) -> Int {
    var pairs = 0
    for i in nums1.indices {
        for j in (i + 1)..<nums1.count
        where nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff {
            pairs += 1
        }
    }
    return pairs
}
```

<p class="dsa-note">5 · 10⁹ pairs at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Fenwick tree over shifted values" time="O(n log V)" space="O(V)" >}}
<p><b>Idea.</b> d is in [−2 · 10⁴, 2 · 10⁴] and d + diff in [−3 · 10⁴, 3 · 10⁴]. Shift by a constant so every index is positive, then for each j: count ≤ d[j] + diff, then add d[j].</p>

<ol><li>offset = 40 001 keeps indices ≥ 1.</li><li>For j: pairs += prefix(d + diff + offset).</li><li>add(d + offset, 1).</li></ol>

```swift
func numberOfPairs(_ nums1: [Int], _ nums2: [Int],
                   _ diff: Int) -> Int {
    let offset = 40_001, size = 80_003
    var tree = [Int](repeating: 0, count: size + 1)
    var pairs = 0
    for j in nums1.indices {
        let d = nums1[j] - nums2[j]
        var k = d + diff + offset, s = 0    // earlier d[i] <= d + diff
        while k > 0 { s += tree[k]; k -= k & -k }
        pairs += s
        k = d + offset
        while k <= size { tree[k] += 1; k += k & -k }
    }
    return pairs
}
```

<p class="dsa-note">Small fixed value range: no compression needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">d = [1, 0, 4], diff = 1 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>j</th><th>d[j]</th><th>Earlier d ≤ d[j] + 1</th><th>pairs</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>none</td><td>0</td></tr><tr><td>1</td><td>0</td><td>{1} ≤ 1 → 1</td><td>1</td></tr><tr class="hit"><td>2</td><td>4</td><td>{1, 0} ≤ 5 → 2</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²)</td><td>O(1)</td><td>Tiny input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Fenwick</td><td>O(n log V)</td><td>O(V)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>An inequality on pairs that <b>separates into f(i) ≤ g(j)</b> → rewrite, then count earlier values with a Fenwick tree.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Negative values → shift by an offset · diff can be negative · count i &lt; j only (query before adding).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-data-structures/count-of-smaller-numbers-after-self/">#315 Count of Smaller Numbers After Self</a> · <a href="/notes/dsa/divide-and-conquer/reverse-pairs/">#493 Reverse Pairs</a> · <a href="/notes/dsa/divide-and-conquer/count-of-range-sum/">#327 Count of Range Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>d = nums1 − nums2; for j: pairs += count(d[i] ≤ d[j] + diff); add d[j].</p></div></div>
