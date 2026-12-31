---
{
 "title": "Implement Stack using Queues",
 "lc": 225,
 "difficulty": "Easy",
 "tags": [
  "Design",
  "Queue",
  "Rotation"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Stack design",
 "weight": 19,
 "technique": "Rotate the new value to the front",
 "description": "Build a LIFO stack (push, pop, top, empty) using only queue operations: add to back, peek / remove from front, size, isEmpty.",
 "problem": [
  "Build a LIFO stack (push, pop, top, empty) using only queue operations: add to back, peek / remove from front, size, isEmpty.",
  "Swift has no built-in queue, so the code uses an Array restricted to queue operations: append, removeFirst, first."
 ],
 "constraints": [
  "Up to 100 calls.",
  "Follow-up: use only one queue."
 ],
 "example": "push(1), push(2)\ntop() → 2\npop() → 2\nempty() → false",
 "exampleNote": "<code>removeFirst()</code> on an Array is O(n); a real queue would make it O(1).",
 "approachCount": 2,
 "best": {
  "time": "O(n) push, O(1) pop",
  "space": "O(n)"
 },
 "prev": {
  "title": "Implement Queue using Stacks",
  "url": "/notes/dsa/stacks/implement-queue-using-stacks/"
 },
 "next": {
  "title": "Min Stack",
  "url": "/notes/dsa/stacks/min-stack/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Two queues: move all but the last" time="O(n) pop" space="O(n)" >}}
<p><b>Idea.</b> push to q1. To pop, move everything except the last value to q2, take that last value, then swap the queues.</p>

<ol><li>push → q1.</li><li>pop → move q1.count − 1 values to q2; remove the last; swap.</li><li>top → pop and push it back.</li></ol>

```swift
class MyStack {
    private var q1: [Int] = [], q2: [Int] = []  // queues only

    func push(_ x: Int) { q1.append(x) }
    func pop() -> Int {
        while q1.count > 1 { q2.append(q1.removeFirst()) }
        let x = q1.removeFirst()
        (q1, q2) = (q2, [])
        return x
    }
    func top() -> Int { let x = pop(); push(x); return x }
    func empty() -> Bool { q1.isEmpty }
}
```

<p class="dsa-note">Every pop and top moves the whole stack.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One queue: rotate after each push" time="O(n) push, O(1) pop" space="O(n)" >}}
<p><b>Idea.</b> after appending x, move the count − 1 older values from the front to the back. Now x is at the front, so the queue's front is always the stack's top.</p>

<ol><li>append x.</li><li>Repeat count − 1 times: append(removeFirst()).</li><li>pop / top use the front.</li></ol>

```swift
class MyStack {
    private var q: [Int] = []  // used only as a queue

    func push(_ x: Int) {
        q.append(x)
        for _ in 0..<(q.count - 1) {  // rotate x to the front
            q.append(q.removeFirst())
        }
    }
    func pop() -> Int { q.removeFirst() }
    func top() -> Int { q.first! }
    func empty() -> Bool { q.isEmpty }
}
```

<p class="dsa-note">Pushes are expensive, reads are cheap; meets the one-queue follow-up.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">push 1, push 2, push 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>After append</th><th>After rotating</th></tr></thead><tbody><tr><td>push 1</td><td>1</td><td>1</td></tr><tr><td>push 2</td><td>1 2</td><td>2 1</td></tr><tr class="hit"><td>push 3</td><td>2 1 3</td><td>3 2 1 → front is the top ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Two queues</td><td>O(n) pop</td><td>O(n)</td><td>Cheap pushes</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One queue + rotate</td><td>O(n) push</td><td>O(n)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>LIFO from a FIFO → <b>rotate</b> so the newest value is at the front.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single element · top then pop · many pushes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/implement-queue-using-stacks/">#232 Implement Queue using Stacks</a> · <a href="/notes/dsa/queues/design-circular-queue/">#622 Design Circular Queue</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>push: append, then move count − 1 values from front to back; front = top.</p></div></div>
