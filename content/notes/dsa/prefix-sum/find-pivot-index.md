---
{
 "title": "Find Pivot Index",
 "lc": 724,
 "difficulty": "Easy",
 "tags": [
  "Prefix sum",
  "Total minus left"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Basic prefix sum",
 "weight": 3,
 "technique": "right = total − left − x",
 "description": "Return the leftmost index where the sum of everything to its left equals the sum of everything to its right (both exclude it), or −1.",
 "problem": [
  "Return the leftmost index where the sum of everything to its left equals the sum of everything to its right (both exclude it), or −1.",
  "Like balancing a seesaw on one plank: the weight on each side must match. Knowing the total, the right side is whatever isn't left or under you."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; −1000 ≤ nums[i] ≤ 1000.",
  "An empty side sums to 0."
 ],
 "example": "[1, 7, 3, 6, 5, 6] → 3\n  (1 + 7 + 3 = 11 = 5 + 6)\n[1, 2, 3]          → -1\n[2, 1, -1]         → 0",
 "exampleNote": "In [2, 1, −1], index 0 has left 0 and right 1 + (−1) = 0.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Range Sum Query - Immutable",
  "url": "/notes/dsa/prefix-sum/range-sum-query-immutable/"
 },
 "next": {
  "title": "Product of Array Except Self",
  "url": "/notes/dsa/prefix-sum/product-of-array-except-self/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sum both sides for each index" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each i, add up the left part and the right part.</p>

<ol><li>left = sum(nums[..&lt;i]); right = sum(nums[(i + 1)...]).</li><li>Equal → return i.</li></ol>

```swift
func pivotIndex(_ nums: [Int]) -> Int {
    for i in nums.indices {
        let left = nums[..<i].reduce(0, +)
        let right = nums[(i + 1)...].reduce(0, +)
        if left == right { return i }
    }
    return -1
}
```

<p class="dsa-note">Re-sums almost everything each time.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Left and right sum arrays" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> precompute the sum strictly left of each index and strictly right of it.</p>

<ol><li>left[i] = left[i − 1] + nums[i − 1].</li><li>right[i] = right[i + 1] + nums[i + 1].</li><li>First i with left[i] == right[i].</li></ol>

```swift
func pivotIndex(_ nums: [Int]) -> Int {
    let n = nums.count
    var left = [Int](repeating: 0, count: n), right = left
    for i in stride(from: 1, to: n, by: 1) {
        left[i] = left[i - 1] + nums[i - 1]
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        right[i] = right[i + 1] + nums[i + 1]
    }
    return nums.indices.first { left[$0] == right[$0] } ?? -1
}
```

<p class="dsa-note">Two extra arrays.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Total and a running left sum" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> right = total − left − nums[i], so only the left sum needs tracking.</p>

<ol><li>total = sum of all.</li><li>left == total − left − x → return i.</li><li>left += x.</li></ol>

```swift
func pivotIndex(_ nums: [Int]) -> Int {
    let total = nums.reduce(0, +)
    var left = 0
    for (i, x) in nums.enumerated() {
        if left == total - left - x { return i }
        left += x
    }
    return -1
}
```

<p class="dsa-note">Check before adding x: the pivot belongs to neither side.</p><p class="dsa-why"><b>Why <code>stride</code> in approach 2?</b> <code>1..&lt;n</code> crashes when n is 0 (here n ≥ 1, but <code>stride(from:to:by:)</code> is safe for any n).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 7, 3, 6, 5, 6]</code>, total = 28 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>left</th><th>right = 28 − left − x</th><th>Equal?</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>0</td><td>27</td><td>no</td></tr><tr><td>1</td><td>7</td><td>1</td><td>20</td><td>no</td></tr><tr><td>2</td><td>3</td><td>8</td><td>17</td><td>no</td></tr><tr class="hit"><td>3</td><td>6</td><td>11</td><td>11</td><td>yes → 3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">left is updated after the check.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sum both sides</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Left / right arrays</td><td>O(n)</td><td>O(n)</td><td>Clear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Total − left</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Left part vs right part at each index" → <b>total − left − current</b> gives the right side.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Pivot at index 0 or n − 1 (an empty side is 0) · negatives · several pivots → the leftmost.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1991 Find the Middle Index in Array · #2574 Left and Right Sum Differences · <a href="/notes/dsa/prefix-sum/product-of-array-except-self/">#238 Product of Array Except Self</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>total = sum; for each i: if left == total − left − x return i; left += x. O(n), O(1).</p></div></div>
