---
{
 "title": "Max Stack",
 "lc": 716,
 "difficulty": "Hard",
 "tags": [
  "Stack",
  "Heap",
  "Lazy deletion",
  "Premium"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Frequency structures",
 "weight": 12,
 "technique": "Same items in a stack and a max-heap; delete lazily by id",
 "description": "A stack with push, pop, top, peekMax and popMax. popMax removes the maximum, and if several are maximal, the one closest to the top. top is O(1); the rest ",
 "problem": [
  "A stack with push, pop, top, peekMax and popMax. popMax removes the maximum, and if several are maximal, the one closest to the top. top is O(1); the rest should be O(log n).",
  "Keep every item twice: in a stack (for top and pop) and in a max-heap (for peekMax and popMax), tagged with a unique id. Removing from one side just records the id; the other side discards it when it reaches its top."
 ],
 "constraints": [
  "−10⁷ ≤ x ≤ 10⁷; up to 10⁵ calls; never called on an empty stack.",
  "LeetCode Premium problem."
 ],
 "example": "push(5); push(1); push(5)\ntop()     → 5\npopMax()  → 5\ntop()     → 1\npeekMax() → 5\npop()     → 1\ntop()     → 5",
 "exampleNote": "popMax removes the upper 5, so 1 becomes the top.",
 "approachCount": 2,
 "best": {
  "time": "O(log n) amortised",
  "space": "O(n)"
 },
 "prev": {
  "title": "Maximum Frequency Stack",
  "url": "/notes/dsa/data-structure-design/maximum-frequency-stack/"
 },
 "next": {
  "title": "All O`one Data Structure",
  "url": "/notes/dsa/data-structure-design/all-o-one-data-structure/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Stack + running max; popMax digs" time="popMax O(n), rest O(1)" space="O(n)" >}}
<p><b>Idea.</b> maxes[i] is the max of stack[0…i], like Min Stack. popMax pops into a buffer until it reaches the maximum, removes it, then pushes the buffer back.</p>

<ol><li>push: maxes.append(max(x, maxes.last)).</li><li>popMax: m = maxes.last; pop into buffer until top == m.</li><li>Pop m; re-push the buffer.</li></ol>

```swift
class MaxStack {
    private var stack: [Int] = []
    private var maxes: [Int] = []  // maxes[i] = max of stack[0...i]
    func push(_ x: Int) {
        stack.append(x); maxes.append(max(x, maxes.last ?? x))
    }
    func pop() -> Int { maxes.removeLast(); return stack.removeLast() }
    func top() -> Int { stack.last! }
    func peekMax() -> Int { maxes.last! }
    func popMax() -> Int {
        let m = maxes.last!
        var buffer: [Int] = []
        while stack.last! != m { buffer.append(pop()) }  // dig
        _ = pop()  // the top-most maximum
        while let x = buffer.popLast() { push(x) }
        return m
    }
}
```

<p class="dsa-note">Simple; popMax can touch the whole stack.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack + max-heap with lazy deletion" time="O(log n) amortised" space="O(n)" >}}
<p><b>Idea.</b> items are (value, id). The heap orders by value, then id, so the newest maximum is on top. Removing from one structure adds the id to removed; clean() discards removed ids from the top of both before every operation.</p>

<ol><li>push: same (x, id) into stack and heap.</li><li>pop / popMax: clean, remove from that side, mark id removed.</li><li>top / peekMax: clean, then read.</li></ol>

```swift
class MaxStack {
    private var stack: [(val: Int, id: Int)] = []
    private var h = Heap<(Int, Int)> { $0 > $1 }  // (val, id)
    private var removed: Set<Int> = []  // ids gone from one side
    private var nextId = 0
    func push(_ x: Int) {
        stack.append((x, nextId)); h.push((x, nextId)); nextId += 1
    }
    func pop() -> Int {
        clean()
        let t = stack.removeLast()
        removed.insert(t.id)
        return t.val
    }
    func top() -> Int { clean(); return stack.last!.val }
    func peekMax() -> Int { clean(); return h.top!.0 }
    func popMax() -> Int {
        clean()
        let (val, id) = h.pop()!
        removed.insert(id)
        return val
    }
    private func clean() {  // discard ids removed via the other side
        while let t = stack.last, removed.contains(t.id) {
            stack.removeLast(); removed.remove(t.id)
        }
        while let t = h.top, removed.contains(t.1) {
            h.pop(); removed.remove(t.1)
        }
    }
}
```

<p class="dsa-note">Each id is discarded once from the other side, then forgotten.</p><p class="dsa-why"><b>Other O(log n) design:</b> a doubly linked list for the stack plus a sorted map from value to nodes. Swift has no sorted map, so the heap with lazy deletion is the practical choice.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2 (items as value·id)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Stack</th><th>Heap top</th><th>removed</th><th>Returns</th></tr></thead><tbody><tr><td>push ×3</td><td>5·0 1·1 5·2</td><td>5·2</td><td></td><td></td></tr><tr><td>top</td><td>5·0 1·1 5·2</td><td>5·2</td><td></td><td>5</td></tr><tr><td>popMax</td><td>5·0 1·1 5·2</td><td>5·0</td><td>2</td><td>5</td></tr><tr><td>top</td><td>5·0 1·1</td><td>5·0</td><td></td><td>1 (5·2 discarded)</td></tr><tr><td>peekMax</td><td>5·0 1·1</td><td>5·0</td><td></td><td>5</td></tr><tr><td>pop</td><td>5·0</td><td>5·0</td><td>1</td><td>1</td></tr><tr class="hit"><td>top</td><td>5·0</td><td>5·0</td><td>1</td><td>5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Running max, dig</td><td>O(n) popMax</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Heap + lazy delete</td><td>O(log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Remove by two different orders (LIFO and by value) → keep both structures, tag items with ids, <b>delete lazily</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Several equal maxima (newest goes first) · popMax when the max is on top · one element.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/min-stack/">#155 Min Stack</a> · <a href="/notes/dsa/data-structure-design/maximum-frequency-stack/">#895 Maximum Frequency Stack</a> · <a href="/notes/dsa/heaps-and-priority-queues/sliding-window-median/">#480 Sliding Window Median</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>(value, id) in stack + heap; remove → mark id; clean both tops before each op.</p></div></div>
