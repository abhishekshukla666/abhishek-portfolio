---
{
 "title": "Subsets II",
 "lc": 90,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Duplicates"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Subsets and combinations",
 "weight": 3,
 "technique": "Sort, skip equal values at the same depth",
 "description": "Like Subsets, but nums may contain duplicates. Return all distinct subsets.",
 "problem": [
  "Like Subsets, but nums may contain duplicates. Return all distinct subsets.",
  "After sorting, equal values sit together. At one level of the tree, choosing the second 2 instead of the first 2 leads to the same subsets, so skip it."
 ],
 "constraints": [
  "1 ≤ n ≤ 10."
 ],
 "example": "[1, 2, 2]\n→ [] [1] [1,2] [1,2,2] [2] [2,2]\n[0] → [] [0]",
 "exampleNote": "[1, 2] appears once, although there are two 2s.",
 "approachCount": 2,
 "best": {
  "time": "O(n · 2ⁿ)",
  "space": "O(n) + output"
 },
 "prev": {
  "title": "Subsets",
  "url": "/notes/dsa/backtracking/subsets/"
 },
 "next": {
  "title": "Combinations",
  "url": "/notes/dsa/backtracking/combinations/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="All subsets of the sorted array, deduplicated" time="O(n · 2ⁿ)" space="O(n · 2ⁿ)" >}}
<p><b>Idea.</b> sorting makes equal subsets identical arrays, so a Set removes repeats.</p>

<ol><li>Sort.</li><li>Generate every bitmask subset into a Set&lt;[Int]&gt;.</li></ol>

```swift
func subsetsWithDup(_ nums: [Int]) -> [[Int]] {
    let nums = nums.sorted()  // equal subsets look equal
    var seen = Set<[Int]>()
    for mask in 0..<(1 << nums.count) {
        seen.insert(nums.indices.filter { mask >> $0 & 1 == 1 }
                                .map { nums[$0] })
    }
    return Array(seen)
}
```

<p class="dsa-note">Still generates all 2ⁿ, duplicates included.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Backtracking that skips repeated choices" time="O(n · 2ⁿ)" space="O(n) + output" >}}
<p><b>Idea.</b> in one loop (one depth), use each distinct value once: skip i when nums[i] == nums[i − 1] and i &gt; start.</p>

<ol><li>Sort.</li><li>In the loop: i &gt; start and equal to the previous → continue.</li><li>Otherwise as in Subsets.</li></ol>

```swift
func subsetsWithDup(_ nums: [Int]) -> [[Int]] {
    let nums = nums.sorted()
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int) {
        result.append(path)
        for i in start..<nums.count {
            if i > start && nums[i] == nums[i - 1] { continue }
            path.append(nums[i])
            backtrack(i + 1)
            path.removeLast()
        }
    }
    backtrack(0)
    return result
}
```

<p class="dsa-note">i &gt; start (not i &gt; 0) still lets a duplicate be taken deeper in the same path.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1, 2, 2]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Recorded</th><th>Loop</th></tr></thead><tbody><tr><td>bt(0)</td><td>[]</td><td>1, 2, skip second 2</td></tr><tr><td>bt(1)</td><td>[1]</td><td>2, skip</td></tr><tr><td>bt(2)</td><td>[1, 2]</td><td>2 (i == start: allowed)</td></tr><tr><td>bt(3)</td><td>[1, 2, 2]</td><td></td></tr><tr class="hit"><td>bt(2) from root</td><td>[2], then [2, 2]</td><td>→ 6 subsets ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set of sorted subsets</td><td>O(n · 2ⁿ)</td><td>O(n · 2ⁿ)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Skip at same depth</td><td>O(n · 2ⁿ)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Duplicates in a subset / combination problem → <b>sort</b> and skip <code>i &gt; start &amp;&amp; a[i] == a[i − 1]</code>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal · no duplicates (same as #78).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/subsets/">#78 Subsets</a> · <a href="/notes/dsa/backtracking/combination-sum-ii/">#40 Combination Sum II</a> · <a href="/notes/dsa/backtracking/permutations-ii/">#47 Permutations II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; in the loop, continue if i &gt; start and nums[i] == nums[i − 1].</p></div></div>
