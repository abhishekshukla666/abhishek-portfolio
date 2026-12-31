---
{
 "title": "Design Circular Queue",
 "lc": 622,
 "difficulty": "Medium",
 "tags": [
  "Design",
  "Ring buffer"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Queue simulation and design",
 "weight": 7,
 "technique": "head + count, indices mod k",
 "description": "Implement a fixed-capacity queue: enQueue, deQueue (both return success), Front, Rear (−1 if empty), isEmpty, isFull.",
 "problem": [
  "Implement a fixed-capacity queue: enQueue, deQueue (both return success), Front, Rear (−1 if empty), isEmpty, isFull.",
  "A ring buffer: the slots are reused in a circle, so neither end ever has to shift."
 ],
 "constraints": [
  "1 ≤ k ≤ 1000; up to 3000 calls."
 ],
 "example": "k = 3\nenQueue 1, 2, 3 → true ×3\nenQueue 4 → false\nRear → 3; isFull → true\ndeQueue → true; enQueue 4\nRear → 4",
 "exampleNote": "After the deQueue, value 4 reuses the freed slot.",
 "approachCount": 2,
 "best": {
  "time": "O(1)",
  "space": "O(k)"
 },
 "prev": {
  "title": "First Unique Number",
  "url": "/notes/dsa/queues/first-unique-number/"
 },
 "next": {
  "title": "Design Circular Deque",
  "url": "/notes/dsa/queues/design-circular-deque/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Array with removeFirst" time="O(k) deQueue" space="O(k)" >}}
<p><b>Idea.</b> append at the back, removeFirst at the front, refuse when count == k.</p>

<ol><li>Bounds check by count.</li></ol>

```swift
class MyCircularQueue {
    private var a: [Int] = []
    private let k: Int
    init(_ k: Int) { self.k = k }
    func enQueue(_ value: Int) -> Bool {
        guard a.count < k else { return false }
        a.append(value); return true
    }
    func deQueue() -> Bool {
        guard !a.isEmpty else { return false }
        a.removeFirst(); return true
    }
    func Front() -> Int { a.first ?? -1 }
    func Rear() -> Int { a.last ?? -1 }
    func isEmpty() -> Bool { a.isEmpty }
    func isFull() -> Bool { a.count == k }
}
```

<p class="dsa-note">Shifts the whole array on every deQueue.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Ring buffer: head and count" time="O(1)" space="O(k)" >}}
<p><b>Idea.</b> head is the front's slot; the back is (head + count − 1) % k. enQueue writes at (head + count) % k; deQueue just moves head forward.</p>

<ol><li>enQueue: buf[(head + count) % k] = v; count += 1.</li><li>deQueue: head = (head + 1) % k; count −= 1.</li><li>Full / empty from count.</li></ol>

```swift
class MyCircularQueue {
    private var buf: [Int], head = 0, count = 0
    init(_ k: Int) { buf = [Int](repeating: 0, count: k) }
    func enQueue(_ value: Int) -> Bool {
        guard !isFull() else { return false }
        buf[(head + count) % buf.count] = value
        count += 1
        return true
    }
    func deQueue() -> Bool {
        guard !isEmpty() else { return false }
        head = (head + 1) % buf.count
        count -= 1
        return true
    }
    func Front() -> Int { isEmpty() ? -1 : buf[head] }
    func Rear() -> Int {
        isEmpty() ? -1 : buf[(head + count - 1) % buf.count]
    }
    func isEmpty() -> Bool { count == 0 }
    func isFull() -> Bool { count == buf.count }
}
```

<p class="dsa-note">Keeping count (rather than a tail index) avoids the full-vs-empty ambiguity.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">k = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>buf</th><th>head</th><th>count</th></tr></thead><tbody><tr><td>enQueue 1, 2, 3</td><td>1 2 3</td><td>0</td><td>3</td></tr><tr><td>enQueue 4</td><td>full → false</td><td>0</td><td>3</td></tr><tr><td>deQueue</td><td>1 2 3 (1 is stale)</td><td>1</td><td>2</td></tr><tr class="hit"><td>enQueue 4</td><td>4 2 3</td><td>1</td><td>3 → Rear = buf[0] = 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>removeFirst</td><td>O(k) deQueue</td><td>O(k)</td><td>Not circular</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Ring buffer</td><td>O(1)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fixed-capacity FIFO → <b>ring buffer</b> with head + count and % capacity.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 · Front / Rear on empty · fill, empty, fill again.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/design-circular-deque/">#641 Design Circular Deque</a> · <a href="/notes/dsa/queues/moving-average-from-data-stream/">#346 Moving Average from Data Stream</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>write at (head + count) % k; pop moves head; rear at (head + count − 1) % k.</p></div></div>
