---
{
 "title": "Special Binary String",
 "lc": 761,
 "difficulty": "Hard",
 "tags": [
  "Recursion",
  "Sorting",
  "Decomposition"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Hard backtracking",
 "weight": 19,
 "technique": "Split into top-level pieces, sort descending",
 "description": "A special string has equal 1s and 0s and every prefix has at least as many 1s as 0s (like brackets, 1 = \"(\"). You may swap two adjacent non-empty special s",
 "problem": [
  "A special string has equal 1s and 0s and every prefix has at least as many 1s as 0s (like brackets, 1 = \"(\"). You may swap two adjacent non-empty special substrings, any number of times. Return the lexicographically largest result.",
  "A special string splits uniquely into top-level pieces \"1 inner 0\". Swaps let you reorder those pieces freely, and each inner part can be optimised the same way. So: optimise each inner part recursively, then sort the pieces in descending order."
 ],
 "constraints": [
  "1 ≤ n ≤ 50; s is special."
 ],
 "example": "\"11011000\" → \"11100100\"\n\"10\"       → \"10\"",
 "exampleNote": "Pieces of the inner \"101100\" are \"10\" and \"1100\"; sorted → \"1100\" \"10\".",
 "approachCount": 2,
 "best": {
  "time": "O(n²) (n ≤ 50)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Unique Paths III",
  "url": "/notes/dsa/backtracking/unique-paths-iii/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Search every reachable string" time="Exponential" space="Exponential" >}}
<p><b>Idea.</b> DFS over strings: from each, try every swap of two adjacent special substrings; keep the largest seen.</p>

<ol><li>For each i &lt; j &lt; k with s[i..&lt;j] and s[j..&lt;k] special: swap.</li><li>Track visited strings and the maximum.</li></ol>

```swift
func makeLargestSpecial(_ s: String) -> String {
    func isSpecial(_ t: ArraySlice<Character>) -> Bool {
        var bal = 0
        for ch in t {
            bal += ch == "1" ? 1 : -1
            if bal < 0 { return false }
        }
        return bal == 0
    }
    var seen: Set<String> = [s], stack = [s], best = s
    while let t = stack.popLast() {
        best = max(best, t)
        let c = Array(t), n = c.count
        for i in 0..<n {
            for j in (i + 1)...n where isSpecial(c[i..<j]) {
                for k in stride(from: j + 1, through: n, by: 1)
                where isSpecial(c[j..<k]) {
                    let u = String(c[..<i] + c[j..<k]
                                   + c[i..<j] + c[k...])
                    if seen.insert(u).inserted { stack.append(u) }
                }
            }
        }
    }
    return best
}
```

<p class="dsa-note">Only for checking small cases.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Recursive decomposition + sort" time="O(n²) (n ≤ 50)" space="O(n)" >}}
<p><b>Idea.</b> walk with a balance counter; each time it returns to 0, s[start…i] is a top-level piece "1 inner 0". Replace inner with its own best form, then sort all pieces descending and join.</p>

<ol><li>bal += ±1; bal == 0 → piece found.</li><li>piece = "1" + solve(inner) + "0".</li><li>Join pieces sorted by &gt;.</li></ol>

```swift
func makeLargestSpecial(_ s: String) -> String {
    let c = Array(s)
    var pieces: [String] = [], bal = 0, start = 0
    for (i, ch) in c.enumerated() {
        bal += ch == "1" ? 1 : -1
        if bal == 0 {  // c[start...i] = "1" + inner + "0"
            let inner = String(c[(start + 1)..<i])
            pieces.append("1" + makeLargestSpecial(inner) + "0")
            start = i + 1
        }
    }
    return pieces.sorted(by: >).joined()
}
```

<p class="dsa-note">Same idea as sorting the children of every node in a tree.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"11011000"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Level</th><th>Pieces</th><th>Sorted, joined</th></tr></thead><tbody><tr><td>Top</td><td>"11011000" (one piece)</td><td>1 + best("101100") + 0</td></tr><tr><td>Inner "101100"</td><td>"10", "1100"</td><td>"1100" + "10"</td></tr><tr class="hit"><td>Result</td><td></td><td>"1" + "110010" + "0" = "11100100" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Search all swaps</td><td>Exponential</td><td>Exponential</td><td>Checking only</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Decompose + sort</td><td>O(n²)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Bracket-like string where adjacent balanced blocks can be swapped → <b>decompose into top-level blocks</b>, recurse, sort.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>"10" · already largest · deeply nested.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/valid-parenthesis-string/">#678 Valid Parenthesis String</a> · #856 Score of Parentheses · #1190 Reverse Substrings Between Each Pair of Parentheses</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Split at balance 0 into "1 inner 0"; recurse on inner; sort pieces descending; join.</p></div></div>
