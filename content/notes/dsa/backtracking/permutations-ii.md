---
{
 "title": "Permutations II",
 "lc": 47,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Duplicates"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Permutations",
 "weight": 9,
 "technique": "Equal values are used in order",
 "description": "nums may contain duplicates; return all distinct permutations.",
 "problem": [
  "nums may contain duplicates; return all distinct permutations.",
  "Treat equal values as if they must be used left to right: the second 1 may only be placed after the first 1 is already in the path. That removes every duplicate ordering."
 ],
 "constraints": [
  "1 ≤ n ≤ 8."
 ],
 "example": "[1, 1, 2]\n→ [1,1,2] [1,2,1] [2,1,1]\n[1, 2, 3] → all 6",
 "exampleNote": "3! / 2! = 3.",
 "approachCount": 2,
 "best": {
  "time": "O(n · n!)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Permutations",
  "url": "/notes/dsa/backtracking/permutations/"
 },
 "next": {
  "title": "Letter Combinations of a Phone Number",
  "url": "/notes/dsa/backtracking/letter-combinations-of-a-phone-number/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="All permutations into a Set" time="O(n · n!)" space="O(n · n!)" >}}
<p><b>Idea.</b> generate every ordering as in #46 and let a Set drop repeats.</p>

<ol><li>Swap-based permutations.</li><li>Insert each into Set&lt;[Int]&gt;.</li></ol>

```swift
func permuteUnique(_ nums: [Int]) -> [[Int]] {
    var a = nums, found = Set<[Int]>()
    func backtrack(_ first: Int) {
        if first == a.count { found.insert(a); return }
        for i in first..<a.count {
            a.swapAt(first, i)
            backtrack(first + 1)
            a.swapAt(first, i)
        }
    }
    backtrack(0)
    return Array(found)
}
```

<p class="dsa-note">With many duplicates, almost everything generated is thrown away.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sorted + used array + \"previous copy first\" rule" time="O(n · n!)" space="O(n)" >}}
<p><b>Idea.</b> after sorting, skip nums[i] if it equals nums[i − 1] and that earlier copy isn't used yet. So copies always enter the path in index order.</p>

<ol><li>Sort.</li><li>Skip used[i].</li><li>Skip if i &gt; 0, equal to the previous, and !used[i − 1].</li><li>Otherwise as in #46.</li></ol>

```swift
func permuteUnique(_ nums: [Int]) -> [[Int]] {
    let nums = nums.sorted()
    var result: [[Int]] = [], path: [Int] = []
    var used = [Bool](repeating: false, count: nums.count)
    func backtrack() {
        if path.count == nums.count { result.append(path); return }
        for i in nums.indices where !used[i] {
            if i > 0 && nums[i] == nums[i - 1] && !used[i - 1] {
                continue  // the earlier copy must go first
            }
            used[i] = true; path.append(nums[i])
            backtrack()
            path.removeLast(); used[i] = false
        }
    }
    backtrack()
    return result
}
```

<p class="dsa-note">Generates each distinct permutation exactly once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1a, 1b, 2]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>path</th><th>Allowed next</th><th>Skipped</th></tr></thead><tbody><tr><td>[]</td><td>1a, 2</td><td>1b (1a unused)</td></tr><tr><td>[1a]</td><td>1b, 2</td><td></td></tr><tr><td>[1a, 1b] / [1a, 2]</td><td>2 / 1b</td><td>→ [1,1,2], [1,2,1]</td></tr><tr class="hit"><td>[2]</td><td>1a then 1b</td><td>1b first → [2,1,1] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set dedupe</td><td>O(n · n!)</td><td>O(n · n!)</td><td>Wasteful</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Ordered copies</td><td>O(n · n!)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Permutations with duplicates → sort; skip a copy while <b>its earlier twin is unused</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal (one result) · no duplicates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/permutations/">#46 Permutations</a> · <a href="/notes/dsa/backtracking/subsets-ii/">#90 Subsets II</a> · <a href="/notes/dsa/backtracking/combination-sum-ii/">#40 Combination Sum II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; skip if used[i], or nums[i] == nums[i − 1] and !used[i − 1].</p></div></div>
