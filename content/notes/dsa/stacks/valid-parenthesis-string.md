---
{
 "title": "Valid Parenthesis String",
 "lc": 678,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Range",
  "Two stacks"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Matching and nesting",
 "weight": 5,
 "technique": "Track the range of possible open counts",
 "description": "A string of \"(\", \")\" and \"*\", where each \"*\" can be \"(\", \")\" or nothing. Return whether some choice makes it valid.",
 "problem": [
  "A string of \"(\", \")\" and \"*\", where each \"*\" can be \"(\", \")\" or nothing. Return whether some choice makes it valid.",
  "Instead of trying every choice, track how many brackets could be open: a low and a high estimate."
 ],
 "constraints": [
  "1 ≤ n ≤ 100."
 ],
 "example": "\"()\"     → true\n\"(*)\"    → true\n\"(*))\"   → true\n\")*(\"    → false",
 "exampleNote": "In \"(*))\", the star becomes \"(\".",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Minimum Remove to Make Valid Parentheses",
  "url": "/notes/dsa/stacks/minimum-remove-to-make-valid-parentheses/"
 },
 "next": {
  "title": "Longest Valid Parentheses",
  "url": "/notes/dsa/stacks/longest-valid-parentheses/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised choices" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> ok(i, open): can the rest be completed with open brackets currently open? A star tries all three options.</p>

<ol><li>open &lt; 0 → false; end → open == 0.</li><li>"*" → any of open + 1, open − 1, open.</li><li>Memoise on (i, open).</li></ol>

```swift
func checkValidString(_ s: String) -> Bool {
    let c = Array(s), n = c.count
    var memo = [[Bool?]](repeating: [Bool?](repeating: nil,
                         count: n + 1), count: n + 1)
    func ok(_ i: Int, _ open: Int) -> Bool {
        if open < 0 { return false }
        if i == n { return open == 0 }
        if let m = memo[i][open] { return m }
        let r: Bool
        switch c[i] {
        case "(": r = ok(i + 1, open + 1)
        case ")": r = ok(i + 1, open - 1)
        default:
            r = ok(i + 1, open + 1) || ok(i + 1, open - 1)
                || ok(i + 1, open)
        }
        memo[i][open] = r
        return r
    }
    return ok(0, 0)
}
```

<p class="dsa-note">Correct, but the greedy range does the same work in O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Two stacks of indices" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> match each ")" with an open "(" if possible, else with a star. Afterwards each leftover "(" needs a star after it to act as ")".</p>

<ol><li>Push indices of "(" and "*" separately.</li><li>")": pop "(", else pop "*", else false.</li><li>Pair leftover "(" with later stars, from the top.</li></ol>

```swift
func checkValidString(_ s: String) -> Bool {
    var open: [Int] = [], star: [Int] = []
    for (i, ch) in s.enumerated() {
        if ch == "(" { open.append(i) }
        else if ch == "*" { star.append(i) }
        else if !open.isEmpty { open.removeLast() }
        else if !star.isEmpty { star.removeLast() }
        else { return false }
    }
    while let o = open.popLast() {  // needs a later "*"
        guard let st = star.popLast(), st > o else { return false }
    }
    return true
}
```

<p class="dsa-note">Positions matter: a star before a "(" can't close it.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Range of open counts" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> lo = fewest brackets that could be open, hi = most. "(" raises both; ")" lowers both; "*" lowers lo and raises hi. hi &lt; 0 means too many ")" whatever you choose. lo can't go below 0.</p>

<ol><li>Update lo, hi per character.</li><li>hi &lt; 0 → false.</li><li>lo = max(lo, 0).</li><li>Valid iff lo == 0 at the end.</li></ol>

```swift
func checkValidString(_ s: String) -> Bool {
    var lo = 0, hi = 0  // range of possible open counts
    for ch in s {
        switch ch {
        case "(": lo += 1; hi += 1
        case ")": lo -= 1; hi -= 1
        default: lo -= 1; hi += 1  // "*"
        }
        if hi < 0 { return false }  // too many ")"
        lo = max(lo, 0)
    }
    return lo == 0
}
```

<p class="dsa-note">Every count between lo and hi is reachable, so tracking the two ends is enough.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"(*))"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Char</th><th>lo</th><th>hi</th></tr></thead><tbody><tr><td>(</td><td>1</td><td>1</td></tr><tr><td>*</td><td>0</td><td>2</td></tr><tr><td>)</td><td>0 (from −1)</td><td>1</td></tr><tr class="hit"><td>)</td><td>0</td><td>0 → lo == 0, true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(n²)</td><td>O(n²)</td><td>Explores choices</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Two stacks</td><td>O(n)</td><td>O(n)</td><td>Positional matching</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>lo / hi range</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Wildcards in a bracket string → track the <b>[lo, hi] range</b> of open counts.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Only stars · star before "(" · leading ")".</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/valid-parentheses/">#20 Valid Parentheses</a> · <a href="/notes/dsa/stacks/minimum-add-to-make-parentheses-valid/">#921 Minimum Add to Make Parentheses Valid</a> · #2116 Check if a Parentheses String Can Be Valid</p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo, hi; star: lo −= 1, hi += 1; hi &lt; 0 → false; lo = max(lo, 0); answer lo == 0.</p></div></div>
