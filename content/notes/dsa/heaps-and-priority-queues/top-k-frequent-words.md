---
{
 "title": "Top K Frequent Words",
 "lc": 692,
 "difficulty": "Medium",
 "tags": [
  "Counting",
  "Heap",
  "Custom order"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Top k elements",
 "weight": 4,
 "technique": "Order: count descending, then word ascending",
 "description": "Return the k most frequent words, sorted by frequency from highest to lowest. Words with the same frequency are sorted alphabetically.",
 "problem": [
  "Return the k most frequent words, sorted by frequency from highest to lowest. Words with the same frequency are sorted alphabetically.",
  "The order is the whole problem. In a size-k heap the top must be the <b>worst</b> of the current k: lower count, or the same count and the alphabetically later word."
 ],
 "constraints": [
  "1 ≤ words.length ≤ 500; lowercase words of length ≤ 10.",
  "Follow-up: O(n log k) time."
 ],
 "example": "words = [\"i\", \"love\", \"code\",\n         \"i\", \"love\", \"go\"]\nk = 2 → [\"i\", \"love\"]\nk = 3 → [\"i\", \"love\", \"code\"]",
 "exampleNote": "\"code\" and \"go\" both appear once; \"code\" comes first alphabetically.",
 "approachCount": 2,
 "best": {
  "time": "O(n log k)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Top K Frequent Elements",
  "url": "/notes/dsa/heaps-and-priority-queues/top-k-frequent-elements/"
 },
 "next": {
  "title": "K Closest Points to Origin",
  "url": "/notes/dsa/heaps-and-priority-queues/k-closest-points-to-origin/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count, then sort with a two-key order" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sort the distinct words by (count descending, word ascending) and take k.</p>

<ol><li>Count each word.</li><li>Sort keys: higher count first; tie → smaller word.</li><li>Take the first k.</li></ol>

```swift
func topKFrequent(_ words: [String], _ k: Int) -> [String] {
    var count: [String: Int] = [:]
    for w in words { count[w, default: 0] += 1 }
    let order = count.keys.sorted { a, b in
        count[a]! != count[b]! ? count[a]! > count[b]! : a < b
    }
    return Array(order.prefix(k))
}
```

<p class="dsa-note">Clear and usually fast enough.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Min-heap of size k with the worst on top" time="O(n log k)" space="O(n)" >}}
<p><b>Idea.</b> keep k words; the top is the one that would rank last. Evict it when a 13th… or (k + 1)-th arrives. Popping gives worst → best, so reverse at the end.</p>

<ol><li>above(a, b): a.count &lt; b.count, or equal and a.word &gt; b.word.</li><li>Push; count &gt; k → pop.</li><li>Pop all, then reverse.</li></ol>

```swift
func topKFrequent(_ words: [String], _ k: Int) -> [String] {
    var count: [String: Int] = [:]
    for w in words { count[w, default: 0] += 1 }
    var h = Heap<(String, Int)> { a, b in  // worst on top
        a.1 != b.1 ? a.1 < b.1 : a.0 > b.0
    }
    for (w, c) in count {
        h.push((w, c))
        if h.count > k { h.pop() }
    }
    var out: [String] = []
    while let p = h.pop() { out.append(p.0) }
    return out.reversed()  // popped worst → best
}
```

<p class="dsa-note">The comparator is the reverse of the output order.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">k = 2, counts i 2, love 2, code 1, go 1 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Push</th><th>Heap size</th><th>Popped (worst)</th><th>Kept</th></tr></thead><tbody><tr><td>(i, 2)</td><td>1</td><td></td><td>i</td></tr><tr><td>(love, 2)</td><td>2</td><td></td><td>i love</td></tr><tr><td>(code, 1)</td><td>3</td><td>code</td><td>i love</td></tr><tr><td>(go, 1)</td><td>3</td><td>go</td><td>i love</td></tr><tr class="hit"><td>drain</td><td></td><td>love, then i</td><td>reverse → [i, love] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Between i and love (both 2), love is worse because it's alphabetically later, so it pops first.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort</td><td>O(n log n)</td><td>O(n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Heap of k</td><td>O(n log k)</td><td>O(n)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Top k with a tie-break rule → heap whose comparator puts the <b>worst</b> candidate on top; reverse at the end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Ties at the k-th place · k = number of distinct words · one word only.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/top-k-frequent-elements/">#347 Top K Frequent Elements</a> · <a href="/notes/dsa/sorting/sort-characters-by-frequency/">#451 Sort Characters By Frequency</a> · #1636 Sort Array by Increasing Frequency</p></div><div class="tk hue-green"><span class="num">In one line</span><p>worst on top = (count asc, word desc); push, pop when &gt; k; drain and reverse.</p></div></div>
