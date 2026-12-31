---
{
 "title": "3Sum",
 "lc": 15,
 "difficulty": "Medium",
 "tags": [
  "Sort + two pointers",
  "Skip duplicates"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 7,
 "technique": "Fix one, two-pointer the rest",
 "description": "Return all unique triplets [a, b, c] from nums with a + b + c = 0. Triplets must not repeat, even if values do.",
 "problem": [
  "Return all <b>unique</b> triplets [a, b, c] from nums with a + b + c = 0. Triplets must not repeat, even if values do.",
  "Like picking three friends whose debts cancel out: fix the first person, then search the sorted rest for a pair that balances them."
 ],
 "constraints": [
  "3 ≤ n ≤ 3000; −10⁵ ≤ nums[i] ≤ 10⁵."
 ],
 "example": "Input:  [-1, 0, 1, 2, -1, -4]\nOutput: [[-1, -1, 2], [-1, 0, 1]]\n\nInput:  [0, 0, 0]\nOutput: [[0, 0, 0]]",
 "exampleNote": "[-1, 0, 1] appears once even though there are two −1s.",
 "approachCount": 3,
 "best": {
  "time": "O(n²)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Container With Most Water",
  "url": "/notes/dsa/two-pointers/container-with-most-water/"
 },
 "next": {
  "title": "4Sum",
  "url": "/notes/dsa/two-pointers/4sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every triple + a Set" time="O(n³)" space="O(k)" >}}
<p><b>Idea.</b> check every i &lt; j &lt; k; store each match sorted in a Set to remove repeats.</p>

<ol><li>Three loops.</li><li>Sum 0 → insert the sorted triple.</li></ol>

```swift
func threeSum(_ nums: [Int]) -> [[Int]] {
    let n = nums.count
    var found = Set<[Int]>()
    for i in 0..<n {
        for j in (i + 1)..<n {
            for k in (j + 1)..<n
            where nums[i] + nums[j] + nums[k] == 0 {
                found.insert([nums[i], nums[j], nums[k]].sorted())
            }
        }
    }
    return Array(found)
}
```

<p class="dsa-note">4.5 × 10⁹ triples at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Fix one, hash the third" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> for each i, it's Two Sum on the rest with target −nums[i]: keep a Set of values seen after i.</p>

<ol><li>For j &gt; i: need = −nums[i] − nums[j].</li><li>need seen → record the sorted triple.</li><li>Add nums[j] to seen.</li></ol>

```swift
func threeSum(_ nums: [Int]) -> [[Int]] {
    var found = Set<[Int]>()
    for i in nums.indices {
        var seen = Set<Int>()
        for j in (i + 1)..<nums.count {
            let need = -nums[i] - nums[j]
            if seen.contains(need) {
                found.insert([nums[i], nums[j], need].sorted())
            }
            seen.insert(nums[j])
        }
    }
    return Array(found)
}
```

<p class="dsa-note">Quadratic, but still needs the Set to remove repeats.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort, fix one, two pointers" time="O(n²)" space="O(1) extra" >}}
<p><b>Idea.</b> sort. For each a[i], find pairs summing to −a[i] with two pointers. Skipping equal neighbours removes duplicates without any Set.</p>

<ol><li>a[i] &gt; 0 → stop: the rest are all positive.</li><li>Skip a[i] equal to a[i − 1].</li><li>Two pointers on i + 1 … n − 1; after a match, skip repeated a[l].</li></ol>

```swift
func threeSum(_ nums: [Int]) -> [[Int]] {
    let a = nums.sorted()
    var result: [[Int]] = []
    for i in a.indices {
        if a[i] > 0 { break }  // no way back to 0
        if i > 0 && a[i] == a[i - 1] { continue }  // repeat
        var l = i + 1, r = a.count - 1
        while l < r {
            let sum = a[i] + a[l] + a[r]
            if sum < 0 { l += 1 }
            else if sum > 0 { r -= 1 }
            else {
                result.append([a[i], a[l], a[r]])
                l += 1; r -= 1
                while l < r && a[l] == a[l - 1] { l += 1 }
            }
        }
    }
    return result
}
```

<p class="dsa-note">The standard answer.</p><p class="dsa-why"><b>Why skip only a[l]?</b> After a match, a[l] changes; if it changed, r must change too for the sum to hold, and the r loop takes care of that naturally. Skipping repeated first values (a[i]) stops whole duplicate rounds.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">sorted a = <code>[-4, -1, -1, 0, 1, 2]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>a[i]</th><th>l, r</th><th>Sum</th><th>Action</th></tr></thead><tbody><tr><td>−4</td><td>−1, 2</td><td>−3</td><td>l += 1 (repeats until l = r)</td></tr><tr><td>−1</td><td>−1, 2</td><td>0</td><td>record [−1, −1, 2]; move both</td></tr><tr><td>−1</td><td>0, 1</td><td>0</td><td>record [−1, 0, 1]</td></tr><tr><td>−1 (again)</td><td>—</td><td>—</td><td>skip: same first value</td></tr><tr class="hit"><td>0</td><td>1, 2</td><td>3</td><td>r −= 1; l meets r → done ✓</td></tr></tbody></table></div>

<p class="dsa-note">Two triplets, each found once.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every triple + Set</td><td>O(n³)</td><td>O(k)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Fix one + hash</td><td>O(n²)</td><td>O(n)</td><td>Two Sum reuse</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + two pointers</td><td>O(n²)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>k numbers summing to a target, <b>unique</b> results → sort, fix the first k − 2, two-pointer the last two, skip equal neighbours.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All zeros → one triplet · no answer → [] · many duplicates · all positive → stop at once.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/two-sum/">#1 Two Sum</a> · #16 3Sum Closest · <a href="/notes/dsa/two-pointers/4sum/">#18 4Sum</a> · #259 3Sum Smaller</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; for each new a[i] ≤ 0: two pointers on the rest for −a[i]; after a hit move both and skip repeated a[l]. O(n²).</p></div></div>
