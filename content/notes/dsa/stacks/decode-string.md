---
{
 "title": "Decode String",
 "lc": 394,
 "difficulty": "Medium",
 "tags": [
  "Stack",
  "Recursion",
  "Parsing"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Cancellation and simulation",
 "weight": 14,
 "technique": "Save (count, outer string) at \"[\"",
 "description": "Decode k[encoded] (encoded repeated k times), with nesting allowed. Return the decoded string.",
 "problem": [
  "Decode k[encoded] (encoded repeated k times), with nesting allowed. Return the decoded string.",
  "When you meet \"[\", you have to put the current work aside and come back to it at the matching \"]\": that's what a stack (or a recursive call) is for."
 ],
 "constraints": [
  "1 ≤ n ≤ 30; 1 ≤ k ≤ 300.",
  "Input is valid; digits only appear as counts."
 ],
 "example": "\"3[a]2[bc]\"     → \"aaabcbc\"\n\"3[a2[c]]\"      → \"accaccacc\"\n\"2[abc]3[cd]ef\" → \"abcabccdcdcdef\"",
 "exampleNote": "Counts can have several digits, like 12[x].",
 "approachCount": 2,
 "best": {
  "time": "O(output)",
  "space": "O(output)"
 },
 "prev": {
  "title": "Exclusive Time of Functions",
  "url": "/notes/dsa/stacks/exclusive-time-of-functions/"
 },
 "next": {
  "title": "Evaluate Reverse Polish Notation",
  "url": "/notes/dsa/stacks/evaluate-reverse-polish-notation/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursive descent" time="O(output)" space="O(depth)" >}}
<p><b>Idea.</b> decode() reads until "]" or the end. At "[" it calls itself for the inside and repeats the result k times.</p>

<ol><li>Digit → k = k · 10 + d.</li><li>"[" → out += decode() × k.</li><li>"]" → return out.</li><li>Letter → append.</li></ol>

```swift
func decodeString(_ s: String) -> String {
    let c = Array(s)
    var i = 0
    func decode() -> String {  // reads up to "]" or the end
        var out = "", k = 0
        while i < c.count {
            let ch = c[i]; i += 1
            if let d = ch.wholeNumberValue { k = k * 10 + d }
            else if ch == "[" {
                out += String(repeating: decode(), count: k)
                k = 0
            }
            else if ch == "]" { return out }
            else { out.append(ch) }
        }
        return out
    }
    return decode()
}
```

<p class="dsa-note">A shared index i walks the string once.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two stacks: counts and outer strings" time="O(output)" space="O(output)" >}}
<p><b>Idea.</b> at "[" push the count and the string built so far, then start fresh. At "]", the finished inside is repeated and appended to the saved outer string.</p>

<ol><li>"[" → push k and cur; reset both.</li><li>"]" → cur = outer.pop + cur × counts.pop.</li><li>Digits build k; letters extend cur.</li></ol>

```swift
func decodeString(_ s: String) -> String {
    var counts: [Int] = [], outer: [String] = []
    var cur = "", k = 0
    for ch in s {
        if let d = ch.wholeNumberValue { k = k * 10 + d }
        else if ch == "[" {
            counts.append(k); outer.append(cur)
            k = 0; cur = ""
        } else if ch == "]" {
            let times = counts.removeLast()
            cur = outer.removeLast()
                + String(repeating: cur, count: times)
        } else {
            cur.append(ch)
        }
    }
    return cur
}
```

<p class="dsa-note">The same as the recursion, with the call stack made explicit.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"3[a2[c]]"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Char</th><th>counts</th><th>outer</th><th>cur</th></tr></thead><tbody><tr><td>3 [</td><td>3</td><td>""</td><td>""</td></tr><tr><td>a</td><td>3</td><td>""</td><td>a</td></tr><tr><td>2 [</td><td>3 2</td><td>"" a</td><td>""</td></tr><tr><td>c</td><td>3 2</td><td>"" a</td><td>c</td></tr><tr><td>]</td><td>3</td><td>""</td><td>a + cc = acc</td></tr><tr class="hit"><td>]</td><td></td><td></td><td>"" + acc × 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(output)</td><td>O(depth)</td><td>Reads naturally</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two stacks</td><td>O(output)</td><td>O(output)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Nested <b>k[…]</b> or any "pause this, do the inner part, resume" → stack of saved context (or recursion).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Multi-digit counts · letters after "]" · deep nesting.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#726 Number of Atoms · <a href="/notes/dsa/stacks/basic-calculator/">#224 Basic Calculator</a> · #1190 Reverse Substrings Between Each Pair of Parentheses</p></div><div class="tk hue-green"><span class="num">In one line</span><p>"[" push (k, cur), reset; "]" cur = savedCur + cur × savedK.</p></div></div>
