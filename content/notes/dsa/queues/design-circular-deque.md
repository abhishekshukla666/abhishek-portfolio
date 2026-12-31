---
{
 "title": "Design Circular Deque",
 "lc": 641,
 "difficulty": "Medium",
 "tags": [
  "Design",
  "Ring buffer",
  "Deque"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Queue simulation and design",
 "weight": 8,
 "technique": "Front moves head back, rear grows count",
 "description": "Implement a fixed-capacity double-ended queue: insertFront, insertLast, deleteFront, deleteLast, getFront, getRear, isEmpty, isFull.",
 "problem": [
  "Implement a fixed-capacity double-ended queue: insertFront, insertLast, deleteFront, deleteLast, getFront, getRear, isEmpty, isFull.",
  "The circular queue, plus operations at the other ends: inserting at the front moves head one step back around the ring."
 ],
 "constraints": [
  "1 ≤ k ≤ 1000; up to 2000 calls."
 ],
 "example": "k = 3\ninsertLast 1, 2 → true\ninsertFront 3 → true\ninsertFront 4 → false\ngetRear → 2; deleteLast\ninsertFront 4; getFront → 4",
 "exampleNote": "Front: 4 3 1 after the last insert.",
 "approachCount": 2,
 "best": {
  "time": "O(1)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Design Circular Queue",
  "url": "/notes/dsa/queues/design-circular-queue/"
 },
 "next": {
  "title": "Number of People Aware of a Secret",
  "url": "/notes/dsa/queues/number-of-people-aware-of-a-secret/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Array with insert(at: 0)" time="O(k) at the front" space="O(k)" >}}
<p><b>Idea.</b> an Array handles both ends, but front operations shift every element.</p>

<ol><li>insertFront → insert(at: 0); deleteFront → removeFirst.</li></ol>

```swift
class MyCircularDeque {
    private var a: [Int] = []
    private let k: Int
    init(_ k: Int) { self.k = k }
    func insertFront(_ value: Int) -> Bool {
        guard a.count < k else { return false }
        a.insert(value, at: 0); return true
    }
    func insertLast(_ value: Int) -> Bool {
        guard a.count < k else { return false }
        a.append(value); return true
    }
    func deleteFront() -> Bool {
        guard !a.isEmpty else { return false }
        a.removeFirst(); return true
    }
    func deleteLast() -> Bool {
        guard !a.isEmpty else { return false }
        a.removeLast(); return true
    }
    func getFront() -> Int { a.first ?? -1 }
    func getRear() -> Int { a.last ?? -1 }
    func isEmpty() -> Bool { a.isEmpty }
    func isFull() -> Bool { a.count == k }
}
```

<p class="dsa-note">Correct; front operations are linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Ring buffer with head and count" time="O(1)" space="O(k)" >}}
<p><b>Idea.</b> the same ring as #622. insertFront: head = (head − 1 + k) % k, write there. deleteLast: just count −= 1.</p>

<ol><li>Front ops move head (back or forward).</li><li>Rear ops change count only.</li><li>Rear slot = (head + count − 1) % k.</li></ol>

```swift
class MyCircularDeque {
    private var buf: [Int], head = 0, count = 0
    init(_ k: Int) { buf = [Int](repeating: 0, count: k) }
    private var k: Int { buf.count }
    func insertFront(_ value: Int) -> Bool {
        guard !isFull() else { return false }
        head = (head - 1 + k) % k  // step back around the ring
        buf[head] = value; count += 1
        return true
    }
    func insertLast(_ value: Int) -> Bool {
        guard !isFull() else { return false }
        buf[(head + count) % k] = value; count += 1
        return true
    }
    func deleteFront() -> Bool {
        guard !isEmpty() else { return false }
        head = (head + 1) % k; count -= 1
        return true
    }
    func deleteLast() -> Bool {
        guard !isEmpty() else { return false }
        count -= 1
        return true
    }
    func getFront() -> Int { isEmpty() ? -1 : buf[head] }
    func getRear() -> Int {
        isEmpty() ? -1 : buf[(head + count - 1) % k]
    }
    func isEmpty() -> Bool { count == 0 }
    func isFull() -> Bool { count == k }
}
```

<p class="dsa-note">Adding k before % keeps the index non-negative (Swift's % keeps the sign).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">k = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>buf</th><th>head</th><th>count</th></tr></thead><tbody><tr><td>insertLast 1, 2</td><td>1 2 _</td><td>0</td><td>2</td></tr><tr><td>insertFront 3</td><td>1 2 3</td><td>2</td><td>3</td></tr><tr><td>deleteLast</td><td>(2 dropped)</td><td>2</td><td>2</td></tr><tr class="hit"><td>insertFront 4</td><td>1 4 3</td><td>1</td><td>3 → front 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array</td><td>O(k) front</td><td>O(k)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Ring buffer</td><td>O(1)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fixed-capacity deque → ring buffer; <b>front insert = head − 1 (mod k)</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 · wrap-around at index 0 · mixed end operations.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/design-circular-queue/">#622 Design Circular Queue</a> · #1670 Design Front Middle Back Queue · <a href="/notes/dsa/queues/sliding-window-maximum/">#239 Sliding Window Maximum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>insertFront: head = (head − 1 + k) % k; insertLast at (head + count) % k; deleteLast: count −= 1.</p></div></div>
