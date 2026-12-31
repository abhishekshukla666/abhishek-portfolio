---
{
 "title": "Maximum Product Subarray",
 "lc": 152,
 "difficulty": "Medium",
 "tags": [
  "Kadane variant",
  "Track max and min"
 ],
 "chapter": "Kadane's Algorithm",
 "chapterNum": "07",
 "chapterSlug": "kadanes-algorithm",
 "hue": "teal",
 "subtopic": "Kadane variants",
 "weight": 5,
 "technique": "Negatives swap max and min",
 "description": "Return the largest product of any non-empty contiguous subarray.",
 "problem": [
  "Return the largest product of any non-empty contiguous subarray.",
  "With products, a very negative running value can become the best one after another negative number. So carry both the largest and the smallest product ending here."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 × 10⁴; −10 ≤ nums[i] ≤ 10.",
  "Every subarray product fits in 32 bits."
 ],
 "example": "[2, 3, -2, 4] → 6   ([2, 3])\n[-2, 0, -1]   → 0\n[-2, 3, -4]   → 24  (all three)",
 "exampleNote": "Zeros reset everything; negatives flip.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Best Sightseeing Pair",
  "url": "/notes/dsa/kadanes-algorithm/best-sightseeing-pair/"
 },
 "next": {
  "title": "Maximum Sum Circular Subarray",
  "url": "/notes/dsa/kadanes-algorithm/maximum-sum-circular-subarray/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Product from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each start, multiply forward and keep the best.</p>

<ol><li>product *= nums[j]; best = max.</li></ol>

```swift
func maxProduct(_ nums: [Int]) -> Int {
    var best = Int.min
    for i in nums.indices {
        var product = 1
        for j in i..<nums.count {
            product *= nums[j]
            best = max(best, product)
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Scan from both ends, reset at zero" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> between zeros, the best product is a prefix or a suffix of that stretch: with an odd number of negatives, drop everything up to the first or after the last. Scanning left-to-right and right-to-left covers both.</p>

<ol><li>Running product; restart after a 0.</li><li>Do it forwards and backwards.</li><li>Best of all running products (and the elements).</li></ol>

```swift
func maxProduct(_ nums: [Int]) -> Int {
    var best = nums.max()!  // covers a lone 0 or negative
    var product = 1
    for x in nums {
        product = product == 0 ? x : product * x
        best = max(best, product)
    }
    product = 1
    for x in nums.reversed() {
        product = product == 0 ? x : product * x
        best = max(best, product)
    }
    return best
}
```

<p class="dsa-note">A neat observation-based solution.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Kadane with max and min" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> hi = largest product ending here, lo = smallest. A negative x turns the smallest into the largest, so swap them first; then extend or restart as in Kadane.</p>

<ol><li>x &lt; 0 → swap(hi, lo).</li><li>hi = max(x, hi · x); lo = min(x, lo · x).</li><li>best = max(best, hi).</li></ol>

```swift
func maxProduct(_ nums: [Int]) -> Int {
    var hi = nums[0], lo = nums[0], best = nums[0]
    for x in nums.dropFirst() {
        if x < 0 { swap(&hi, &lo) }  // sign flip
        hi = max(x, hi * x)
        lo = min(x, lo * x)
        best = max(best, hi)
    }
    return best
}
```

<p class="dsa-note">The standard answer.</p><p class="dsa-why"><b>Why keep the minimum?</b> −24 is useless now, but times −2 it becomes 48. The minimum is the only value that can turn into the new maximum.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[-2, 3, -4]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Swap?</th><th>hi</th><th>lo</th><th>best</th></tr></thead><tbody><tr><td>−2</td><td>start</td><td>−2</td><td>−2</td><td>−2</td></tr><tr><td>3</td><td>no</td><td>3</td><td>−6</td><td>3</td></tr><tr class="hit"><td>−4</td><td>yes (hi −6, lo 3)</td><td>24</td><td>−12</td><td>24 ✓</td></tr></tbody></table></div>

<p class="dsa-note">−6 from the previous step becomes 24.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Two-way scan</td><td>O(n)</td><td>O(1)</td><td>Prefix / suffix insight</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Max and min</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Kadane on <b>products</b> → carry both max and min; swap on a negative.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Zeros · a single negative → itself · two negatives multiply to a positive · all zeros.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/maximum-subarray/">#53 Maximum Subarray</a> · <a href="/notes/dsa/sliding-window/subarray-product-less-than-k/">#713 Subarray Product Less Than K</a> · #1567 Maximum Length of Subarray With Positive Product</p></div><div class="tk hue-green"><span class="num">In one line</span><p>If x < 0 swap(hi, lo); hi = max(x, hi·x); lo = min(x, lo·x); best = max(best, hi). O(n).</p></div></div>
