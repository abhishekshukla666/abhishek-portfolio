---
{
 "title": "Last Stone Weight",
 "lc": 1046,
 "difficulty": "Easy",
 "tags": [
  "Max-heap",
  "Simulation"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Top k elements",
 "weight": 1,
 "technique": "Smash the two heaviest, push back the difference",
 "description": "Each turn, smash the two heaviest stones x ≤ y. Equal stones both vanish; otherwise one stone of weight y − x remains. Return the last stone's weight, or 0",
 "problem": [
  "Each turn, smash the two heaviest stones x ≤ y. Equal stones both vanish; otherwise one stone of weight y − x remains. Return the last stone's weight, or 0 if none is left.",
  "Like a knockout where the two strongest always meet next: every round needs the current maximum, and a new value appears after it. That is exactly what a max-heap serves."
 ],
 "constraints": [
  "1 ≤ stones.length ≤ 30; 1 ≤ stones[i] ≤ 1000."
 ],
 "example": "[2, 7, 4, 1, 8, 1] → 1\n[1] → 1\n[3, 3] → 0",
 "exampleNote": "8 & 7 → 1, 4 & 2 → 2, 2 & 1 → 1, 1 & 1 → gone; 1 is left.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": null,
 "next": {
  "title": "Kth Largest Element in a Stream",
  "url": "/notes/dsa/heaps-and-priority-queues/kth-largest-element-in-a-stream/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort every round" time="O(n² log n)" space="O(n)" >}}
<p><b>Idea.</b> sort, take the two at the end, put the difference back, repeat.</p>

<ol><li>Sort ascending; pop y, then x.</li><li>y &gt; x → append y − x.</li><li>Repeat while 2+ stones remain.</li></ol>

```swift
func lastStoneWeight(_ stones: [Int]) -> Int {
    var s = stones
    while s.count > 1 {
        s.sort()
        let y = s.removeLast(), x = s.removeLast()
        if y > x { s.append(y - x) }
    }
    return s.first ?? 0
}
```

<p class="dsa-note">Re-sorts almost the same array every round.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Max-heap (and the Heap struct used in this topic)" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> a max-heap gives the heaviest stone in O(log n) and takes the leftover back in O(log n).</p>

<ol><li>Push every stone.</li><li>While 2+: pop y, pop x; push y − x if positive.</li><li>Return the top, or 0.</li></ol>

```swift
func lastStoneWeight(_ stones: [Int]) -> Int {
    var h = Heap<Int>(by: >)  // max-heap
    for s in stones { h.push(s) }
    while h.count > 1 {
        let y = h.pop()!, x = h.pop()!
        if y > x { h.push(y - x) }
    }
    return h.top ?? 0
}

struct Heap<T> {
    private var a: [T] = []
    private let above: (T, T) -> Bool  // true: lhs nearer the top
    init(by above: @escaping (T, T) -> Bool) {
        self.above = above
    }
    var count: Int { a.count }
    var isEmpty: Bool { a.isEmpty }
    var top: T? { a.first }

    mutating func push(_ x: T) {
        a.append(x)
        var i = a.count - 1
        while i > 0, above(a[i], a[(i - 1) / 2]) {  // sift up
            a.swapAt(i, (i - 1) / 2)
            i = (i - 1) / 2
        }
    }

    @discardableResult
    mutating func pop() -> T? {
        guard !a.isEmpty else { return nil }
        a.swapAt(0, a.count - 1)
        let top = a.removeLast()
        var i = 0
        while true {  // sift down
            let l = 2 * i + 1, r = l + 1
            var m = i
            if l < a.count, above(a[l], a[m]) { m = l }
            if r < a.count, above(a[r], a[m]) { m = r }
            if m == i { return top }
            a.swapAt(i, m)
            i = m
        }
    }
}
```

<p class="dsa-note">Swift has no heap, so the struct below is used throughout this topic.</p><p class="dsa-why"><b>Swift note:</b> the closure decides who sits on top: <code>Heap&lt;Int&gt;(by: &gt;)</code> is a max-heap, <code>(by: &lt;)</code> a min-heap, and <code>Heap&lt;(Int, Int)&gt; { $0.0 &lt; $1.0 }</code> orders tuples by one field. Children of i are 2i + 1 and 2i + 2; push sifts up, pop moves the last item to the root and sifts down. The swift-collections package also has a <code>Heap</code>, but it needs Comparable elements and isn't available on LeetCode.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[2, 7, 4, 1, 8, 1] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Heap (largest first)</th><th>Smash</th><th>Push back</th></tr></thead><tbody><tr><td>8 7 4 2 1 1</td><td>8 and 7</td><td>1</td></tr><tr><td>4 2 1 1 1</td><td>4 and 2</td><td>2</td></tr><tr><td>2 1 1 1</td><td>2 and 1</td><td>1</td></tr><tr><td>1 1 1</td><td>1 and 1</td><td>nothing</td></tr><tr class="hit"><td>1</td><td></td><td>answer 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort each round</td><td>O(n² log n)</td><td>O(n)</td><td>Fine for n ≤ 30</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Max-heap</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Keep taking the largest (or smallest) while new values keep arriving → <b>heap</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One stone · equal stones vanish · everything cancels → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/minimum-cost-to-connect-sticks/">#1167 Minimum Cost to Connect Sticks</a> · <a href="/notes/dsa/heaps-and-priority-queues/kth-largest-element-in-a-stream/">#703 Kth Largest Element in a Stream</a> · <a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element in an Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>max-heap; while ≥ 2: y = pop, x = pop, push y − x if &gt; 0; return top ?? 0.</p></div></div>
