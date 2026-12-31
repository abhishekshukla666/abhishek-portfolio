---
{
 "title": "Minimum Remove to Make Valid Parentheses",
 "lc": 1249,
 "difficulty": "Medium",
 "tags": [
  "Stack",
  "Indices",
  "Two passes"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Matching and nesting",
 "weight": 4,
 "technique": "Stack of \"(\" indices",
 "description": "A string of lowercase letters and brackets. Remove the fewest brackets so it's valid, and return any such result.",
 "problem": [
  "A string of lowercase letters and brackets. Remove the fewest brackets so it's valid, and return any such result.",
  "Two kinds of bad bracket: a \")\" that closes nothing, and a \"(\" that is never closed. Find both and drop them."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵.",
  "Any valid answer with the fewest removals is accepted."
 ],
 "example": "\"lee(t(c)o)de)\" → \"lee(t(c)o)de\"\n\"a)b(c)d\"       → \"ab(c)d\"\n\"))((\"          → \"\"",
 "exampleNote": "Letters are never removed.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n) output"
 },
 "prev": {
  "title": "Minimum Add to Make Parentheses Valid",
  "url": "/notes/dsa/stacks/minimum-add-to-make-parentheses-valid/"
 },
 "next": {
  "title": "Valid Parenthesis String",
  "url": "/notes/dsa/stacks/valid-parenthesis-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Stack of open indices, mark the bad ones" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> push the index of each "(". A ")" pops one; with nothing to pop it's bad. Indices left on the stack at the end are unclosed "(".</p>

<ol><li>"(" → push i.</li><li>")" → pop, or mark i bad.</li><li>Mark the leftover indices.</li><li>Keep the rest.</li></ol>

```swift
func minRemoveToMakeValid(_ s: String) -> String {
    let chars = Array(s)
    var keep = [Bool](repeating: true, count: chars.count)
    var open: [Int] = []  // indices of unmatched "("
    for i in chars.indices {
        if chars[i] == "(" { open.append(i) }
        else if chars[i] == ")" && open.popLast() == nil {
            keep[i] = false  // closes nothing
        }
    }
    for i in open { keep[i] = false }  // never closed
    return String(chars.indices.filter { keep[$0] }
                               .map { chars[$0] })
}
```

<p class="dsa-note">One pass plus a rebuild.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two passes with a counter" time="O(n)" space="O(n) output" >}}
<p><b>Idea.</b> left to right, drop any ")" with no open "(" before it. Then exactly <code>open</code> extra "(" remain; drop the last ones, scanning from the right.</p>

<ol><li>Pass 1: skip ")" when open == 0.</li><li>Pass 2 (reverse): skip "(" while open &gt; 0.</li><li>Reverse back.</li></ol>

```swift
func minRemoveToMakeValid(_ s: String) -> String {
    var firstPass: [Character] = [], open = 0
    for ch in s {  // drop ")" that closes nothing
        if ch == "(" { open += 1 }
        else if ch == ")" {
            if open == 0 { continue }
            open -= 1
        }
        firstPass.append(ch)
    }
    var result: [Character] = []
    for ch in firstPass.reversed() {  // drop the last open "("
        if ch == "(" && open > 0 { open -= 1; continue }
        result.append(ch)
    }
    return String(result.reversed())
}
```

<p class="dsa-note">No index bookkeeping: just counts.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"a)b(c)d("</code> · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Char</th><th>open stack</th><th>Bad</th></tr></thead><tbody><tr><td>1</td><td>)</td><td>empty</td><td>1</td></tr><tr><td>3</td><td>(</td><td>3</td><td></td></tr><tr><td>5</td><td>)</td><td>empty (popped 3)</td><td></td></tr><tr><td>7</td><td>(</td><td>7</td><td></td></tr><tr class="hit"><td>End</td><td></td><td>7 left</td><td>1, 7 → "ab(c)d" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Index stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two passes</td><td>O(n)</td><td>O(n) output</td><td>No indices</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Remove the fewest brackets → <b>unmatched ")"</b> found on the way, <b>unmatched "("</b> left on the stack.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No brackets · everything removed · nested valid parts.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/minimum-add-to-make-parentheses-valid/">#921 Minimum Add to Make Parentheses Valid</a> · <a href="/notes/dsa/backtracking/remove-invalid-parentheses/">#301 Remove Invalid Parentheses</a> · <a href="/notes/dsa/stacks/valid-parentheses/">#20 Valid Parentheses</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Stack of "(" indices; unmatched ")" and leftover indices are removed.</p></div></div>
