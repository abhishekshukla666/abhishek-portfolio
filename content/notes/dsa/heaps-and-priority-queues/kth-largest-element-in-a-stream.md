---
{
 "title": "Kth Largest Element in a Stream",
 "lc": 703,
 "difficulty": "Easy",
 "tags": [
  "Min-heap of size k",
  "Design"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Top k elements",
 "weight": 2,
 "technique": "Keep only the k largest; the smallest of them is the answer",
 "description": "Design a class built from k and an initial array. add(val) inserts val and returns the k-th largest value seen so far.",
 "problem": [
  "Design a class built from k and an initial array. add(val) inserts val and returns the k-th largest value seen so far.",
  "Think of a top-k leaderboard: only the k best scores matter, and the k-th is the lowest score still on the board. A min-heap of size k keeps exactly that score on top."
 ],
 "constraints": [
  "1 ≤ k ≤ 10⁴; 0 ≤ nums.length ≤ 10⁴; up to 10⁴ calls to add.",
  "At least k values exist whenever add returns."
 ],
 "example": "k = 3, nums = [4, 5, 8, 2]\nadd(3)  → 4\nadd(5)  → 5\nadd(10) → 5\nadd(9)  → 8\nadd(4)  → 8",
 "exampleNote": "After add(9) the three largest are 8, 9, 10.",
 "approachCount": 2,
 "best": {
  "time": "O(log k) per add",
  "space": "O(k)"
 },
 "prev": {
  "title": "Last Stone Weight",
  "url": "/notes/dsa/heaps-and-priority-queues/last-stone-weight/"
 },
 "next": {
  "title": "Top K Frequent Elements",
  "url": "/notes/dsa/heaps-and-priority-queues/top-k-frequent-elements/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sorted array + binary-search insert" time="O(n) per add" space="O(n)" >}}
<p><b>Idea.</b> keep everything sorted; the k-th largest is at index count − k.</p>

<ol><li>Binary-search the first index with a[i] ≥ val.</li><li>Insert there (shifts elements).</li><li>Return a[count − k].</li></ol>

```swift
class KthLargest {
    private var a: [Int]  // ascending
    private let k: Int
    init(_ k: Int, _ nums: [Int]) {
        self.k = k
        a = nums.sorted()
    }
    func add(_ val: Int) -> Int {
        var lo = 0, hi = a.count  // first a[i] >= val
        while lo < hi {
            let mid = (lo + hi) / 2
            if a[mid] < val { lo = mid + 1 } else { hi = mid }
        }
        a.insert(val, at: lo)
        return a[a.count - k]
    }
}
```

<p class="dsa-note">The search is O(log n) but the insert shifts up to n elements.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Min-heap holding the k largest" time="O(log k) per add" space="O(k)" >}}
<p><b>Idea.</b> push val; if the heap has more than k items, pop the smallest. The top is now the k-th largest.</p>

<ol><li>init: run add on every number.</li><li>add: push; count &gt; k → pop.</li><li>Return top.</li></ol>

```swift
class KthLargest {
    private var h = Heap<Int>(by: <)  // k largest, min on top
    private let k: Int
    init(_ k: Int, _ nums: [Int]) {
        self.k = k
        for x in nums { _ = add(x) }
    }
    func add(_ val: Int) -> Int {
        h.push(val)
        if h.count > k { h.pop() }  // drop the smallest
        return h.top!
    }
}
```

<p class="dsa-note">Values below the k-th largest can never matter again, so they're thrown away.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">k = 3, nums = [4, 5, 8, 2] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Pushed</th><th>Popped</th><th>Heap (k largest)</th><th>Returns</th></tr></thead><tbody><tr><td>init</td><td>4 5 8 2</td><td>2</td><td>4 5 8</td><td></td></tr><tr><td>add(3)</td><td>3</td><td>3</td><td>4 5 8</td><td>4</td></tr><tr><td>add(5)</td><td>5</td><td>4</td><td>5 5 8</td><td>5</td></tr><tr><td>add(10)</td><td>10</td><td>5</td><td>5 8 10</td><td>5</td></tr><tr class="hit"><td>add(9)</td><td>9</td><td>5</td><td>8 9 10</td><td>8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sorted array</td><td>O(n) / add</td><td>O(n)</td><td>Also gives any rank</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Min-heap of k</td><td>O(log k) / add</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"k-th largest so far" over a stream → <b>min-heap capped at k</b> (k-th smallest → max-heap).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Fewer than k values in nums · duplicates · negative values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element in an Array</a> · <a href="/notes/dsa/heaps-and-priority-queues/find-median-from-data-stream/">#295 Find Median from Data Stream</a> · <a href="/notes/dsa/heaps-and-priority-queues/last-stone-weight/">#1046 Last Stone Weight</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>push val; if count &gt; k pop; return top.</p></div></div>
