---
{
 "title": "Minimum Interval to Include Each Query",
 "lc": 1851,
 "difficulty": "Hard",
 "tags": [
  "Line sweep",
  "Heap",
  "Offline queries"
 ],
 "chapter": "Advanced Algorithms",
 "chapterNum": "36",
 "chapterSlug": "advanced-algorithms",
 "hue": "blue",
 "subtopic": "Line sweep",
 "weight": 1,
 "technique": "Sweep queries in order with a heap of open intervals",
 "description": "For each query q, return the size (right − left + 1) of the smallest interval that contains q, or −1.",
 "problem": [
  "For each query q, return the size (right − left + 1) of the smallest interval that contains q, or −1.",
  "Sort the queries and sweep from left to right. Intervals that have started go into a min-heap by size. Before answering, drop the heap tops that have already ended. Those never matter again, because later queries are even further right."
 ],
 "constraints": [
  "1 ≤ intervals, queries ≤ 10⁵; 1 ≤ values ≤ 10⁷. Uses <code>Heap&lt;T&gt;</code> from chapter 19."
 ],
 "example": "intervals = [[1,4], [2,4], [3,6], [4,4]], queries = [2, 3, 4, 5] → [3, 3, 1, 4]\nintervals = [[2,3], [2,5], [1,8], [20,25]], queries = [2, 19, 5, 22] → [2, −1, 4, 6]",
 "exampleNote": "Query 4: [4, 4] has size 1.",
 "approachCount": 2,
 "best": {
  "time": "O((n + q) log n)",
  "space": "O(n + q)"
 },
 "prev": null,
 "next": {
  "title": "The Skyline Problem",
  "url": "/notes/dsa/advanced-algorithms/the-skyline-problem/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan every interval per query" time="O(n · q)" space="O(1) extra" >}}
<p><b>Idea.</b> for each query, the smallest size among intervals that contain it.</p>

<ol><li>Filter intervals with left ≤ q ≤ right.</li><li>Take the minimum size, or −1.</li></ol>

```swift
func minInterval(_ intervals: [[Int]], _ queries: [Int]) -> [Int] {
    queries.map { q in
        intervals.filter { $0[0] <= q && q <= $0[1] }
            .map { $0[1] - $0[0] + 1 }
            .min() ?? -1
    }
}
```

<p class="dsa-note">10¹⁰ checks at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sorted sweep with a min-heap" time="O((n + q) log n)" space="O(n + q)" >}}
<p><b>Idea.</b> visit queries in increasing order. Push every interval whose left end has been reached; pop tops whose right end is before the query; the top is the answer.</p>

<ol><li>Sort intervals by left; sort query indices by value.</li><li>Push (size, right) while left ≤ q.</li><li>Pop while top.right &lt; q.</li><li>Top's size, or −1; write it back at the query's original index.</li></ol>

```swift
func minInterval(_ intervals: [[Int]], _ queries: [Int]) -> [Int] {
    let iv = intervals.sorted { $0[0] < $1[0] }
    let order = queries.indices.sorted { queries[$0] < queries[$1] }
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }    // (size, right end)
    var out = [Int](repeating: -1, count: queries.count), i = 0
    for qi in order {
        let q = queries[qi]
        while i < iv.count && iv[i][0] <= q {      // has started
            h.push((iv[i][1] - iv[i][0] + 1, iv[i][1])); i += 1
        }
        while let top = h.top, top.1 < q { h.pop() }  // has ended
        if let top = h.top { out[qi] = top.0 }
    }
    return out
}
```

<p class="dsa-note">Stale intervals below the top are fine: they are removed once they reach the top.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">first example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Query</th><th>Pushed (size, right)</th><th>Popped</th><th>Answer</th></tr></thead><tbody><tr><td>2</td><td class=mono>(4, 4), (3, 4)</td><td class=mono>—</td><td class=mono>3</td></tr><tr><td>3</td><td class=mono>(4, 6)</td><td class=mono>—</td><td class=mono>3</td></tr><tr><td>4</td><td class=mono>(1, 4)</td><td class=mono>—</td><td class=mono>1</td></tr><tr class="hit"><td>5</td><td class=mono>—</td><td class=mono>(1,4), (3,4), (4,4)</td><td class=mono>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan per query</td><td>O(n·q)</td><td>O(1)</td><td>Tiny input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sweep + heap</td><td>O((n+q) log n)</td><td>O(n+q)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>For many points, the <b>best interval covering each</b> → sort points, sweep, push started intervals, lazily drop ended ones.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Query before every interval → −1 · intervals of size 1 · equal queries share the work.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-algorithms/the-skyline-problem/">#218 The Skyline Problem</a> · #2251 Number of Flowers in Full Bloom · <a href="/notes/dsa/intervals/meeting-rooms-iii/">#2402 Meeting Rooms III</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort both; push (size, right) for left ≤ q; pop right &lt; q; answer top size or −1.</p></div></div>
