---
{
 "title": "Min Stack",
 "lc": 155,
 "difficulty": "Medium",
 "tags": [
  "Design",
  "Auxiliary stack"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Stack design",
 "weight": 20,
 "technique": "Remember the min at each height",
 "description": "Design a stack with push, pop, top and getMin, all in O(1).",
 "problem": [
  "Design a stack with push, pop, top and getMin, all in O(1).",
  "The minimum only changes when something is pushed or popped, so record the minimum alongside each level of the stack."
 ],
 "constraints": [
  "−2³¹ ≤ val ≤ 2³¹ − 1; up to 3 · 10⁴ calls.",
  "pop / top / getMin only on a non-empty stack."
 ],
 "example": "push(-2), push(0), push(-3)\ngetMin() → -3\npop()\ntop()    → 0\ngetMin() → -2",
 "exampleNote": "After popping −3, the min goes back to −2.",
 "approachCount": 3,
 "best": {
  "time": "O(1)",
  "space": "O(n) worst"
 },
 "prev": {
  "title": "Implement Stack using Queues",
  "url": "/notes/dsa/stacks/implement-stack-using-queues/"
 },
 "next": {
  "title": "Next Greater Element I",
  "url": "/notes/dsa/stacks/next-greater-element-i/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan for the min" time="O(n) getMin" space="O(n)" >}}
<p><b>Idea.</b> a plain stack; getMin looks at every element.</p>

<ol><li>getMin → stack.min().</li></ol>

```swift
class MinStack {
    private var stack: [Int] = []
    func push(_ val: Int) { stack.append(val) }
    func pop() { stack.removeLast() }
    func top() -> Int { stack.last! }
    func getMin() -> Int { stack.min()! }
}
```

<p class="dsa-note">Fails the O(1) requirement.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Store (value, min so far) pairs" time="O(1)" space="O(n)" >}}
<p><b>Idea.</b> each entry remembers the minimum of itself and everything below it.</p>

<ol><li>push → (val, min(val, top.min)).</li><li>getMin → top.min.</li></ol>

```swift
class MinStack {
    private var stack: [(val: Int, min: Int)] = []
    func push(_ val: Int) {
        stack.append((val, min(val, stack.last?.min ?? val)))
    }
    func pop() { stack.removeLast() }
    func top() -> Int { stack.last!.val }
    func getMin() -> Int { stack.last!.min }
}
```

<p class="dsa-note">Simple and always correct; stores a min for every element.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Second stack holding only new minimums" time="O(1)" space="O(n) worst" >}}
<p><b>Idea.</b> mins holds the history of minimums. Push onto it only when val ≤ the current min; pop from it only when the popped value equals its top.</p>

<ol><li>push: val ≤ mins.last → also push to mins.</li><li>pop: removed == mins.last → pop mins.</li><li>getMin → mins.last.</li></ol>

```swift
class MinStack {
    private var stack: [Int] = [], mins: [Int] = []
    func push(_ val: Int) {
        stack.append(val)
        if val <= mins.last ?? Int.max { mins.append(val) }
    }
    func pop() {
        if stack.removeLast() == mins.last { mins.removeLast() }
    }
    func top() -> Int { stack.last! }
    func getMin() -> Int { mins.last! }
}
```

<p class="dsa-note"><code>≤</code> (not &lt;) keeps duplicates of the minimum safe.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>stack</th><th>mins</th><th>Returns</th></tr></thead><tbody><tr><td>push −2, 0, −3</td><td>−2 0 −3</td><td>−2 −3</td><td></td></tr><tr><td>getMin</td><td></td><td></td><td>−3</td></tr><tr><td>pop</td><td>−2 0</td><td>−2</td><td></td></tr><tr class="hit"><td>top, getMin</td><td></td><td></td><td>0, −2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan</td><td>O(n) getMin</td><td>O(n)</td><td>Not O(1)</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Pairs</td><td>O(1)</td><td>O(n)</td><td>Simplest O(1)</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Min stack</td><td>O(1)</td><td>O(n) worst</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A stack that also answers an aggregate (min, max) in O(1) → <b>store the aggregate per level</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicate minimums · Int.min / Int.max values · pop back to a single element.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/max-stack/">#716 Max Stack</a> · <a href="/notes/dsa/stacks/implement-queue-using-stacks/">#232 Implement Queue using Stacks</a> · <a href="/notes/dsa/stacks/online-stock-span/">#901 Online Stock Span</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>mins gets val when val ≤ mins.last; pop mins when the popped value equals mins.last.</p></div></div>
