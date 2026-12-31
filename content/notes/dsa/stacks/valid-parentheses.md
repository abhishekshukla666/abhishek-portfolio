---
{
 "title": "Valid Parentheses",
 "lc": 20,
 "difficulty": "Easy",
 "tags": [
  "Stack",
  "Matching"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Matching and nesting",
 "weight": 1,
 "technique": "Push openers, match closers",
 "description": "Given a string of ()[]{}, return whether every bracket is closed by the right type in the right order.",
 "problem": [
  "Given a string of <code>()[]{}</code>, return whether every bracket is closed by the right type in the right order.",
  "The most recent unclosed bracket must close first: last in, first out, which is exactly a stack."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴."
 ],
 "example": "\"()[]{}\"  → true\n\"(]\"      → false\n\"([)]\"    → false\n\"{[]}\"    → true",
 "exampleNote": "\"([)]\" has the right counts but the wrong order.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": null,
 "next": {
  "title": "Maximum Nesting Depth of the Parentheses",
  "url": "/notes/dsa/stacks/maximum-nesting-depth-of-the-parentheses/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Delete matched pairs until nothing changes" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> a valid string always has an adjacent pair like "()" somewhere. Delete those repeatedly; valid strings vanish.</p>

<ol><li>Remove every "()", "[]", "{}".</li><li>No change → valid iff empty.</li></ol>

```swift
func isValid(_ s: String) -> Bool {
    var s = s
    while true {  // needs Foundation (LeetCode imports it)
        let t = s.replacingOccurrences(of: "()", with: "")
                 .replacingOccurrences(of: "[]", with: "")
                 .replacingOccurrences(of: "{}", with: "")
        if t == s { return s.isEmpty }
        s = t
    }
}
```

<p class="dsa-note">Each round is O(n), and there can be n / 2 rounds.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack of open brackets" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> push every opener. A closer must match the opener on top; pop it. At the end nothing may be left open.</p>

<ol><li>Closer → pop; it must be the matching opener.</li><li>Opener → push.</li><li>Return stack.isEmpty.</li></ol>

```swift
func isValid(_ s: String) -> Bool {
    let pair: [Character: Character] = [")": "(", "]": "[",
                                        "}": "{"]
    var stack: [Character] = []
    for ch in s {
        if let open = pair[ch] {  // a closer
            guard stack.popLast() == open else { return false }
        } else {
            stack.append(ch)
        }
    }
    return stack.isEmpty
}
```

<p class="dsa-note"><code>popLast()</code> returns nil on an empty stack, so a stray closer fails naturally.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"{[]}"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Char</th><th>Action</th><th>Stack</th></tr></thead><tbody><tr><td>{</td><td>push</td><td>{</td></tr><tr><td>[</td><td>push</td><td>{ [</td></tr><tr><td>]</td><td>pop [ ✓</td><td>{</td></tr><tr class="hit"><td>}</td><td>pop { ✓</td><td>empty → true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Delete pairs</td><td>O(n²)</td><td>O(n)</td><td>Quick idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Nested opening / closing tokens → <b>stack</b>: push opens, pop on close.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Starts with a closer · ends with an opener · odd length.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/generate-parentheses/">#22 Generate Parentheses</a> · <a href="/notes/dsa/stacks/longest-valid-parentheses/">#32 Longest Valid Parentheses</a> · <a href="/notes/dsa/stacks/minimum-remove-to-make-valid-parentheses/">#1249 Minimum Remove to Make Valid Parentheses</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Push openers; a closer must pop its match; valid iff the stack ends empty.</p></div></div>
