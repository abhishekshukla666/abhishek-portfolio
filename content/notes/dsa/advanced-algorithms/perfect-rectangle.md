---
{
 "title": "Perfect Rectangle",
 "lc": 391,
 "difficulty": "Hard",
 "tags": [
  "Geometry",
  "Hash set",
  "Counting"
 ],
 "chapter": "Advanced Algorithms",
 "chapterNum": "36",
 "chapterSlug": "advanced-algorithms",
 "hue": "blue",
 "subtopic": "Line sweep",
 "weight": 4,
 "technique": "Area matches and only 4 corners appear an odd number of times",
 "description": "Do the given rectangles together form one exact rectangle, with no gaps and no overlaps?",
 "problem": [
  "Do the given rectangles together form one exact rectangle, with no gaps and no overlaps?",
  "Two checks are enough. The total area must equal the bounding box's area. And in an exact tiling, every inner corner point is shared by an even number of rectangles (2 or 4); only the four outer corners appear an odd number of times (once). Toggle each corner in a set; the four outer corners must be all that is left."
 ],
 "constraints": [
  "1 ≤ rectangles ≤ 2 · 10⁴; −10⁵ ≤ coordinates ≤ 10⁵."
 ],
 "example": "[[1,1,3,3], [3,1,4,2], [3,2,4,4], [1,3,2,4], [2,3,3,4]] → true\n[[1,1,2,3], [1,3,2,4], [3,1,4,2], [3,2,4,4]] → false",
 "exampleNote": "Second: a gap between x = 2 and x = 3.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Rectangle Area II",
  "url": "/notes/dsa/advanced-algorithms/rectangle-area-ii/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Area check + no two rectangles overlap" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> if the areas add up to the bounding box and no pair overlaps, the rectangles must fill it exactly.</p>

<ol><li>Bounding box from min and max corners.</li><li>Sum of areas == box area?</li><li>Every pair: overlap if max(lefts) &lt; min(rights) and max(bottoms) &lt; min(tops).</li></ol>

```swift
func isRectangleCover(_ rectangles: [[Int]]) -> Bool {
    let x1 = rectangles.map { $0[0] }.min()!
    let y1 = rectangles.map { $0[1] }.min()!
    let x2 = rectangles.map { $0[2] }.max()!
    let y2 = rectangles.map { $0[3] }.max()!
    let area = rectangles.reduce(0) {
        $0 + ($1[2] - $1[0]) * ($1[3] - $1[1])
    }
    if area != (x2 - x1) * (y2 - y1) { return false }
    for i in rectangles.indices {
        for j in (i + 1)..<rectangles.count {
            let a = rectangles[i], b = rectangles[j]
            if max(a[0], b[0]) < min(a[2], b[2]),
               max(a[1], b[1]) < min(a[3], b[3]) { return false }
        }
    }
    return true
}
```

<p class="dsa-note">4 · 10⁸ pairs at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Corner parity + area" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> toggle each rectangle's four corners in a set (insert if absent, remove if present). An exact cover leaves exactly the bounding box's four corners, and the areas add up.</p>

<ol><li>Track the bounding box and the area sum.</li><li>Toggle all four corners of each rectangle.</li><li>Area equal and the set equals the four outer corners.</li></ol>

```swift
func isRectangleCover(_ rectangles: [[Int]]) -> Bool {
    var corners = Set<[Int]>(), area = 0
    var x1 = Int.max, y1 = Int.max, x2 = Int.min, y2 = Int.min
    for r in rectangles {
        x1 = min(x1, r[0]); y1 = min(y1, r[1])
        x2 = max(x2, r[2]); y2 = max(y2, r[3])
        area += (r[2] - r[0]) * (r[3] - r[1])
        for p in [[r[0], r[1]], [r[0], r[3]], [r[2], r[1]], [r[2], r[3]]] {
            if corners.remove(p) == nil { corners.insert(p) }  // toggle
        }
    }
    let outer: Set<[Int]> = [[x1, y1], [x1, y2], [x2, y1], [x2, y2]]
    return area == (x2 - x1) * (y2 - y1) && corners == outer
}
```

<p class="dsa-note">Either check alone can be fooled; together they can't.</p><p class="dsa-why"><b>Why both checks?</b> Overlaps can hide from the corner test when corners cancel in pairs, but then the area sum is too big. Gaps keep the area the same only if something overlaps elsewhere, which leaves odd corners.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">first example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Check</th><th>Value</th><th>Result</th></tr></thead><tbody><tr><td>Bounding box</td><td>(1, 1) to (4, 4)</td><td>area 9</td></tr><tr><td>Sum of areas</td><td>4 + 1 + 2 + 1 + 1</td><td>9 ✓</td></tr><tr><td>Corners left after toggling</td><td>(1,1) (1,4) (4,1) (4,4)</td><td>= outer corners ✓</td></tr><tr class="hit"><td>answer</td><td>—</td><td>true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Area + pairwise overlap</td><td>O(n²)</td><td>O(1)</td><td>Few rectangles</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Corner parity + area</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Do pieces <b>tile a rectangle exactly</b> → area sum equals the box, and corner points cancel in pairs except the four outer ones.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>A single rectangle → true · duplicated rectangle → corners cancel but area is too big · touching edges are fine.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-algorithms/rectangle-area-ii/">#850 Rectangle Area II</a> · #223 Rectangle Area · #836 Rectangle Overlap</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Area sum == box area and the toggled corner set == the 4 outer corners.</p></div></div>
