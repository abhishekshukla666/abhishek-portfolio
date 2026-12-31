---
{
 "title": "Generate Parentheses",
 "lc": 22,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Constraint"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Partitioning and grid search",
 "weight": 11,
 "technique": "Open if open &lt; n; close if close &lt; open",
 "description": "Return every well-formed string of n pairs of parentheses.",
 "problem": [
  "Return every well-formed string of n pairs of parentheses.",
  "Build left to right with two rules: you may open while fewer than n are open in total, and close only when there's an unmatched open bracket. Those rules never produce an invalid string."
 ],
 "constraints": [
  "1 ≤ n ≤ 8."
 ],
 "example": "n = 3\n→ ((())) (()()) (())()\n  ()(()) ()()()\nn = 1 → ()",
 "exampleNote": "The count is the Catalan number C₃ = 5.",
 "approachCount": 2,
 "best": {
  "time": "O(4ⁿ / √n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Letter Combinations of a Phone Number",
  "url": "/notes/dsa/backtracking/letter-combinations-of-a-phone-number/"
 },
 "next": {
  "title": "Palindrome Partitioning",
  "url": "/notes/dsa/backtracking/palindrome-partitioning/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every string of length 2n, keep the valid ones" time="O(n · 4ⁿ)" space="O(n)" >}}
<p><b>Idea.</b> there are 2²ⁿ strings of brackets; check each with a balance counter.</p>

<ol><li>mask bit i → "(" or ")".</li><li>Keep balanced strings.</li></ol>

```swift
func generateParenthesis(_ n: Int) -> [String] {
    var result: [String] = []
    for mask in 0..<(1 << (2 * n)) {
        var s = "", bal = 0
        for i in 0..<(2 * n) {
            let open = mask >> i & 1 == 1
            s.append(open ? "(" : ")"); bal += open ? 1 : -1
            if bal < 0 { break }  // closed too early
        }
        if bal == 0 && s.count == 2 * n { result.append(s) }
    }
    return result
}
```

<p class="dsa-note">Most of the 4ⁿ strings are invalid.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Backtracking with open / close counts" time="O(4ⁿ / √n)" space="O(n)" >}}
<p><b>Idea.</b> add "(" while open &lt; n; add ")" while close &lt; open. Every leaf is valid.</p>

<ol><li>Length 2n → record.</li><li>open &lt; n → add "(".</li><li>close &lt; open → add ")".</li></ol>

```swift
func generateParenthesis(_ n: Int) -> [String] {
    var result: [String] = [], path: [Character] = []
    func backtrack(_ open: Int, _ close: Int) {
        if path.count == 2 * n { result.append(String(path)); return }
        if open < n {
            path.append("("); backtrack(open + 1, close)
            path.removeLast()
        }
        if close < open {  // something to close
            path.append(")"); backtrack(open, close + 1)
            path.removeLast()
        }
    }
    backtrack(0, 0)
    return result
}
```

<p class="dsa-note">Generates exactly the Catalan-many answers.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>path</th><th>open, close</th><th>Next</th></tr></thead><tbody><tr><td>(</td><td>1, 0</td><td>( or )</td></tr><tr><td>((</td><td>2, 0</td><td>) only → (())</td></tr><tr><td>()</td><td>1, 1</td><td>( only → ()()</td></tr><tr class="hit"><td></td><td></td><td>→ 2 strings ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All strings</td><td>O(n · 4ⁿ)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Counted backtracking</td><td>O(Catalan)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Generate only valid strings → backtracking with <b>constraints that prune invalid prefixes</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · n = 8 (1430 results).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/valid-parentheses/">#20 Valid Parentheses</a> · <a href="/notes/dsa/backtracking/remove-invalid-parentheses/">#301 Remove Invalid Parentheses</a> · <a href="/notes/dsa/backtracking/letter-combinations-of-a-phone-number/">#17 Letter Combinations of a Phone Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>if open &lt; n add "("; if close &lt; open add ")"; record at length 2n.</p></div></div>
