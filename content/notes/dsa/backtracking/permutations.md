---
{
 "title": "Permutations",
 "lc": 46,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Used array",
  "Swap"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Permutations",
 "weight": 8,
 "technique": "Any unused element can go next",
 "description": "Return every ordering of a list of distinct integers.",
 "problem": [
  "Return every ordering of a list of distinct integers.",
  "Unlike subsets, order matters: at each position any element not yet used can be placed. n! leaves."
 ],
 "constraints": [
  "1 ≤ n ≤ 6; values distinct."
 ],
 "example": "[1, 2, 3]\n→ [1,2,3] [1,3,2] [2,1,3]\n  [2,3,1] [3,1,2] [3,2,1]\n[0, 1] → [0,1] [1,0]",
 "exampleNote": "3! = 6.",
 "approachCount": 3,
 "best": {
  "time": "O(n · n!)",
  "space": "O(n) stack"
 },
 "prev": {
  "title": "Combination Sum III",
  "url": "/notes/dsa/backtracking/combination-sum-iii/"
 },
 "next": {
  "title": "Permutations II",
  "url": "/notes/dsa/backtracking/permutations-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Insert each value into every gap" time="O(n · n!)" space="O(n · n!)" >}}
<p><b>Idea.</b> permutations of the first k values come from inserting value k into every position of each permutation of the first k − 1.</p>

<ol><li>result = [[]].</li><li>For x: each p becomes p with x at 0…p.count.</li></ol>

```swift
func permute(_ nums: [Int]) -> [[Int]] {
    var result: [[Int]] = [[]]
    for x in nums {
        result = result.flatMap { p in
            (0...p.count).map { i -> [Int] in
                var q = p; q.insert(x, at: i); return q
            }
        }
    }
    return result
}
```

<p class="dsa-note">Iterative; builds every intermediate level.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Backtracking with a used array" time="O(n · n!)" space="O(n)" >}}
<p><b>Idea.</b> fill positions one at a time; any element not yet used may go next. Mark it, recurse, unmark.</p>

<ol><li>path full → record.</li><li>For each unused i: mark, append, recurse, undo both.</li></ol>

```swift
func permute(_ nums: [Int]) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    var used = [Bool](repeating: false, count: nums.count)
    func backtrack() {
        if path.count == nums.count { result.append(path); return }
        for i in nums.indices where !used[i] {
            used[i] = true; path.append(nums[i])
            backtrack()
            path.removeLast(); used[i] = false
        }
    }
    backtrack()
    return result
}
```

<p class="dsa-note">The general template; extends to duplicates (#47).</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Swap into place" time="O(n · n!)" space="O(n) stack" >}}
<p><b>Idea.</b> positions before first are fixed. Swap each candidate a[i] (i ≥ first) into position first, recurse on first + 1, swap back.</p>

<ol><li>first == n → record a copy.</li><li>For i in first..&lt;n: swap(first, i), recurse, swap back.</li></ol>

```swift
func permute(_ nums: [Int]) -> [[Int]] {
    var a = nums, result: [[Int]] = []
    func backtrack(_ first: Int) {
        if first == a.count { result.append(a); return }
        for i in first..<a.count {
            a.swapAt(first, i)  // a[i] takes position first
            backtrack(first + 1)
            a.swapAt(first, i)  // undo
        }
    }
    backtrack(0)
    return result
}
```

<p class="dsa-note">No used array and no separate path.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1, 2, 3]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>first</th><th>Swap</th><th>a</th><th>Records</th></tr></thead><tbody><tr><td>0</td><td>0↔0</td><td>1 2 3</td><td>[1,2,3], [1,3,2]</td></tr><tr><td>0</td><td>0↔1</td><td>2 1 3</td><td>[2,1,3], [2,3,1]</td></tr><tr class="hit"><td>0</td><td>0↔2</td><td>3 2 1</td><td>[3,2,1], [3,1,2] → 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Insert into gaps</td><td>O(n · n!)</td><td>O(n · n!)</td><td>Iterative</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Used array</td><td>O(n · n!)</td><td>O(n)</td><td>Default template</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Swap in place</td><td>O(n · n!)</td><td>O(n)</td><td>No extra arrays</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"All orderings" → backtracking over <b>unused</b> elements (or swap into place).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · n = 6 (720 results).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/permutations-ii/">#47 Permutations II</a> · <a href="/notes/dsa/arrays-and-strings-basics/next-permutation/">#31 Next Permutation</a> · #60 Permutation Sequence</p></div><div class="tk hue-green"><span class="num">In one line</span><p>for i where !used[i] { mark; append; bt(); undo }.</p></div></div>
