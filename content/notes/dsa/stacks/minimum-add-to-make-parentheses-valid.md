---
{
 "title": "Minimum Add to Make Parentheses Valid",
 "lc": 921,
 "difficulty": "Medium",
 "tags": [
  "Counter",
  "Greedy"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Matching and nesting",
 "weight": 3,
 "technique": "Unmatched \")\" + leftover \"(\"",
 "description": "A string of \"(\" and \")\". Return the fewest brackets to insert (anywhere) to make it valid.",
 "problem": [
  "A string of \"(\" and \")\". Return the fewest brackets to insert (anywhere) to make it valid.",
  "Each \")\" with no open bracket before it needs an inserted \"(\"; each \"(\" never closed needs an inserted \")\"."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000."
 ],
 "example": "\"())\"  → 1\n\"(((\"  → 3\n\")(\"   → 2",
 "exampleNote": "\")(\" needs a \"(\" before and a \")\" after.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Nesting Depth of the Parentheses",
  "url": "/notes/dsa/stacks/maximum-nesting-depth-of-the-parentheses/"
 },
 "next": {
  "title": "Minimum Remove to Make Valid Parentheses",
  "url": "/notes/dsa/stacks/minimum-remove-to-make-valid-parentheses/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Stack of unmatched brackets" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> push everything; a ")" on top of a "(" cancels it. Whatever is left can't be matched.</p>

<ol><li>")" with "(" on top → pop.</li><li>Else push.</li><li>Answer = stack.count.</li></ol>

```swift
func minAddToMakeValid(_ s: String) -> Int {
    var stack: [Character] = []
    for ch in s {
        if ch == ")" && stack.last == "(" {
            stack.removeLast()
        } else {
            stack.append(ch)
        }
    }
    return stack.count
}
```

<p class="dsa-note">The leftovers look like ")))(((": each needs one partner.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two counters" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> open = "(" waiting for a match. A ")" uses one if available, otherwise it needs an insertion. At the end, every waiting "(" needs one too.</p>

<ol><li>"(" → open += 1.</li><li>")": open &gt; 0 → open −= 1; else adds += 1.</li><li>Return adds + open.</li></ol>

```swift
func minAddToMakeValid(_ s: String) -> Int {
    var open = 0, adds = 0  // open: unmatched "(" so far
    for ch in s {
        if ch == "(" { open += 1 }
        else if open > 0 { open -= 1 }
        else { adds += 1 }  // ")" with nothing to match
    }
    return adds + open
}
```

<p class="dsa-note">Greedy is safe: matching a ")" with any earlier "(" never hurts.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"())("</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Char</th><th>open</th><th>adds</th></tr></thead><tbody><tr><td>(</td><td>1</td><td>0</td></tr><tr><td>)</td><td>0</td><td>0</td></tr><tr><td>)</td><td>0</td><td>1</td></tr><tr class="hit"><td>(</td><td>1</td><td>1 → 1 + 1 = 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Shows the leftovers</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Counters</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fix a bracket string with the fewest changes → count <b>unmatched closers</b> as you go and <b>unmatched openers</b> at the end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already valid (0) · all "(" · all ")".</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/minimum-remove-to-make-valid-parentheses/">#1249 Minimum Remove to Make Valid Parentheses</a> · #1541 Minimum Insertions to Balance a Parentheses String</p></div><div class="tk hue-green"><span class="num">In one line</span><p>")" with open = 0 → adds += 1; answer adds + open.</p></div></div>
