---
{
 "title": "Longest Valid Parentheses",
 "lc": 32,
 "difficulty": "Hard",
 "tags": [
  "Stack",
  "Base index",
  "Two scans"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Matching and nesting",
 "weight": 6,
 "technique": "Stack bottom = index before the run",
 "description": "Return the length of the longest well-formed substring of \"(\" and \")\".",
 "problem": [
  "Return the length of the longest well-formed substring of \"(\" and \")\".",
  "Valid runs are separated by brackets that can never match. Keeping the index of the last such barrier on the stack lets you measure each run as it closes."
 ],
 "constraints": [
  "0 ≤ n ≤ 3 · 10⁴."
 ],
 "example": "\"(()\"     → 2\n\")()())\"  → 4\n\"()(())\"  → 6\n\"\"        → 0",
 "exampleNote": "\"()(())\" is one run: adjacent valid parts join.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Valid Parenthesis String",
  "url": "/notes/dsa/stacks/valid-parenthesis-string/"
 },
 "next": {
  "title": "Remove All Adjacent Duplicates In String",
  "url": "/notes/dsa/stacks/remove-all-adjacent-duplicates-in-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every start, scan with a balance" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, keep a balance; when it returns to 0 the substring is valid; when it goes negative, stop.</p>

<ol><li>bal += 1 or −1.</li><li>bal &lt; 0 → break.</li><li>bal == 0 → record j − i + 1.</li></ol>

```swift
func longestValidParentheses(_ s: String) -> Int {
    let c = Array(s)
    var best = 0
    for i in c.indices {
        var bal = 0
        for j in i..<c.count {
            bal += c[j] == "(" ? 1 : -1
            if bal < 0 { break }
            if bal == 0 { best = max(best, j - i + 1) }
        }
    }
    return best
}
```

<p class="dsa-note">9 · 10⁸ steps at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Stack with a base index" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the stack holds indices of unmatched "(" on top of one base: the index just before the current run (−1 at the start). On ")", pop; if something remains, the run length is i − top; if not, this ")" becomes the new base.</p>

<ol><li>stack = [−1].</li><li>"(" → push i.</li><li>")" → pop; empty → push i; else best = max(best, i − top).</li></ol>

```swift
func longestValidParentheses(_ s: String) -> Int {
    var stack = [-1], best = 0  // bottom: index before the run
    for (i, ch) in s.enumerated() {
        if ch == "(" {
            stack.append(i)
        } else {
            stack.removeLast()
            if let base = stack.last {
                best = max(best, i - base)
            } else {
                stack.append(i)  // unmatched ")" is the new base
            }
        }
    }
    return best
}
```

<p class="dsa-note">The base trick handles runs that join, like "()(())".</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two counter scans" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> left to right, count opens and closes; equal → a valid run of 2 · close; more closes → reset. That misses runs with extra "(" (like "(()"), so also scan right to left with the roles swapped.</p>

<ol><li>Forward: reset when close &gt; open.</li><li>Backward: reset when open &gt; close.</li><li>Record 2 · count whenever they're equal.</li></ol>

```swift
func longestValidParentheses(_ s: String) -> Int {
    let c = Array(s)
    var best = 0
    func scan(_ order: [Int], _ opener: Character) {
        var o = 0, cl = 0
        for i in order {
            if c[i] == opener { o += 1 } else { cl += 1 }
            if o == cl { best = max(best, 2 * cl) }
            else if cl > o { o = 0; cl = 0 }
        }
    }
    scan(Array(c.indices), "(")
    scan(Array(c.indices.reversed()), ")")
    return best
}
```

<p class="dsa-note">Each direction catches what the other misses.</p><p class="dsa-why"><b>DP alternative:</b> dp[i] = length of the valid run ending at i, built from dp[i − 1] and dp[i − dp[i − 1] − 2]. Also O(n), O(n).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>")()())"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Char</th><th>Stack after</th><th>best</th></tr></thead><tbody><tr><td>0</td><td>)</td><td>[0] (new base)</td><td>0</td></tr><tr><td>1</td><td>(</td><td>[0, 1]</td><td>0</td></tr><tr><td>2</td><td>)</td><td>[0]</td><td>2 − 0 = 2</td></tr><tr><td>3</td><td>(</td><td>[0, 3]</td><td>2</td></tr><tr class="hit"><td>4</td><td>)</td><td>[0]</td><td>4 − 0 = 4</td></tr><tr><td>5</td><td>)</td><td>[5] (new base)</td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All starts</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Base-index stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two scans</td><td>O(n)</td><td>O(1)</td><td>Space follow-up</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest valid bracket run → stack of indices with a <b>base</b> marking the last barrier.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · no valid pair · whole string valid · runs joining.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/valid-parentheses/">#20 Valid Parentheses</a> · <a href="/notes/dsa/stacks/minimum-add-to-make-parentheses-valid/">#921 Minimum Add to Make Parentheses Valid</a> · <a href="/notes/dsa/stacks/minimum-remove-to-make-valid-parentheses/">#1249 Minimum Remove to Make Valid Parentheses</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>stack = [−1]; "(" push i; ")" pop, then empty → push i, else best = max(best, i − top).</p></div></div>
