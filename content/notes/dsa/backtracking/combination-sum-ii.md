---
{
 "title": "Combination Sum II",
 "lc": 40,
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
 "weight": 6,
 "technique": "i + 1 (use once) + skip equal at same depth",
 "description": "Candidates may repeat; each one may be used at most once. Return all distinct combinations summing to target.",
 "problem": [
  "Candidates may repeat; each one may be used at most once. Return all distinct combinations summing to target.",
  "Two changes from #39: recurse with i + 1 (no reuse), and skip a value equal to the previous one at the same depth, as in Subsets II."
 ],
 "constraints": [
  "1 ≤ candidates ≤ 100; 1 ≤ value ≤ 50; 1 ≤ target ≤ 30."
 ],
 "example": "[10,1,2,7,6,1,5], target 8\n→ [1,1,6] [1,2,5] [1,7] [2,6]\n[2,5,2,1,2], target 5\n→ [1,2,2] [5]",
 "exampleNote": "[1, 7] appears once although there are two 1s.",
 "approachCount": 2,
 "best": {
  "time": "O(2ⁿ)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Combination Sum",
  "url": "/notes/dsa/backtracking/combination-sum/"
 },
 "next": {
  "title": "Combination Sum III",
  "url": "/notes/dsa/backtracking/combination-sum-iii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Include / exclude, dedupe with a Set" time="O(2ⁿ · n)" space="O(2ⁿ · n)" >}}
<p><b>Idea.</b> try every subset whose sum reaches target; sorting each hit lets a Set remove duplicates.</p>

<ol><li>Take or skip each index.</li><li>remain == 0 → insert the sorted path.</li></ol>

```swift
func combinationSum2(_ candidates: [Int],
                     _ target: Int) -> [[Int]] {
    var found = Set<[Int]>(), path: [Int] = []
    func dfs(_ i: Int, _ remain: Int) {
        if remain == 0 { found.insert(path.sorted()); return }
        if i == candidates.count || remain < 0 { return }
        path.append(candidates[i])
        dfs(i + 1, remain - candidates[i])
        path.removeLast()
        dfs(i + 1, remain)
    }
    dfs(0, target)
    return Array(found)
}
```

<p class="dsa-note">Explores the duplicate branches it later throws away.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sorted, skip equal values at the same depth" time="O(2ⁿ)" space="O(n)" >}}
<p><b>Idea.</b> sorted candidates; in each loop use each distinct value once (i &gt; start and equal → continue); break once too big.</p>

<ol><li>Sort.</li><li>c[i] &gt; remain → break.</li><li>i &gt; start and c[i] == c[i − 1] → continue.</li><li>Recurse with i + 1.</li></ol>

```swift
func combinationSum2(_ candidates: [Int],
                     _ target: Int) -> [[Int]] {
    let c = candidates.sorted()
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int, _ remain: Int) {
        if remain == 0 { result.append(path); return }
        for i in start..<c.count {
            if c[i] > remain { break }
            if i > start && c[i] == c[i - 1] { continue }
            path.append(c[i])
            backtrack(i + 1, remain - c[i])  // each used once
            path.removeLast()
        }
    }
    backtrack(0, target)
    return result
}
```

<p class="dsa-note">No duplicate is ever generated, so no Set is needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">sorted <code>[1,1,2,5,6,7,10]</code>, target 8 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>path</th><th>remain</th><th>Found / skipped</th></tr></thead><tbody><tr><td>[1, 1]</td><td>6</td><td>6 → [1,1,6]</td></tr><tr><td>[1, 2]</td><td>5</td><td>5 → [1,2,5]</td></tr><tr><td>[1]</td><td>7</td><td>7 → [1,7]</td></tr><tr class="hit"><td>root</td><td>8</td><td>second 1 skipped; [2, 6] found → 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set dedupe</td><td>O(2ⁿ · n)</td><td>O(2ⁿ · n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Skip duplicates</td><td>O(2ⁿ)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Use-once combinations with repeated values → <b>sort</b>, <b>i + 1</b>, and skip equal values at the same depth.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All candidates equal · no answer · target hit exactly by one value.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/combination-sum/">#39 Combination Sum</a> · <a href="/notes/dsa/backtracking/subsets-ii/">#90 Subsets II</a> · <a href="/notes/dsa/backtracking/combination-sum-iii/">#216 Combination Sum III</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sorted; break if too big; continue if i &gt; start and c[i] == c[i − 1]; recurse i + 1.</p></div></div>
