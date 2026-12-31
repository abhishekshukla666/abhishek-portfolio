---
{
 "title": "Remove Invalid Parentheses",
 "lc": 301,
 "difficulty": "Hard",
 "tags": [
  "BFS",
  "Backtracking",
  "Pruning"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Hard backtracking",
 "weight": 17,
 "technique": "Count the extra \"(\" and \")\" first",
 "description": "Remove the minimum number of brackets to make s valid; return every distinct result. Letters stay.",
 "problem": [
  "Remove the minimum number of brackets to make s valid; return every distinct result. Letters stay.",
  "Two views: BFS removes one character per level, so the first level with a valid string is the minimum. Or count exactly how many \"(\" and \")\" must go and only explore removals of those."
 ],
 "constraints": [
  "1 ≤ n ≤ 25; at most 20 brackets.",
  "Answers in any order."
 ],
 "example": "\"()())()\" → (())() ()()()\n\"(a)())()\" → (a())() (a)()()\n\")(\"      → \"\"",
 "exampleNote": "One \")\" too many in the first two.",
 "approachCount": 2,
 "best": {
  "time": "O(2ⁿ)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Sudoku Solver",
  "url": "/notes/dsa/backtracking/sudoku-solver/"
 },
 "next": {
  "title": "Unique Paths III",
  "url": "/notes/dsa/backtracking/unique-paths-iii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS by number of removals" time="O(n · 2ⁿ)" space="O(2ⁿ)" >}}
<p><b>Idea.</b> level k holds every string with k characters removed. Check a level for valid strings; if any, that's the answer.</p>

<ol><li>level = {s}.</li><li>Valid strings in level → return them.</li><li>Next level: remove one bracket from each string (Set removes repeats).</li></ol>

```swift
func removeInvalidParentheses(_ s: String) -> [String] {
    func isValid(_ t: String) -> Bool {
        var bal = 0
        for ch in t {
            if ch == "(" { bal += 1 }
            else if ch == ")" { bal -= 1; if bal < 0 { return false } }
        }
        return bal == 0
    }
    var level: Set<String> = [s]
    while true {
        let valid = level.filter(isValid)
        if !valid.isEmpty { return Array(valid) }  // fewest removals
        var next = Set<String>()
        for t in level {
            let c = Array(t)
            for i in c.indices where c[i] == "(" || c[i] == ")" {
                var d = c; d.remove(at: i); next.insert(String(d))
            }
        }
        level = next
    }
}
```

<p class="dsa-note">Easy to trust; levels can get large.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="DFS with exact removal counts" time="O(2ⁿ)" space="O(n)" >}}
<p><b>Idea.</b> a first pass counts the unmatched ")" (right) and leftover "(" (left): exactly those must be removed. DFS chooses which ones, keeping an open count so the kept string never goes negative.</p>

<ol><li>Count left and right.</li><li>At "(": remove if left &gt; 0; or keep (open + 1).</li><li>At ")": remove if right &gt; 0; or keep if open &gt; 0.</li><li>End with all counts 0 → record.</li></ol>

```swift
func removeInvalidParentheses(_ s: String) -> [String] {
    let c = Array(s)
    var left = 0, right = 0  // extra "(" and ")" to remove
    for ch in c {
        if ch == "(" { left += 1 }
        else if ch == ")" { if left > 0 { left -= 1 } else { right += 1 } }
    }
    var result = Set<String>(), path: [Character] = []
    func dfs(_ i: Int, _ l: Int, _ r: Int, _ open: Int) {
        if i == c.count {
            if l == 0 && r == 0 && open == 0 {
                result.insert(String(path))
            }
            return
        }
        let ch = c[i]
        if ch == "(" && l > 0 { dfs(i + 1, l - 1, r, open) }  // drop
        if ch == ")" && r > 0 { dfs(i + 1, l, r - 1, open) }
        path.append(ch)  // keep it
        if ch == "(" { dfs(i + 1, l, r, open + 1) }
        else if ch == ")" { if open > 0 { dfs(i + 1, l, r, open - 1) } }
        else { dfs(i + 1, l, r, open) }
        path.removeLast()
    }
    dfs(0, left, right, 0)
    return Array(result)
}
```

<p class="dsa-note">Only minimal removals are ever explored.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"()())()"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Detail</th></tr></thead><tbody><tr><td>Count</td><td class=mono>left = 0, right = 1</td></tr><tr><td>Drop the ")" at 1</td><td class=mono>"(())()" … ✓</td></tr><tr class="hit"><td>Drop the ")" at 3 or 4</td><td class=mono>"()()()" (same string twice, Set keeps one) ✓</td></tr><tr><td>Others</td><td class=mono>open would go negative → cut</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS levels</td><td>O(n · 2ⁿ)</td><td>O(2ⁿ)</td><td>Easy to trust</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Counted DFS</td><td>O(2ⁿ)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Remove the fewest to make valid, return all" → <b>BFS levels</b>, or count exact removals and DFS.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already valid · only letters · all brackets removed ("").</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/minimum-remove-to-make-valid-parentheses/">#1249 Minimum Remove to Make Valid Parentheses</a> · <a href="/notes/dsa/stacks/minimum-add-to-make-parentheses-valid/">#921 Minimum Add to Make Parentheses Valid</a> · <a href="/notes/dsa/backtracking/generate-parentheses/">#22 Generate Parentheses</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Count extra ( and ); DFS: drop if quota, keep if open stays ≥ 0; record when all counts are 0.</p></div></div>
