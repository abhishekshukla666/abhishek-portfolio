---
{
 "title": "Increasing Triplet Subsequence",
 "lc": 334,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Two smallest so far"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "In-place rearrangement",
 "weight": 13,
 "technique": "Two smallest-so-far",
 "description": "Return true if there are indices i  with nums[i] . They don't have to be next to each other.",
 "problem": [
  "Return <code>true</code> if there are indices <b>i &lt; j &lt; k</b> with <b>nums[i] &lt; nums[j] &lt; nums[k]</b>. They don't have to be next to each other.",
  "Building a staircase: keep the lowest possible first step and the lowest possible second step. Anything above the second step completes the stairs."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 × 10⁵; values fit in a 32-bit Int.",
  "Follow-up: O(n) time and O(1) space."
 ],
 "example": "Input:  nums = [1, 2, 3, 4, 5]\nOutput: true\n\nInput:  nums = [2, 1, 5, 0, 4, 6]\nOutput: true",
 "exampleNote": "Second case: 0, 4, 6 at indices 3, 4, 5.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Next Permutation",
  "url": "/notes/dsa/arrays-and-strings-basics/next-permutation/"
 },
 "next": {
  "title": "Majority Element",
  "url": "/notes/dsa/arrays-and-strings-basics/majority-element/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every triple" time="O(n³)" space="O(1)" >}}
<p><b>Idea.</b> try every i &lt; j &lt; k, pruning when a pair isn't increasing.</p>

<ol><li>i, then j &gt; i with a bigger value.</li><li>k &gt; j with a bigger value → true.</li></ol>

```swift
func increasingTriplet(_ nums: [Int]) -> Bool {
    let n = nums.count
    for i in 0..<n {
        for j in (i + 1)..<n where nums[j] > nums[i] {
            for k in (j + 1)..<n where nums[k] > nums[j] {
                return true
            }
        }
    }
    return false
}
```

<p class="dsa-note">Hopeless at n = 5 × 10⁵.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Smaller on the left, bigger on the right" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> j can be the middle if something smaller sits to its left and something bigger to its right. Precompute the left minimum and right maximum.</p>

<ol><li><code>leftMin</code>, left to right.</li><li><code>rightMax</code>, right to left.</li><li>Any j with <code>leftMin[j - 1] &lt; nums[j] &lt; rightMax[j + 1]</code>.</li></ol>

```swift
func increasingTriplet(_ nums: [Int]) -> Bool {
    let n = nums.count
    guard n >= 3 else { return false }
    var leftMin = nums, rightMax = nums
    for i in 1..<n {
        leftMin[i] = min(leftMin[i - 1], nums[i])
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        rightMax[i] = max(rightMax[i + 1], nums[i])
    }
    for j in 1..<(n - 1) where leftMin[j - 1] < nums[j] && nums[j] < rightMax[j + 1] {
        return true
    }
    return false
}
```

<p class="dsa-note">Clear and linear, but two extra arrays.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Keep first and second" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> <code>first</code> = smallest value so far; <code>second</code> = smallest value that has something smaller before it. A value above both completes a triplet.</p>

<ol><li><code>x &lt;= first</code> → first = x.</li><li><code>x &lt;= second</code> → second = x.</li><li>Else → true.</li></ol>

```swift
func increasingTriplet(_ nums: [Int]) -> Bool {
    var first = Int.max, second = Int.max
    for x in nums {
        if x <= first {
            first = x   // new smallest
        } else if x <= second {
            second = x  // has a smaller value before it
        } else {
            return true // bigger than both
        }
    }
    return false
}
```

<p class="dsa-note"><code>&lt;=</code> stops equal values counting as increasing.</p><p class="dsa-why"><b>Why can <code>first</code> move past <code>second</code>?</b> After <code>first</code> drops to a later, smaller value, <code>second</code> still proves an earlier smaller value existed. Any x &gt; second still completes a real triplet.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[2, 1, 5, 0, 4, 6]</code></p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>branch</th><th>first</th><th>second</th></tr></thead><tbody><tr><td>2</td><td>x ≤ first</td><td>2</td><td>∞</td></tr><tr><td>1</td><td>x ≤ first</td><td>1</td><td>∞</td></tr><tr><td>5</td><td>x ≤ second</td><td>1</td><td>5</td></tr><tr><td>0</td><td>x ≤ first</td><td>0</td><td>5</td></tr><tr><td>4</td><td>x ≤ second</td><td>0</td><td>4</td></tr><tr class="hit"><td>6</td><td>above both</td><td>0</td><td>4 → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">At x = 0, first sits after second, yet second = 4 later still backs a real triplet.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every triple</td><td>O(n³)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Left min / right max</td><td>O(n)</td><td>O(n)</td><td>Easy to prove</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>first and second</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Increasing subsequence of length 3 (or k)" → keep the <b>smallest tail for each length</b>; the same idea drives O(n log n) LIS.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n &lt; 3 → false · duplicates [1, 1, 1] → false (use &lt;=) · first updated after second is fine · negatives work the same.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/longest-increasing-subsequence/longest-increasing-subsequence/">#300 Longest Increasing Subsequence</a> · <a href="/notes/dsa/stacks/132-pattern/">#456 132 Pattern</a> · #2367 Number of Arithmetic Triplets</p></div><div class="tk hue-green"><span class="num">In one line</span><p>first = second = ∞. x ≤ first → first; x ≤ second → second; else true. O(n), O(1).</p></div></div>
