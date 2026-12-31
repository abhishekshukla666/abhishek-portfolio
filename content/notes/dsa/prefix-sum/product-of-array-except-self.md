---
{
 "title": "Product of Array Except Self",
 "lc": 238,
 "difficulty": "Medium",
 "tags": [
  "Prefix & suffix",
  "No division"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Basic prefix sum",
 "weight": 4,
 "technique": "Prefix and suffix products",
 "description": "Return answer where answer[i] is the product of every value except nums[i]. O(n) time and no division.",
 "problem": [
  "Return <code>answer</code> where <code>answer[i]</code> is the <b>product of every value except nums[i]</b>. O(n) time and <b>no division</b>.",
  "For each seat in a row, multiply everything to its left by everything to its right."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; −30 ≤ nums[i] ≤ 30.",
  "Every product fits in a 32-bit Int.",
  "Follow-up: O(1) extra space (the output doesn't count)."
 ],
 "example": "Input:  nums = [1, 2, 3, 4]\nOutput: [24, 12, 8, 6]\n\nInput:  nums = [-1, 1, 0, -3, 3]\nOutput: [0, 0, 9, 0, 0]",
 "exampleNote": "answer[2] = 1 × 2 (left) × 4 (right) = 8.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find Pivot Index",
  "url": "/notes/dsa/prefix-sum/find-pivot-index/"
 },
 "next": {
  "title": "Subarray Sum Equals K",
  "url": "/notes/dsa/prefix-sum/subarray-sum-equals-k/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Multiply all the others" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each index, multiply every other value.</p>

<ol><li>For each i.</li><li>Multiply <code>nums[j]</code> for all j ≠ i.</li></ol>

```swift
func productExceptSelf(_ nums: [Int]) -> [Int] {
    var answer = [Int](repeating: 1, count: nums.count)
    for i in nums.indices {
        for j in nums.indices where j != i {
            answer[i] *= nums[j]
        }
    }
    return answer
}
```

<p class="dsa-note">10⁵ values → 10¹⁰ multiplications.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix and suffix arrays" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> <code>prefix[i]</code> = product of everything left of i; <code>suffix[i]</code> = product of everything right of i. The answer is their product.</p>

<ol><li>Fill <code>prefix</code> left to right.</li><li>Fill <code>suffix</code> right to left.</li><li><code>answer[i] = prefix[i] * suffix[i]</code>.</li></ol>

```swift
func productExceptSelf(_ nums: [Int]) -> [Int] {
    let n = nums.count
    var prefix = [Int](repeating: 1, count: n)
    var suffix = [Int](repeating: 1, count: n)
    for i in 1..<n {
        prefix[i] = prefix[i - 1] * nums[i - 1]
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        suffix[i] = suffix[i + 1] * nums[i + 1]
    }
    return (0..<n).map { prefix[$0] * suffix[$0] }
}
```

<p class="dsa-note">Two helper arrays.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Output as prefix, running suffix" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> store the left products in <code>answer</code> itself. Then walk right to left with one variable, <code>right</code>, and multiply it in.</p>

<ol><li>Pass 1: <code>answer[i] = answer[i - 1] * nums[i - 1]</code>.</li><li>Pass 2: <code>answer[i] *= right</code>; <code>right *= nums[i]</code>.</li></ol>

```swift
func productExceptSelf(_ nums: [Int]) -> [Int] {
    let n = nums.count
    var answer = [Int](repeating: 1, count: n)
    for i in 1..<n {
        answer[i] = answer[i - 1] * nums[i - 1]  // left products
    }
    var right = 1
    for i in stride(from: n - 1, through: 0, by: -1) {
        answer[i] *= right                         // times right products
        right *= nums[i]
    }
    return answer
}
```

<p class="dsa-note">O(1) extra: the output array doesn't count.</p><p class="dsa-why"><b>Why not divide?</b> It's banned, and it breaks on zeros: one zero means only its index is non-zero; two zeros make every answer 0.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 3, 4]</code> · after pass 1, answer = <code>[1, 1, 2, 6]</code> (left products)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i (pass 2)</th><th>left product</th><th>right before</th><th>answer[i]</th><th>right after</th></tr></thead><tbody><tr><td>3</td><td>6</td><td>1</td><td>6</td><td>4</td></tr><tr><td>2</td><td>2</td><td>4</td><td>8</td><td>12</td></tr><tr><td>1</td><td>1</td><td>12</td><td>12</td><td>24</td></tr><tr class="hit"><td>0</td><td>1</td><td>24</td><td>24</td><td>24</td></tr></tbody></table></div>

<p class="dsa-note">Result: [24, 12, 8, 6].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Multiply the others</td><td>O(n²)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix + suffix arrays</td><td>O(n)</td><td>O(n)</td><td>Explaining the idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Output + running suffix</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Everything except i" → <b>left part × right part</b>, built with a prefix pass and a suffix pass.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One zero → only that index is non-zero · two zeros → all zeros · negatives flip signs · n = 2 → the two values swap.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/trapping-rain-water/">#42 Trapping Rain Water (left/right max)</a> · <a href="/notes/dsa/kadanes-algorithm/maximum-product-subarray/">#152 Maximum Product Subarray</a> · <a href="/notes/dsa/prefix-sum/range-sum-query-immutable/">#303 Range Sum Query</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Pass 1 left to right: answer holds left products. Pass 2 right to left: multiply in a running right product. O(n), O(1) extra, no division.</p></div></div>
