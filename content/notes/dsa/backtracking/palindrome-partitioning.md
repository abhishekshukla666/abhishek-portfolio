---
{
 "title": "Palindrome Partitioning",
 "lc": 131,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "DP table"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Partitioning and grid search",
 "weight": 12,
 "technique": "Cut only after palindromic prefixes",
 "description": "Split s into pieces that are all palindromes; return every such split.",
 "problem": [
  "Split s into pieces that are all palindromes; return every such split.",
  "At each start, try every end where s[start…end] is a palindrome, then split the rest. A precomputed table answers \"is this a palindrome?\" in O(1)."
 ],
 "constraints": [
  "1 ≤ n ≤ 16; lowercase letters."
 ],
 "example": "\"aab\" → [a, a, b] [aa, b]\n\"a\"   → [a]",
 "exampleNote": "\"ab\" isn't a palindrome, so [a, ab] is not a split.",
 "approachCount": 2,
 "best": {
  "time": "O(n · 2ⁿ)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Generate Parentheses",
  "url": "/notes/dsa/backtracking/generate-parentheses/"
 },
 "next": {
  "title": "Restore IP Addresses",
  "url": "/notes/dsa/backtracking/restore-ip-addresses/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking, check palindromes on the fly" time="O(n · 2ⁿ)" space="O(n)" >}}
<p><b>Idea.</b> for each end, test s[start…end] with two pointers before recursing.</p>

<ol><li>For end in start..&lt;n: isPal(start, end) → append, recurse(end + 1), undo.</li></ol>

```swift
func partition(_ s: String) -> [[String]] {
    let c = Array(s)
    func isPal(_ i: Int, _ j: Int) -> Bool {
        var i = i, j = j
        while i < j {
            if c[i] != c[j] { return false }
            i += 1; j -= 1
        }
        return true
    }
    var result: [[String]] = [], path: [String] = []
    func backtrack(_ start: Int) {
        if start == c.count { result.append(path); return }
        for end in start..<c.count where isPal(start, end) {
            path.append(String(c[start...end]))
            backtrack(end + 1)
            path.removeLast()
        }
    }
    backtrack(0)
    return result
}
```

<p class="dsa-note">Re-checks the same substrings in different branches.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Palindrome table first, then backtrack" time="O(n · 2ⁿ)" space="O(n²)" >}}
<p><b>Idea.</b> isPal[i][j] = c[i] == c[j] and (j − i &lt; 2 or isPal[i + 1][j − 1]), filled from the bottom row up. Backtracking then only looks up.</p>

<ol><li>Fill isPal for i from n − 1 down.</li><li>Backtrack over ends where isPal[start][end].</li></ol>

```swift
func partition(_ s: String) -> [[String]] {
    let c = Array(s), n = c.count
    var isPal = [[Bool]](repeating: [Bool](repeating: false,
                         count: n), count: n)
    for i in stride(from: n - 1, through: 0, by: -1) {
        for j in i..<n where c[i] == c[j]
            && (j - i < 2 || isPal[i + 1][j - 1]) {
            isPal[i][j] = true
        }
    }
    var result: [[String]] = [], path: [String] = []
    func backtrack(_ start: Int) {
        if start == n { result.append(path); return }
        for end in start..<n where isPal[start][end] {
            path.append(String(c[start...end]))
            backtrack(end + 1)
            path.removeLast()
        }
    }
    backtrack(0)
    return result
}
```

<p class="dsa-note">Same worst case (the output is exponential), but no repeated checks.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"aab"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>start</th><th>Palindromic ends</th><th>path</th></tr></thead><tbody><tr><td>0</td><td>0 (a), 1 (aa)</td><td></td></tr><tr><td>1 (after a)</td><td>1 (a)</td><td>[a]</td></tr><tr><td>2</td><td>2 (b)</td><td>[a, a] → [a, a, b]</td></tr><tr class="hit"><td>2 (after aa)</td><td>2 (b)</td><td>[aa] → [aa, b] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Check on the fly</td><td>O(n · 2ⁿ)</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Table + backtrack</td><td>O(n · 2ⁿ)</td><td>O(n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"All ways to cut a string so every piece is X" → backtracking over <b>end positions</b>, with X precomputed.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single character · all equal letters (2ⁿ⁻¹ splits) · no palindromes longer than 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#132 Palindrome Partitioning II · <a href="/notes/dsa/two-pointers/longest-palindromic-substring/">#5 Longest Palindromic Substring</a> · <a href="/notes/dsa/backtracking/restore-ip-addresses/">#93 Restore IP Addresses</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>isPal table bottom-up; bt(start): for end where isPal[start][end] { append; bt(end + 1); undo }.</p></div></div>
