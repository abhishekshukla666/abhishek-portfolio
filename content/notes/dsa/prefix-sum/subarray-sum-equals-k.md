---
{
 "title": "Subarray Sum Equals K",
 "lc": 560,
 "difficulty": "Medium",
 "tags": [
  "Prefix sum",
  "Hash map"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Prefix sum + hash map",
 "weight": 5,
 "technique": "Count earlier prefixes = sum − k",
 "description": "Count the contiguous subarrays whose sum equals k. Values can be negative.",
 "problem": [
  "Count the contiguous subarrays whose sum equals <b>k</b>. Values can be <b>negative</b>.",
  "A subarray sum is \"total so far now\" minus \"total so far earlier\". So at each step, ask how many earlier running totals were exactly k less than the current one."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 × 10⁴; −1000 ≤ nums[i] ≤ 1000; −10⁷ ≤ k ≤ 10⁷.",
  "Negatives rule out a sliding window."
 ],
 "example": "[1, 1, 1], k = 2 → 2\n[1, 2, 3], k = 3 → 2   ([1, 2], [3])\n[3, 4, 7, 2, -3, 1, 4, 2], k = 7\n→ 4",
 "exampleNote": "Zero-sum stretches can make many subarrays share a sum.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Product of Array Except Self",
  "url": "/notes/dsa/prefix-sum/product-of-array-except-self/"
 },
 "next": {
  "title": "Contiguous Array",
  "url": "/notes/dsa/prefix-sum/contiguous-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sum every subarray from scratch" time="O(n³)" space="O(1)" >}}
<p><b>Idea.</b> for every (i, j), add up nums[i…j] and compare with k.</p>

<ol><li>Two loops for the ends, one to sum.</li></ol>

```swift
func subarraySum(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        for j in i..<nums.count where nums[i...j].reduce(0, +) == k {
            count += 1
        }
    }
    return count
}
```

<p class="dsa-note">Hopeless at n = 2 × 10⁴.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Running sum from each start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> extending j by one adds one value, so keep the sum as you go.</p>

<ol><li>sum = 0 per start.</li><li>sum += nums[j]; sum == k → count.</li></ol>

```swift
func subarraySum(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            if sum == k { count += 1 }
        }
    }
    return count
}
```

<p class="dsa-note">Can't stop early: negatives can bring the sum back.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Prefix sums + a count map" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> sum(i…j) = prefix(j) − prefix(i − 1). For each j, count earlier prefixes equal to prefix(j) − k. Start the map with {0: 1}: the empty prefix.</p>

<ol><li>sum += x.</li><li>count += seen[sum − k].</li><li>seen[sum] += 1.</li></ol>

```swift
func subarraySum(_ nums: [Int], _ k: Int) -> Int {
    var seen: [Int: Int] = [0: 1]  // prefix sum → times seen
    var sum = 0, count = 0
    for x in nums {
        sum += x
        count += seen[sum - k, default: 0]
        seen[sum, default: 0] += 1
    }
    return count
}
```

<p class="dsa-note">Look up before inserting, or k = 0 would count empty subarrays.</p><p class="dsa-why"><b>Why not a sliding window?</b> With negatives, growing the window can lower the sum and shrinking can raise it, so l and r can't move monotonically. Prefix differences don't care about signs.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[3, 4, 7, 2, -3, 1, 4, 2]</code>, k = 7 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>sum</th><th>sum − 7</th><th>seen[sum − 7]</th><th>count</th></tr></thead><tbody><tr><td>3</td><td>3</td><td>−4</td><td>0</td><td>0</td></tr><tr><td>4</td><td>7</td><td>0</td><td>1</td><td>1</td></tr><tr><td>7</td><td>14</td><td>7</td><td>1</td><td>2</td></tr><tr><td>2, −3</td><td>16, 13</td><td>9, 6</td><td>0</td><td>2</td></tr><tr><td>1</td><td>14</td><td>7</td><td>1</td><td>3</td></tr><tr><td>4</td><td>18</td><td>11</td><td>0</td><td>3</td></tr><tr class="hit"><td>2</td><td>20</td><td>13</td><td>1</td><td>4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">[3, 4], [7], [7, 2, −3, 1] and [1, 4, 2].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>From scratch</td><td>O(n³)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Running sum per start</td><td>O(n²)</td><td>O(1)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix + count map</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count subarrays with sum k, <b>negatives allowed</b> → prefix sums + map of earlier prefixes (seeded with 0).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 · negatives · seed {0: 1} for subarrays starting at index 0 · look up before inserting.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/subarray-sums-divisible-by-k/">#974 Subarray Sums Divisible by K</a> · <a href="/notes/dsa/prefix-sum/contiguous-array/">#525 Contiguous Array</a> · <a href="/notes/dsa/sliding-window/count-number-of-nice-subarrays/">#1248 Count Number of Nice Subarrays</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>seen = [0: 1]; sum += x; count += seen[sum − k]; seen[sum] += 1. O(n).</p></div></div>
