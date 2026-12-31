---
{
 "title": "Maximum Nesting Depth of the Parentheses",
 "lc": 1614,
 "difficulty": "Easy",
 "tags": [
  "Counter",
  "Stack"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Matching and nesting",
 "weight": 2,
 "technique": "Depth = open brackets right now",
 "description": "Given a valid expression with digits, operators and parentheses, return the deepest nesting level.",
 "problem": [
  "Given a valid expression with digits, operators and parentheses, return the deepest nesting level.",
  "Only one kind of bracket, so the stack only ever holds \"(\": its size is all you need, and a counter stores that."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; the string is valid."
 ],
 "example": "\"(1+(2*3)+((8)/4))+1\" → 3\n\"(1)+((2))+(((3)))\"   → 3\n\"()(())((()()))\"      → 3",
 "exampleNote": "The 8 sits inside three brackets.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Valid Parentheses",
  "url": "/notes/dsa/stacks/valid-parentheses/"
 },
 "next": {
  "title": "Minimum Add to Make Parentheses Valid",
  "url": "/notes/dsa/stacks/minimum-add-to-make-parentheses-valid/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Stack, record its height" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> push on "(", pop on ")"; the tallest the stack ever gets is the depth.</p>

<ol><li>Push / pop.</li><li>best = max(best, stack.count).</li></ol>

```swift
func maxDepth(_ s: String) -> Int {
    var stack: [Character] = [], best = 0
    for ch in s {
        if ch == "(" {
            stack.append(ch)
            best = max(best, stack.count)
        } else if ch == ")" {
            stack.removeLast()
        }
    }
    return best
}
```

<p class="dsa-note">Stores characters it never looks at.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Depth counter" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> replace the stack with its size: +1 on "(", −1 on ")".</p>

<ol><li>"(" → depth += 1; best = max(best, depth).</li><li>")" → depth −= 1.</li></ol>

```swift
func maxDepth(_ s: String) -> Int {
    var depth = 0, best = 0
    for ch in s {
        if ch == "(" { depth += 1; best = max(best, depth) }
        else if ch == ")" { depth -= 1 }
    }
    return best
}
```

<p class="dsa-note">Works whenever only one bracket type matters.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"(1+(2*3)+((8)/4))"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>At</th><th>depth</th><th>best</th></tr></thead><tbody><tr><td>first (</td><td>1</td><td>1</td></tr><tr><td>( before 2</td><td>2</td><td>2</td></tr><tr><td>) after 3</td><td>1</td><td>2</td></tr><tr><td>( (</td><td>2, 3</td><td>3</td></tr><tr class="hit"><td>the rest</td><td>down to 0</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Same idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Counter</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>One bracket type → a <b>counter</b> is a stack you only need the size of.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No parentheses (0) · only digits · deepest at the end.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/valid-parentheses/">#20 Valid Parentheses</a> · #1111 Maximum Nesting Depth of Two Valid Parentheses Strings</p></div><div class="tk hue-green"><span class="num">In one line</span><p>depth += 1 on "(" (update best), −= 1 on ")".</p></div></div>
