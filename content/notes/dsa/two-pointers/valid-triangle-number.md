---
{
 "title": "Valid Triangle Number",
 "lc": 611,
 "difficulty": "Medium",
 "tags": [
  "Sort + two pointers",
  "Count in bulk"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 10,
 "technique": "Fix the longest side, count pairs",
 "description": "Count the triplets in nums that can be the side lengths of a triangle (the same value at different indices counts separately).",
 "problem": [
  "Count the triplets in <code>nums</code> that can be the side lengths of a triangle (the same value at different indices counts separately).",
  "Three sticks make a triangle when the two shorter ones together are longer than the longest. Sort the sticks, pick the longest, then count short pairs in bulk."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; 0 ≤ nums[i] ≤ 1000.",
  "Once sorted, a ≤ b ≤ c only needs a + b &gt; c."
 ],
 "example": "Input:  [2, 2, 3, 4]\nOutput: 3   (2,3,4) (2,3,4) (2,2,3)\n\nInput:  [4, 2, 3, 4]\nOutput: 4",
 "exampleNote": "The two 2s make two different (2, 3, 4) triangles.",
 "approachCount": 3,
 "best": {
  "time": "O(n²)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Boats to Save People",
  "url": "/notes/dsa/two-pointers/boats-to-save-people/"
 },
 "next": {
  "title": "Trapping Rain Water",
  "url": "/notes/dsa/two-pointers/trapping-rain-water/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every triple" time="O(n³)" space="O(1)" >}}
<p><b>Idea.</b> sort, then test a[i] + a[j] &gt; a[k] for every i &lt; j &lt; k. Sorting makes the other two inequalities automatic.</p>

<ol><li>Sort.</li><li>Three loops; count when a[i] + a[j] &gt; a[k].</li></ol>

```swift
func triangleNumber(_ nums: [Int]) -> Int {
    let a = nums.sorted(), n = a.count
    var count = 0
    for i in 0..<n {
        for j in (i + 1)..<n {
            for k in (j + 1)..<n where a[i] + a[j] > a[k] {
                count += 1
            }
        }
    }
    return count
}
```

<p class="dsa-note">1.7 × 10⁸ triples at n = 1000.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Fix two sides, binary search the third" time="O(n² log n)" space="O(1)" >}}
<p><b>Idea.</b> for a pair (i, j), every k after j with a[k] &lt; a[i] + a[j] works, and those form a prefix. Binary search where that prefix ends.</p>

<ol><li>Find the first k &gt; j with a[k] ≥ a[i] + a[j].</li><li>Add k − (j + 1).</li></ol>

```swift
func triangleNumber(_ nums: [Int]) -> Int {
    let a = nums.sorted(), n = a.count
    var count = 0
    for i in 0..<n {
        for j in (i + 1)..<n {
            var lo = j + 1, hi = n  // first a[k] >= a[i] + a[j]
            while lo < hi {
                let mid = (lo + hi) / 2
                if a[mid] < a[i] + a[j] { lo = mid + 1 }
                else { hi = mid }
            }
            count += lo - (j + 1)
        }
    }
    return count
}
```

<p class="dsa-note">Counts many triangles per search.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Fix the longest side, two pointers" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> fix k as the longest side. With l = 0 and r = k − 1: if a[l] + a[r] &gt; a[k], then every l' between l and r also works with r, so add r − l at once and move r. Otherwise l is too short: move it.</p>

<ol><li>For k from the end down to 2.</li><li>a[l] + a[r] &gt; a[k] → count += r − l; r −= 1.</li><li>Else l += 1.</li></ol>

```swift
func triangleNumber(_ nums: [Int]) -> Int {
    let a = nums.sorted()
    var count = 0
    for k in stride(from: a.count - 1, through: 2, by: -1) {
        var l = 0, r = k - 1
        while l < r {
            if a[l] + a[r] > a[k] {
                count += r - l  // every l...r-1 pairs with r
                r -= 1
            } else {
                l += 1
            }
        }
    }
    return count
}
```

<p class="dsa-note">Each k costs one linear sweep.</p><p class="dsa-why"><b>Why fix the largest, not the smallest?</b> With the largest fixed, a + b &gt; c is the only condition, and moving l up or r down changes the sum in one direction only. That's what makes the bulk count r − l correct.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">sorted a = <code>[2, 2, 3, 4]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>k (a[k])</th><th>l, r</th><th>a[l] + a[r]</th><th>Added</th><th>Total</th></tr></thead><tbody><tr><td>3 (4)</td><td>0, 2</td><td>2 + 3 = 5 &gt; 4</td><td>r − l = 2</td><td>2</td></tr><tr><td>3 (4)</td><td>0, 1</td><td>2 + 2 = 4, not &gt; 4</td><td>0 → l += 1</td><td>2</td></tr><tr class="hit"><td>2 (3)</td><td>0, 1</td><td>2 + 2 = 4 &gt; 3</td><td>1</td><td>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The first row counts both (2, 3, 4) triangles at once.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every triple</td><td>O(n³)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Binary search third</td><td>O(n² log n)</td><td>O(1)</td><td>Bridge</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers</td><td>O(n²)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count triplets with an <b>inequality</b> on sorted data → fix the largest, two pointers below it, add <b>r − l</b> in bulk.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Zeros (never part of a triangle) · fewer than 3 values → 0 · duplicates count separately · a + b = c is not a triangle.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/3sum/">#15 3Sum</a> · #259 3Sum Smaller · #16 3Sum Closest</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; for each k from the end: l = 0, r = k − 1; if a[l] + a[r] > a[k] add r − l and r−−, else l++. O(n²).</p></div></div>
