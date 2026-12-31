---
{
 "title": "Sum of Subarray Ranges",
 "lc": 2104,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Contribution"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 36,
 "technique": "Σ max − Σ min",
 "description": "The range of a subarray is max − min. Return the sum of ranges over all subarrays.",
 "problem": [
  "The range of a subarray is max − min. Return the sum of ranges over all subarrays.",
  "Split the sum: Σ(max − min) = Σ max − Σ min. Each part is the contribution trick from Sum of Subarray Minimums."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; −10⁹ ≤ nums[i] ≤ 10⁹.",
  "Follow-up: O(n)."
 ],
 "example": "[1, 2, 3]      → 4\n[1, 3, 3]      → 4\n[4,-2,-3,4,1]  → 59",
 "exampleNote": "[1,2,3]: ranges 0,0,0,1,1,2.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Sum of Subarray Minimums",
  "url": "/notes/dsa/stacks/sum-of-subarray-minimums/"
 },
 "next": {
  "title": "Largest Rectangle in Histogram",
  "url": "/notes/dsa/stacks/largest-rectangle-in-histogram/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every start, running max and min" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> extend each start, tracking max and min, adding max − min each step.</p>

<ol><li>For i: mx = mn = nums[i]; for j: update; total += mx − mn.</li></ol>

```swift
func subArrayRanges(_ nums: [Int]) -> Int {
    var total = 0
    for i in nums.indices {
        var mx = nums[i], mn = nums[i]
        for j in i..<nums.count {
            mx = max(mx, nums[j]); mn = min(mn, nums[j])
            total += mx - mn
        }
    }
    return total
}
```

<p class="dsa-note">Fine at n = 1000; the follow-up asks for O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Σ max via a stack, Σ min via negation" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> sumOfMax uses a decreasing stack: popping m by i gives (m − prevGreater) · (i − m) subarrays where nums[m] is the max. Since min(x) = −max(−x), Σ min = −sumOfMax(negated array).</p>

<ol><li>sumOfMax: pop while a[top] ≤ a[i] (or i == n).</li><li>total += a[m] · left · right.</li><li>Answer = sumOfMax(nums) + sumOfMax(−nums).</li></ol>

```swift
func subArrayRanges(_ nums: [Int]) -> Int {
    func sumOfMax(_ a: [Int]) -> Int {  // Σ max over subarrays
        let n = a.count
        var stack: [Int] = [], total = 0  // decreasing values
        for i in 0...n {
            while let m = stack.last, i == n || a[m] <= a[i] {
                stack.removeLast()
                let left = m - (stack.last ?? -1), right = i - m
                total += a[m] * left * right
            }
            stack.append(i)
        }
        return total
    }
    // Σ min = −Σ max of the negated array
    return sumOfMax(nums) + sumOfMax(nums.map { -$0 })
}
```

<p class="dsa-note">One helper does both halves.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1, 2, 3]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Part</th><th>Contributions</th><th>Sum</th></tr></thead><tbody><tr><td>Σ max</td><td class=mono>1·1·1 + 2·2·1 + 3·3·1</td><td class=mono>1 + 4 + 9 = 14</td></tr><tr><td>Σ min</td><td class=mono>1·1·3 + 2·1·2 + 3·1·1</td><td class=mono>3 + 4 + 3 = 10</td></tr><tr class="hit"><td>Answer</td><td class=mono>14 − 10</td><td class=mono>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Running max / min</td><td>O(n²)</td><td>O(1)</td><td>n ≤ 1000</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two contribution sums</td><td>O(n)</td><td>O(n)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sum of (max − min) over subarrays → <b>Σ max − Σ min</b>, each by contribution.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal (0) · negatives · large values (fits in Int).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/sum-of-subarray-minimums/">#907 Sum of Subarray Minimums</a> · #2281 Sum of Total Strength of Wizards</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Answer = sumOfMax(nums) + sumOfMax(−nums), with the contribution stack.</p></div></div>
