---
{
 "title": "Subsets",
 "lc": 78,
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
 "weight": 2,
 "technique": "Every node of the choice tree is an answer",
 "description": "Return every subset of a set of distinct integers (the power set), in any order.",
 "problem": [
  "Return every subset of a set of distinct integers (the power set), in any order.",
  "Each element is either in or out, so there are 2ⁿ subsets. Backtracking walks that choice tree; collecting at every node yields each subset exactly once."
 ],
 "constraints": [
  "1 ≤ n ≤ 10; values distinct."
 ],
 "example": "[1, 2, 3]\n→ [] [1] [1,2] [1,2,3] [1,3]\n  [2] [2,3] [3]\n[0] → [] [0]",
 "exampleNote": "Order doesn't matter, but no duplicates.",
 "approachCount": 3,
 "best": {
  "time": "O(n · 2ⁿ)",
  "space": "O(n) + output"
 },
 "prev": {
  "title": "Pow(x, n)",
  "url": "/notes/dsa/backtracking/pow-x-n/"
 },
 "next": {
  "title": "Subsets II",
  "url": "/notes/dsa/backtracking/subsets-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow the list: copy every subset with x added" time="O(n · 2ⁿ)" space="O(n · 2ⁿ)" >}}
<p><b>Idea.</b> start with [[]]. For each value, every existing subset spawns a copy that includes it.</p>

<ol><li>result = [[]].</li><li>For x: result += result.map { $0 + [x] }.</li></ol>

```swift
func subsets(_ nums: [Int]) -> [[Int]] {
    var result: [[Int]] = [[]]
    for x in nums {
        result += result.map { $0 + [x] }  // with x added
    }
    return result
}
```

<p class="dsa-note">No recursion; the output size is the cost anyway.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Bitmask: bit i says \"take nums[i]\"" time="O(n · 2ⁿ)" space="O(n · 2ⁿ)" >}}
<p><b>Idea.</b> the numbers 0…2ⁿ − 1 enumerate every in / out pattern.</p>

<ol><li>For each mask, keep nums[i] where bit i is 1.</li></ol>

```swift
func subsets(_ nums: [Int]) -> [[Int]] {
    (0..<(1 << nums.count)).map { mask in
        nums.indices.filter { mask >> $0 & 1 == 1 }
                    .map { nums[$0] }
    }
}
```

<p class="dsa-note">Handy when n ≤ ~20 and you need to index subsets.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Backtracking with a start index" time="O(n · 2ⁿ)" space="O(n) + output" >}}
<p><b>Idea.</b> the path is the current subset. Record it, then try adding each later element, recurse, and undo.</p>

<ol><li>result.append(path).</li><li>For i in start..&lt;n: append, recurse(i + 1), removeLast.</li></ol>

```swift
func subsets(_ nums: [Int]) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int) {
        result.append(path)  // every node is a subset
        for i in start..<nums.count {
            path.append(nums[i])
            backtrack(i + 1)
            path.removeLast()  // undo the choice
        }
    }
    backtrack(0)
    return result
}
```

<p class="dsa-note">The template for every subset / combination problem.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1, 2, 3]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>path recorded</th><th>Tries next</th></tr></thead><tbody><tr><td>bt(0)</td><td>[]</td><td>1, 2, 3</td></tr><tr><td>bt(1)</td><td>[1]</td><td>2, 3</td></tr><tr><td>bt(2)</td><td>[1, 2]</td><td>3</td></tr><tr><td>bt(3)</td><td>[1, 2, 3]</td><td>—</td></tr><tr><td>bt(3)</td><td>[1, 3]</td><td>—</td></tr><tr class="hit"><td>bt(2), bt(3), bt(3)</td><td>[2], [2, 3], [3]</td><td>→ 8 subsets ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Iterative copy</td><td>O(n · 2ⁿ)</td><td>O(n · 2ⁿ)</td><td>Shortest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Bitmask</td><td>O(n · 2ⁿ)</td><td>O(n · 2ⁿ)</td><td>Indexable</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Backtracking</td><td>O(n · 2ⁿ)</td><td>O(n)</td><td>Default template</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"All subsets" → backtracking with a <b>start index</b>, recording at every node.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · the empty subset is included.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/subsets-ii/">#90 Subsets II</a> · <a href="/notes/dsa/backtracking/combinations/">#77 Combinations</a> · <a href="/notes/dsa/backtracking/permutations/">#46 Permutations</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>record path; for i in start..&lt;n { append; bt(i + 1); removeLast }.</p></div></div>
