---
{
 "title": "4Sum",
 "lc": 18,
 "difficulty": "Medium",
 "tags": [
  "Sort + two pointers",
  "k-Sum"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 8,
 "technique": "Fix two, two-pointer the rest",
 "description": "Return all unique quadruplets [a, b, c, d] from nums with a + b + c + d = target.",
 "problem": [
  "Return all <b>unique</b> quadruplets [a, b, c, d] from nums with a + b + c + d = target.",
  "3Sum with one more friend: fix two people, then two pointers find the remaining pair."
 ],
 "constraints": [
  "1 ≤ n ≤ 200; values and target in ±10⁹."
 ],
 "example": "nums = [1, 0, -1, 0, -2, 2], target = 0\n→ [[-2, -1, 1, 2], [-2, 0, 0, 2],\n   [-1, 0, 0, 1]]\n\nnums = [2, 2, 2, 2, 2], target = 8\n→ [[2, 2, 2, 2]]",
 "exampleNote": "Each quadruplet appears once, in any order.",
 "approachCount": 3,
 "best": {
  "time": "O(n³)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "3Sum",
  "url": "/notes/dsa/two-pointers/3sum/"
 },
 "next": {
  "title": "Boats to Save People",
  "url": "/notes/dsa/two-pointers/boats-to-save-people/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every quadruple + a Set" time="O(n⁴)" space="O(k)" >}}
<p><b>Idea.</b> check every i &lt; j &lt; k &lt; l; insert matches sorted into a Set.</p>

<ol><li>Four loops.</li><li>Sum equals target → insert the sorted quad.</li></ol>

```swift
func fourSum(_ nums: [Int], _ target: Int) -> [[Int]] {
    let n = nums.count
    var found = Set<[Int]>()
    for a in 0..<n {
        for b in (a + 1)..<n {
            for c in (b + 1)..<n {
                for d in (c + 1)..<n {
                    let q = [nums[a], nums[b], nums[c], nums[d]]
                    if q.reduce(0, +) == target {
                        found.insert(q.sorted())
                    }
                }
            }
        }
    }
    return Array(found)
}
```

<p class="dsa-note">6.5 × 10⁷ quads at n = 200: slow but feasible.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Fix two, hash the fourth" time="O(n³)" space="O(n)" >}}
<p><b>Idea.</b> fix i and j, then it's Two Sum on the rest: a Set of values seen between j and k.</p>

<ol><li>need = target − nums[i] − nums[j] − nums[k].</li><li>need seen → insert the sorted quad.</li><li>Add nums[k] to seen.</li></ol>

```swift
func fourSum(_ nums: [Int], _ target: Int) -> [[Int]] {
    let n = nums.count
    var found = Set<[Int]>()
    for i in 0..<n {
        for j in (i + 1)..<n {
            var seen = Set<Int>()
            for k in (j + 1)..<n {
                let need = target - nums[i] - nums[j] - nums[k]
                if seen.contains(need) {
                    let q = [nums[i], nums[j], nums[k], need]
                    found.insert(q.sorted())
                }
                seen.insert(nums[k])
            }
        }
    }
    return Array(found)
}
```

<p class="dsa-note">Still needs the Set to remove repeats.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort, fix two, two pointers" time="O(n³)" space="O(1) extra" >}}
<p><b>Idea.</b> 3Sum with one more fixed index. Skip equal neighbours for i, j and l, so each quadruplet is produced exactly once.</p>

<ol><li>Sort.</li><li>Skip repeated a[i] and a[j].</li><li>Two pointers on j + 1 … n − 1 for the remaining pair.</li></ol>

```swift
func fourSum(_ nums: [Int], _ target: Int) -> [[Int]] {
    let a = nums.sorted(), n = a.count
    var result: [[Int]] = []
    for i in 0..<n {
        if i > 0 && a[i] == a[i - 1] { continue }
        for j in (i + 1)..<n {
            if j > i + 1 && a[j] == a[j - 1] { continue }
            var l = j + 1, r = n - 1
            while l < r {
                let sum = a[i] + a[j] + a[l] + a[r]
                if sum < target { l += 1 }
                else if sum > target { r -= 1 }
                else {
                    result.append([a[i], a[j], a[l], a[r]])
                    l += 1; r -= 1
                    while l < r && a[l] == a[l - 1] { l += 1 }
                }
            }
        }
    }
    return result
}
```

<p class="dsa-note">No Set needed.</p><p class="dsa-why"><b>Overflow:</b> four values of 10⁹ sum to 4 × 10⁹. Swift's Int is 64-bit, so this is safe; in Java or C++ you'd need a long. <b>Generalising:</b> k-Sum = fix one value and recurse into (k − 1)-Sum, with two pointers as the base case.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">sorted a = <code>[-2, -1, 0, 0, 1, 2]</code>, target = 0 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>a[i], a[j]</th><th>Pair found by two pointers</th><th>Note</th></tr></thead><tbody><tr><td>−2, −1</td><td>1, 2</td><td>[−2, −1, 1, 2]</td></tr><tr><td>−2, 0</td><td>0, 2</td><td>[−2, 0, 0, 2]</td></tr><tr><td>−2, 0 (second 0)</td><td>—</td><td>skipped: same a[j]</td></tr><tr><td>−1, 0</td><td>0, 1</td><td>[−1, 0, 0, 1]</td></tr><tr class="hit"><td>0, … and 1, 2</td><td>none</td><td>second 0 as a[i] skipped ✓</td></tr></tbody></table></div>

<p class="dsa-note">Pairs (i, j) that find nothing are left out.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every quad + Set</td><td>O(n⁴)</td><td>O(k)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Fix two + hash</td><td>O(n³)</td><td>O(n)</td><td>Two Sum reuse</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + two pointers</td><td>O(n³)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>k-Sum with unique results → sort, fix k − 2 values (skipping repeats), two-pointer the last pair.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n &lt; 4 → [] · all values equal · large values (64-bit is fine) · negative target.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/3sum/">#15 3Sum</a> · #454 4Sum II · #16 3Sum Closest</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; skip repeated a[i] and a[j]; two pointers for the last pair; after a hit skip repeated a[l]. O(n³).</p></div></div>
