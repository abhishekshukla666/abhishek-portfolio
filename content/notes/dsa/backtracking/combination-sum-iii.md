---
{
 "title": "Combination Sum III",
 "lc": 216,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Bitmask"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Subsets and combinations",
 "weight": 7,
 "technique": "k digits from 1…9, each once",
 "description": "Find all combinations of k distinct digits from 1…9 that sum to n.",
 "problem": [
  "Find all combinations of k distinct digits from 1…9 that sum to n.",
  "Only 2⁹ = 512 digit sets exist, so even trying them all is cheap. Backtracking with pruning is the general method."
 ],
 "constraints": [
  "2 ≤ k ≤ 9; 1 ≤ n ≤ 60."
 ],
 "example": "k = 3, n = 7 → [1, 2, 4]\nk = 3, n = 9\n→ [1,2,6] [1,3,5] [2,3,4]\nk = 4, n = 1 → []",
 "exampleNote": "The smallest sum of 4 distinct digits is 10.",
 "approachCount": 2,
 "best": {
  "time": "O(C(9, k) · k)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Combination Sum II",
  "url": "/notes/dsa/backtracking/combination-sum-ii/"
 },
 "next": {
  "title": "Permutations",
  "url": "/notes/dsa/backtracking/permutations/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="All 512 digit sets" time="O(2⁹ · 9)" space="O(output)" >}}
<p><b>Idea.</b> each 9-bit mask is a set of digits; keep those with k bits and sum n.</p>

<ol><li>mask.nonzeroBitCount == k.</li><li>Digits of the mask sum to n.</li></ol>

```swift
func combinationSum3(_ k: Int, _ n: Int) -> [[Int]] {
    (0..<512).filter { $0.nonzeroBitCount == k }
        .map { mask in (1...9).filter { mask >> ($0 - 1) & 1 == 1 } }
        .filter { $0.reduce(0, +) == n }
}
```

<p class="dsa-note">Constant work: 512 masks.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Backtracking with two cut-offs" time="O(C(9, k) · k)" space="O(k)" >}}
<p><b>Idea.</b> pick digits in increasing order; stop when k are picked, and break when a digit exceeds the remaining sum.</p>

<ol><li>path.count == k → record if remain == 0.</li><li>For d from start to 9: d &gt; remain → break.</li><li>Recurse(d + 1, remain − d).</li></ol>

```swift
func combinationSum3(_ k: Int, _ n: Int) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int, _ remain: Int) {
        if path.count == k {
            if remain == 0 { result.append(path) }
            return
        }
        for d in stride(from: start, through: 9, by: 1) {
            if d > remain { break }  // bigger digits won't fit
            path.append(d)
            backtrack(d + 1, remain - d)
            path.removeLast()
        }
    }
    backtrack(1, n)
    return result
}
```

<p class="dsa-note">Same skeleton as Combinations plus a sum check.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">k = 3, n = 7 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>path</th><th>remain</th><th>Next</th></tr></thead><tbody><tr><td>[1]</td><td>6</td><td>2…</td></tr><tr class="hit"><td>[1, 2]</td><td>4</td><td>3 → [1,2,3] remain 1 ✗; 4 → [1,2,4] ✓</td></tr><tr><td>[1, 3]</td><td>3</td><td>4 &gt; 3 → break</td></tr><tr><td>[2]</td><td>5</td><td>[2, 3] remain 2 → break → [[1, 2, 4]] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All masks</td><td>O(512 · 9)</td><td>O(output)</td><td>Tiny search space</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Pruned backtracking</td><td>O(C(9, k) · k)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>k distinct items from a small fixed set with a sum → backtracking (or <b>enumerate all masks</b> when the set is tiny).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n too small or too large (empty) · k = 9 (n must be 45).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/combinations/">#77 Combinations</a> · <a href="/notes/dsa/backtracking/combination-sum/">#39 Combination Sum</a> · <a href="/notes/dsa/backtracking/combination-sum-ii/">#40 Combination Sum II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Digits in increasing order; break when d &gt; remain; record at k digits with remain 0.</p></div></div>
