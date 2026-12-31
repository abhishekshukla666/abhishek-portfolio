---
{
 "title": "Next Greater Element II",
 "lc": 503,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Circular"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 24,
 "technique": "Walk the array twice",
 "description": "The array is circular: after the last element comes the first. For each element, return the next greater value going around, or −1.",
 "problem": [
  "The array is circular: after the last element comes the first. For each element, return the next greater value going around, or −1.",
  "Walking the array twice simulates the wrap-around: by the second lap, every element has seen everything after it."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; values may repeat."
 ],
 "example": "[1, 2, 1]       → [2, -1, 2]\n[1, 2, 3, 4, 3] → [2, 3, 4, -1, 4]",
 "exampleNote": "The last 1 wraps around to find 2.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Daily Temperatures",
  "url": "/notes/dsa/stacks/daily-temperatures/"
 },
 "next": {
  "title": "Online Stock Span",
  "url": "/notes/dsa/stacks/online-stock-span/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check up to n − 1 steps around" time="O(n²)" space="O(1) extra" >}}
<p><b>Idea.</b> for each i, look at (i + 1) % n, (i + 2) % n, … for something bigger.</p>

<ol><li>For s in 1..&lt;n: nums[(i + s) % n] &gt; nums[i] → answer.</li></ol>

```swift
func nextGreaterElements(_ nums: [Int]) -> [Int] {
    let n = nums.count
    return (0..<n).map { i in
        for s in 1..<max(n, 1) where nums[(i + s) % n] > nums[i] {
            return nums[(i + s) % n]
        }
        return -1
    }
}
```

<p class="dsa-note">10⁸ steps at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Decreasing stack over 2n steps" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> run the usual stack over indices 0…2n − 1 using k % n. Only push during the first lap; the second lap only answers.</p>

<ol><li>x = nums[k % n].</li><li>While nums[top] &lt; x: result[pop] = x.</li><li>k &lt; n → push k.</li></ol>

```swift
func nextGreaterElements(_ nums: [Int]) -> [Int] {
    let n = nums.count
    var result = [Int](repeating: -1, count: n)
    var stack: [Int] = []
    for k in 0..<(2 * n) {  // second lap = wrap-around
        let x = nums[k % n]
        while let i = stack.last, nums[i] < x {
            result[i] = x
            stack.removeLast()
        }
        if k < n { stack.append(k) }
    }
    return result
}
```

<p class="dsa-note">Each index is pushed once and popped at most once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1, 2, 1]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>k</th><th>x</th><th>Answered</th><th>Stack (idx)</th></tr></thead><tbody><tr><td>0</td><td>1</td><td></td><td>0</td></tr><tr><td>1</td><td>2</td><td>0 → 2</td><td>1</td></tr><tr><td>2</td><td>1</td><td></td><td>1 2</td></tr><tr><td>3 (lap 2)</td><td>1</td><td></td><td></td></tr><tr class="hit"><td>4</td><td>2</td><td>2 → 2</td><td>1 → [2, −1, 2] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Look around</td><td>O(n²)</td><td>O(1)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>2n stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Circular array + next greater → <b>iterate 2n with k % n</b>, push only in the first lap.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal (all −1) · the maximum (−1) · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/next-greater-element-i/">#496 Next Greater Element I</a> · <a href="/notes/dsa/stacks/daily-temperatures/">#739 Daily Temperatures</a> · #2454 Next Greater Element IV</p></div><div class="tk hue-green"><span class="num">In one line</span><p>for k in 0..&lt;2n: x = nums[k % n]; pop smaller, answer x; push k only if k &lt; n.</p></div></div>
