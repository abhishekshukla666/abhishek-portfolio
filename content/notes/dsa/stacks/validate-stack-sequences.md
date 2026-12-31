---
{
 "title": "Validate Stack Sequences",
 "lc": 946,
 "difficulty": "Medium",
 "tags": [
  "Stack",
  "Simulation",
  "Greedy"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Cancellation and simulation",
 "weight": 12,
 "technique": "Pop whenever the top is next",
 "description": "pushed and popped are permutations of the same distinct values. Return whether they could be the push and pop order of one stack, starting empty.",
 "problem": [
  "pushed and popped are permutations of the same distinct values. Return whether they could be the push and pop order of one stack, starting empty.",
  "Just run it: push in order, and pop greedily whenever the top is the next value that must be popped."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; values distinct."
 ],
 "example": "pushed [1,2,3,4,5]\npopped [4,5,3,2,1] → true\npopped [4,3,5,1,2] → false",
 "exampleNote": "In the second, 1 can't be popped while 2 is above it.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra*"
 },
 "prev": {
  "title": "Simplify Path",
  "url": "/notes/dsa/stacks/simplify-path/"
 },
 "next": {
  "title": "Exclusive Time of Functions",
  "url": "/notes/dsa/stacks/exclusive-time-of-functions/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Simulate with a stack" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> after each push, pop as long as the top equals popped[j]. Popping early is always safe: waiting can only bury the value.</p>

<ol><li>Push x.</li><li>While top == popped[j]: pop, j += 1.</li><li>Valid iff the stack is empty.</li></ol>

```swift
func validateStackSequences(_ pushed: [Int],
                            _ popped: [Int]) -> Bool {
    var stack: [Int] = [], j = 0
    for x in pushed {
        stack.append(x)
        while let top = stack.last, top == popped[j] {
            stack.removeLast(); j += 1
        }
    }
    return stack.isEmpty
}
```

<p class="dsa-note">Each value is pushed and popped once.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Reuse an array as the stack" time="O(n)" space="O(1) extra*" >}}
<p><b>Idea.</b> the stack is never bigger than the number of pushes so far, so the front of the pushed array can hold it, with size as the top pointer.</p>

<ol><li>a[size] = x; size += 1.</li><li>While a[size − 1] == popped[j]: size −= 1, j += 1.</li></ol>

```swift
func validateStackSequences(_ pushed: [Int],
                            _ popped: [Int]) -> Bool {
    var a = pushed, size = 0, j = 0  // a[0..<size] = stack
    for x in pushed {
        a[size] = x; size += 1
        while size > 0 && a[size - 1] == popped[j] {
            size -= 1; j += 1
        }
    }
    return size == 0
}
```

<p class="dsa-note">*In Swift the parameter is immutable, so <code>var a = pushed</code> copies it; the trick only saves memory in languages that let you overwrite the input.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">pushed <code>[1,2,3,4,5]</code>, popped <code>[4,3,5,1,2]</code> · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Push</th><th>Pops</th><th>Stack</th></tr></thead><tbody><tr><td>1, 2, 3, 4</td><td>4, 3</td><td>1 2</td></tr><tr><td>5</td><td>5</td><td>1 2</td></tr><tr class="hit"><td>end</td><td>top 2 ≠ 1</td><td>not empty → false ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>In-place array</td><td>O(n)</td><td>O(1)*</td><td>Mutable input</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Could this order come from a stack?" → <b>simulate</b>, popping greedily.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Pop order = reverse of push · pop right after each push · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1441 Build an Array With Stack Operations · <a href="/notes/dsa/stacks/valid-parentheses/">#20 Valid Parentheses</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Push each x; while top == popped[j] pop and j += 1; valid iff empty.</p></div></div>
