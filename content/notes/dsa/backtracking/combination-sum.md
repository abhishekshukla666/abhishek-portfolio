---
{
 "title": "Combination Sum",
 "lc": 39,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Reuse allowed"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Subsets and combinations",
 "weight": 5,
 "technique": "Recurse with i (not i + 1) to allow reuse",
 "description": "Distinct candidates; return every combination that sums to target. A number may be used any number of times; combinations are unordered.",
 "problem": [
  "Distinct candidates; return every combination that sums to target. A number may be used any number of times; combinations are unordered.",
  "To avoid [2, 3] and [3, 2] both appearing, choose in index order. To allow reuse, the next choice may start at the same index."
 ],
 "constraints": [
  "1 ≤ candidates ≤ 30; 2 ≤ value ≤ 40; 1 ≤ target ≤ 40."
 ],
 "example": "[2, 3, 6, 7], target 7\n→ [2, 2, 3] [7]\n[2, 3, 5], target 8\n→ [2,2,2,2] [2,3,3] [3,5]",
 "exampleNote": "Every value is positive, so a sum over target can stop.",
 "approachCount": 2,
 "best": {
  "time": "O(2^(t / min))",
  "space": "O(t / min)"
 },
 "prev": {
  "title": "Combinations",
  "url": "/notes/dsa/backtracking/combinations/"
 },
 "next": {
  "title": "Combination Sum II",
  "url": "/notes/dsa/backtracking/combination-sum-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Take it (again) or move on" time="O(2^(t / min))" space="O(t / min)" >}}
<p><b>Idea.</b> at index i: either use candidates[i] once more and stay at i, or never use it again and go to i + 1.</p>

<ol><li>remain == 0 → record.</li><li>Out of candidates or remain &lt; 0 → stop.</li><li>Take: stay at i. Skip: i + 1.</li></ol>

```swift
func combinationSum(_ candidates: [Int],
                    _ target: Int) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    func dfs(_ i: Int, _ remain: Int) {
        if remain == 0 { result.append(path); return }
        if i == candidates.count || remain < 0 { return }
        path.append(candidates[i])
        dfs(i, remain - candidates[i])  // take it (again)
        path.removeLast()
        dfs(i + 1, remain)  // never use it again
    }
    dfs(0, target)
    return result
}
```

<p class="dsa-note">A binary choice tree; no sorting needed.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sorted loop from start, break when too big" time="O(2^(t / min))" space="O(t / min)" >}}
<p><b>Idea.</b> sort; loop over candidates from start. Once a candidate exceeds what's left, all later ones do too, so break.</p>

<ol><li>Sort.</li><li>For i in start..&lt;n: c[i] &gt; remain → break.</li><li>Append; recurse(i, remain − c[i]); undo.</li></ol>

```swift
func combinationSum(_ candidates: [Int],
                    _ target: Int) -> [[Int]] {
    let c = candidates.sorted()
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int, _ remain: Int) {
        if remain == 0 { result.append(path); return }
        for i in start..<c.count {
            if c[i] > remain { break }  // sorted: rest bigger
            path.append(c[i])
            backtrack(i, remain - c[i])  // i: reuse allowed
            path.removeLast()
        }
    }
    backtrack(0, target)
    return result
}
```

<p class="dsa-note">The early break prunes far more than the remain &lt; 0 check.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[2, 3, 6, 7]</code>, target 7 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>path</th><th>remain</th><th>Action</th></tr></thead><tbody><tr><td>[2, 2]</td><td>3</td><td>try 2: remain 1 → nothing fits</td></tr><tr><td>[2, 2, 3]</td><td>0</td><td>record</td></tr><tr><td>[2, 3]</td><td>2</td><td>3 &gt; 2 → break</td></tr><tr><td>[3]</td><td>4</td><td>3 → [3, 3] remain 1; 6 &gt; 4 break</td></tr><tr class="hit"><td>[7]</td><td>0</td><td>record → 2 results ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Take / skip</td><td>Exponential</td><td>O(t / min)</td><td>No sort</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sorted + break</td><td>Exponential</td><td>O(t / min)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Combinations with <b>unlimited reuse</b> → recurse with the same index; sort and break on overshoot.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No combination (empty) · target smaller than every candidate · one candidate.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/combination-sum-ii/">#40 Combination Sum II</a> · <a href="/notes/dsa/backtracking/combination-sum-iii/">#216 Combination Sum III</a> · <a href="/notes/dsa/knapsack/coin-change/">#322 Coin Change</a> · <a href="/notes/dsa/knapsack/coin-change-ii/">#518 Coin Change II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sorted; for i in start..&lt;n { if c[i] &gt; remain break; append; bt(i, remain − c[i]); undo }.</p></div></div>
