---
{
 "title": "Combinations",
 "lc": 77,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Pruning"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Subsets and combinations",
 "weight": 4,
 "technique": "Stop when too few numbers are left",
 "description": "Return every combination of k numbers chosen from 1…n.",
 "problem": [
  "Return every combination of k numbers chosen from 1…n.",
  "Subsets, but only the ones of size k. Pruning helps: if fewer numbers remain than you still need, that branch can't finish."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 20."
 ],
 "example": "n = 4, k = 2\n→ [1,2] [1,3] [1,4]\n  [2,3] [2,4] [3,4]\nn = 1, k = 1 → [1]",
 "exampleNote": "C(4, 2) = 6.",
 "approachCount": 2,
 "best": {
  "time": "O(k · C(n, k))",
  "space": "O(k)"
 },
 "prev": {
  "title": "Subsets II",
  "url": "/notes/dsa/backtracking/subsets-ii/"
 },
 "next": {
  "title": "Combination Sum",
  "url": "/notes/dsa/backtracking/combination-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Bitmasks with k set bits" time="O(n · 2ⁿ)" space="O(output)" >}}
<p><b>Idea.</b> enumerate all subsets and keep those of size k.</p>

<ol><li>mask.nonzeroBitCount == k → convert to numbers.</li></ol>

```swift
func combine(_ n: Int, _ k: Int) -> [[Int]] {
    (0..<(1 << n)).filter { $0.nonzeroBitCount == k }.map { mask in
        (1...n).filter { mask >> ($0 - 1) & 1 == 1 }
    }
}
```

<p class="dsa-note">Visits all 2ⁿ masks even when C(n, k) is small.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Backtracking with pruning" time="O(k · C(n, k))" space="O(k)" >}}
<p><b>Idea.</b> choose numbers in increasing order. With need numbers still to pick, the next one can be at most n − need + 1.</p>

<ol><li>path.count == k → record.</li><li>For i in start…n − need + 1: append, recurse(i + 1), undo.</li></ol>

```swift
func combine(_ n: Int, _ k: Int) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int) {
        if path.count == k { result.append(path); return }
        let need = k - path.count
        guard start <= n - need + 1 else { return }  // too few
        for i in start...(n - need + 1) {
            path.append(i)
            backtrack(i + 1)
            path.removeLast()
        }
    }
    backtrack(1)
    return result
}
```

<p class="dsa-note">The bound cuts every dead branch.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 4, k = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>path</th><th>need</th><th>Next choices</th></tr></thead><tbody><tr><td>[]</td><td>2</td><td>1…3 (4 can't be first)</td></tr><tr><td>[1]</td><td>1</td><td>2…4 → [1,2] [1,3] [1,4]</td></tr><tr><td>[2]</td><td>1</td><td>3…4 → [2,3] [2,4]</td></tr><tr class="hit"><td>[3]</td><td>1</td><td>4 → [3,4] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Bitmask filter</td><td>O(n · 2ⁿ)</td><td>O(output)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Pruned backtracking</td><td>O(k · C(n, k))</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Choose k of n" → backtracking in increasing order, bounded by <b>n − need + 1</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = n (one answer) · k = 1 · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/subsets/">#78 Subsets</a> · <a href="/notes/dsa/backtracking/combination-sum-iii/">#216 Combination Sum III</a> · <a href="/notes/dsa/backtracking/combination-sum/">#39 Combination Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>if path.count == k record; for i in start…n − need + 1 { append; bt(i + 1); undo }.</p></div></div>
