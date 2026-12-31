---
{
 "title": "The Skyline Problem",
 "lc": 218,
 "difficulty": "Hard",
 "tags": [
  "Line sweep",
  "Heap"
 ],
 "chapter": "Advanced Algorithms",
 "chapterNum": "36",
 "chapterSlug": "advanced-algorithms",
 "hue": "blue",
 "subtopic": "Line sweep",
 "weight": 2,
 "technique": "Sweep x, keep the tallest building still standing",
 "description": "Buildings [left, right, height] stand on flat ground. Return the skyline as key points [x, height] where the outline's height changes.",
 "problem": [
  "Buildings <code>[left, right, height]</code> stand on flat ground. Return the skyline as key points <code>[x, height]</code> where the outline's height changes.",
  "The outline changes only at building edges. Sweep the edges from left to right, keeping a max-heap of buildings that have started. Before reading the height at x, drop tops whose right edge is ≤ x. Emit a point whenever the tallest height differs from the last one emitted."
 ],
 "constraints": [
  "1 ≤ buildings ≤ 10⁴; 0 ≤ left &lt; right ≤ 2³¹ − 1; 1 ≤ height ≤ 2³¹ − 1.",
  "Uses <code>Heap&lt;T&gt;</code> from chapter 19."
 ],
 "example": "[[2,9,10], [3,7,15], [5,12,12], [15,20,10], [19,24,8]]\n→ [[2,10], [3,15], [7,12], [12,0], [15,10], [20,8], [24,0]]",
 "exampleNote": "At 7 the 15-tall building ends and 12 takes over.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Minimum Interval to Include Each Query",
  "url": "/notes/dsa/advanced-algorithms/minimum-interval-to-include-each-query/"
 },
 "next": {
  "title": "Rectangle Area II",
  "url": "/notes/dsa/advanced-algorithms/rectangle-area-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Height at every edge coordinate" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> for each edge x, the height just right of x is the tallest building with left ≤ x &lt; right. Emit it when it changes.</p>

<ol><li>Collect and sort all left and right edges.</li><li>For each x: max height of buildings covering [x, x + ε).</li><li>Emit [x, h] if h differs from the last point.</li></ol>

```swift
func getSkyline(_ buildings: [[Int]]) -> [[Int]] {
    let xs = Array(Set(buildings.flatMap { [$0[0], $0[1]] })).sorted()
    var out: [[Int]] = []
    for x in xs {
        let h = buildings.filter { $0[0] <= x && x < $0[1] }
            .map { $0[2] }.max() ?? 0
        if out.last?[1] != h { out.append([x, h]) }
    }
    return out
}
```

<p class="dsa-note">Each edge scans every building.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Edge events + max-heap with lazy removal" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> starts push (height, right); ends push nothing. At each event, pop every top that has ended (right ≤ x); the top is the current height. Sorting starts by −height makes the tallest start at an x count first.</p>

<ol><li>Events: (left, −h, right) for starts, (right, 0, 0) for ends; sort by (x, second).</li><li>Start → push. Then pop tops with right ≤ x.</li><li>Height = top; emit if changed. A ground entry (0, ∞) keeps the heap non-empty.</li></ol>

```swift
func getSkyline(_ buildings: [[Int]]) -> [[Int]] {
    var events: [(Int, Int, Int)] = []      // (x, -height or 0, right)
    for b in buildings {
        events.append((b[0], -b[2], b[1]))  // start
        events.append((b[1], 0, 0))         // end
    }
    events.sort { ($0.0, $0.1) < ($1.0, $1.1) }
    var h = Heap<(Int, Int)> { $0.0 > $1.0 }    // tallest on top
    h.push((0, Int.max))                        // the ground
    var out: [[Int]] = []
    for (x, negH, right) in events {
        if negH < 0 { h.push((-negH, right)) }
        while let top = h.top, top.1 <= x { h.pop() }  // ended
        let height = h.top!.0
        if out.last?[1] != height { out.append([x, height]) }
    }
    return out
}
```

<p class="dsa-note">Lazy removal: an ended building is only dropped when it is on top.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Event</th><th>Tallest standing</th><th>Emit</th></tr></thead><tbody><tr><td>2</td><td class=mono>start 10</td><td class=mono>10</td><td class=mono>[2, 10]</td></tr><tr><td>3</td><td class=mono>start 15</td><td class=mono>15</td><td class=mono>[3, 15]</td></tr><tr><td>5</td><td class=mono>start 12</td><td class=mono>15</td><td class=mono>—</td></tr><tr><td>7</td><td class=mono>end of 15</td><td class=mono>12</td><td class=mono>[7, 12]</td></tr><tr><td>9</td><td class=mono>end of 10</td><td class=mono>12</td><td class=mono>—</td></tr><tr><td>12</td><td class=mono>end of 12</td><td class=mono>0</td><td class=mono>[12, 0]</td></tr><tr class="hit"><td>15 … 24</td><td class=mono>…</td><td class=mono>10, 8, 0</td><td class=mono>[15,10] [20,8] [24,0] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Height per edge</td><td>O(n²)</td><td>O(n)</td><td>Small input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Events + heap</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Outline or <b>maximum over overlapping intervals</b> as x moves → sweep edges with a max-heap, lazily removing ended items.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Buildings touching edge to edge with equal height → no point between · same x for several events · an end exactly where another starts.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-data-structures/falling-squares/">#699 Falling Squares</a> · <a href="/notes/dsa/advanced-algorithms/rectangle-area-ii/">#850 Rectangle Area II</a> · <a href="/notes/dsa/advanced-algorithms/minimum-interval-to-include-each-query/">#1851 Minimum Interval to Include Each Query</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Events (l, −h, r) and (r, 0, 0) sorted; push starts; pop tops with r ≤ x; emit top height if it changed.</p></div></div>
