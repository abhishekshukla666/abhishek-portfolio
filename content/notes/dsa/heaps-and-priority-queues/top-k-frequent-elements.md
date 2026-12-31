---
{
 "title": "Top K Frequent Elements",
 "lc": 347,
 "difficulty": "Medium",
 "tags": [
  "Counting",
  "Heap",
  "Bucket sort"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Top k elements",
 "weight": 3,
 "technique": "Count, then keep the k most frequent",
 "description": "Return the k most frequent values in nums, in any order. The answer is guaranteed to be unique.",
 "problem": [
  "Return the k most frequent values in nums, in any order. The answer is guaranteed to be unique.",
  "Count first; then it's a top-k question on the counts. Counts are integers between 1 and n, so they can also be used directly as array indices (buckets)."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; k is between 1 and the number of distinct values.",
  "Follow-up: better than O(n log n)."
 ],
 "example": "[1, 1, 1, 2, 2, 3], k = 2 → [1, 2]\n[1], k = 1 → [1]",
 "exampleNote": "1 appears 3 times and 2 appears twice.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Kth Largest Element in a Stream",
  "url": "/notes/dsa/heaps-and-priority-queues/kth-largest-element-in-a-stream/"
 },
 "next": {
  "title": "Top K Frequent Words",
  "url": "/notes/dsa/heaps-and-priority-queues/top-k-frequent-words/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count, then sort by count" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> build value → count, sort the pairs by count descending, take k.</p>

<ol><li>count[x] += 1 for each x.</li><li>Sort by value (count) descending.</li><li>Take the first k keys.</li></ol>

```swift
func topKFrequent(_ nums: [Int], _ k: Int) -> [Int] {
    var count: [Int: Int] = [:]
    for x in nums { count[x, default: 0] += 1 }
    return count.sorted { $0.value > $1.value }
        .prefix(k).map(\.key)
}
```

<p class="dsa-note">Sorts every distinct value even though only k are needed.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Min-heap of size k on the counts" time="O(n log k)" space="O(n)" >}}
<p><b>Idea.</b> the least frequent of the current top k sits on top and is evicted whenever a (value, count) pair pushes the heap past k.</p>

<ol><li>Count.</li><li>Push (value, count); count &gt; k → pop.</li><li>Pop everything that's left.</li></ol>

```swift
func topKFrequent(_ nums: [Int], _ k: Int) -> [Int] {
    var count: [Int: Int] = [:]
    for x in nums { count[x, default: 0] += 1 }
    var h = Heap<(Int, Int)> { $0.1 < $1.1 }  // (value, count)
    for (x, c) in count {
        h.push((x, c))
        if h.count > k { h.pop() }  // least frequent leaves
    }
    var out: [Int] = []
    while let p = h.pop() { out.append(p.0) }
    return out
}
```

<p class="dsa-note">Wins when k is much smaller than the number of distinct values.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bucket by frequency" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> bucket[c] lists the values that appear exactly c times. Walk c from n down and collect until k values are found.</p>

<ol><li>Count.</li><li>bucket[count].append(value).</li><li>c = n…1: add bucket[c]; stop at k.</li></ol>

```swift
func topKFrequent(_ nums: [Int], _ k: Int) -> [Int] {
    var count: [Int: Int] = [:]
    for x in nums { count[x, default: 0] += 1 }
    var bucket = [[Int]](repeating: [], count: nums.count + 1)
    for (x, c) in count { bucket[c].append(x) }  // index = count
    var out: [Int] = []
    for c in stride(from: nums.count, through: 1, by: -1) {
        out += bucket[c]
        if out.count >= k { return Array(out.prefix(k)) }
    }
    return out
}
```

<p class="dsa-note">Linear because counts are bounded by n.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 1, 1, 2, 2, 3], k = 2 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>c</th><th>bucket[c]</th><th>out</th></tr></thead><tbody><tr><td>6, 5, 4</td><td>empty</td><td>[]</td></tr><tr><td>3</td><td>[1]</td><td>[1]</td></tr><tr class="hit"><td>2</td><td>[2]</td><td>[1, 2] → stop ✓</td></tr></tbody></table></div>

<p class="dsa-note">Counts: 1 → 3, 2 → 2, 3 → 1, so bucket[1] = [3] is never reached.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort by count</td><td>O(n log n)</td><td>O(n)</td><td>Shortest code</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Heap of k</td><td>O(n log k)</td><td>O(n)</td><td>Streams, small k</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Buckets</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"k most frequent" → count, then <b>heap of k</b> or <b>buckets indexed by count</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = number of distinct values · all values equal · negatives as keys.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/top-k-frequent-words/">#692 Top K Frequent Words</a> · <a href="/notes/dsa/sorting/sort-characters-by-frequency/">#451 Sort Characters By Frequency</a> · <a href="/notes/dsa/heaps-and-priority-queues/k-closest-points-to-origin/">#973 K Closest Points to Origin</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>count; bucket[count].append(x); walk counts high → low until k collected.</p></div></div>
