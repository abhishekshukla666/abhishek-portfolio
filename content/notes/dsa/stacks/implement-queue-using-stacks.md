---
{
 "title": "Implement Queue using Stacks",
 "lc": 232,
 "difficulty": "Easy",
 "tags": [
  "Design",
  "Two stacks",
  "Amortised"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Stack design",
 "weight": 18,
 "technique": "inbox / outbox, refill lazily",
 "description": "Build a FIFO queue (push, pop, peek, empty) using only stack operations: push to top, peek / pop from top, size, isEmpty.",
 "problem": [
  "Build a FIFO queue (push, pop, peek, empty) using only stack operations: push to top, peek / pop from top, size, isEmpty.",
  "Pouring a stack into another reverses it, which turns last-in-first-out into first-in-first-out."
 ],
 "constraints": [
  "Up to 100 calls; pop / peek only on a non-empty queue.",
  "Follow-up: amortised O(1) per operation."
 ],
 "example": "push(1), push(2)\npeek() → 1\npop()  → 1\nempty() → false",
 "exampleNote": "Swift arrays are the stacks here: append, popLast, last.",
 "approachCount": 2,
 "best": {
  "time": "Amortised O(1)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Basic Calculator",
  "url": "/notes/dsa/stacks/basic-calculator/"
 },
 "next": {
  "title": "Implement Stack using Queues",
  "url": "/notes/dsa/stacks/implement-stack-using-queues/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Keep one stack in queue order" time="O(n) push, O(1) pop" space="O(n)" >}}
<p><b>Idea.</b> keep the front of the queue on top. To push, move everything aside, put the new value at the bottom, and move everything back.</p>

<ol><li>push: s → tmp; s.append(x); tmp → s.</li><li>pop / peek: the top of s.</li></ol>

```swift
class MyQueue {
    private var s: [Int] = [], tmp: [Int] = []  // s.last = front

    func push(_ x: Int) {
        while let y = s.popLast() { tmp.append(y) }
        s.append(x)
        while let y = tmp.popLast() { s.append(y) }
    }
    func pop() -> Int { s.removeLast() }
    func peek() -> Int { s.last! }
    func empty() -> Bool { s.isEmpty }
}
```

<p class="dsa-note">Every push moves the whole queue twice.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Inbox and outbox, refill only when empty" time="Amortised O(1)" space="O(n)" >}}
<p><b>Idea.</b> push to inbox. pop and peek read from outbox; only when outbox is empty, pour all of inbox into it, which puts the oldest value on top.</p>

<ol><li>push → inbox.</li><li>pop / peek → refill if outbox is empty, then use its top.</li><li>empty → both empty.</li></ol>

```swift
class MyQueue {
    private var inbox: [Int] = [], outbox: [Int] = []

    func push(_ x: Int) { inbox.append(x) }
    func pop() -> Int { refill(); return outbox.removeLast() }
    func peek() -> Int { refill(); return outbox.last! }
    func empty() -> Bool { inbox.isEmpty && outbox.isEmpty }

    private func refill() {  // only when outbox is empty
        guard outbox.isEmpty else { return }
        while let x = inbox.popLast() { outbox.append(x) }
    }
}
```

<p class="dsa-note">Each value is moved at most once, so n operations cost O(n) in total.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">push 1, push 2, peek, push 3, pop, pop · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>inbox</th><th>outbox</th><th>Returns</th></tr></thead><tbody><tr><td>push 1, push 2</td><td>1 2</td><td></td><td></td></tr><tr><td>peek (refill)</td><td></td><td>2 1</td><td>1</td></tr><tr><td>push 3</td><td>3</td><td>2 1</td><td></td></tr><tr><td>pop</td><td>3</td><td>2</td><td>1</td></tr><tr class="hit"><td>pop</td><td>3</td><td></td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>One ordered stack</td><td>O(n) push</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Inbox / outbox</td><td>O(1) amortised</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>FIFO from LIFO parts → <b>two stacks</b>, pour only when the output side is empty.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Interleaved push / pop · peek twice · pop to empty.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/implement-stack-using-queues/">#225 Implement Stack using Queues</a> · <a href="/notes/dsa/queues/design-circular-deque/">#641 Design Circular Deque</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>push → inbox; pop / peek: if outbox empty, pour inbox into it; use outbox's top.</p></div></div>
