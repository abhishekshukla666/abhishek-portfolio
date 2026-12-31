---
{
 "title": "Rectangle Area II",
 "lc": 850,
 "difficulty": "Hard",
 "tags": [
  "Line sweep",
  "Coordinate compression"
 ],
 "chapter": "Advanced Algorithms",
 "chapterNum": "36",
 "chapterSlug": "advanced-algorithms",
 "hue": "blue",
 "subtopic": "Line sweep",
 "weight": 3,
 "technique": "Sweep x; covered y length times strip width",
 "description": "Return the total area covered by a set of axis-aligned rectangles (overlaps counted once), modulo 10⁹ + 7.",
 "problem": [
  "Return the total area covered by a set of axis-aligned rectangles (overlaps counted once), modulo 10⁹ + 7.",
  "Between two consecutive x edges, the set of rectangles crossing the strip doesn't change. The strip's area is its width times the total length of the union of those rectangles' y intervals. Sweep x events and merge the active y intervals at each step."
 ],
 "constraints": [
  "1 ≤ rectangles ≤ 200; 0 ≤ coordinates ≤ 10⁹."
 ],
 "example": "[[0,0,2,2], [1,0,2,3], [1,0,3,1]] → 6\n[[0,0,1000000000,1000000000]] → 49",
 "exampleNote": "Second: 10¹⁸ mod 10⁹ + 7 = 49.",
 "approachCount": 2,
 "best": {
  "time": "O(n² log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "The Skyline Problem",
  "url": "/notes/dsa/advanced-algorithms/the-skyline-problem/"
 },
 "next": {
  "title": "Perfect Rectangle",
  "url": "/notes/dsa/advanced-algorithms/perfect-rectangle/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compressed grid" time="O(n³)" space="O(n²)" >}}
<p><b>Idea.</b> the distinct x and y edges cut the plane into at most (2n)² cells. Mark every cell covered by some rectangle and add up their real areas.</p>

<ol><li>Sort unique xs and ys; index them.</li><li>Mark cells [xi(x1), xi(x2)) × [yi(y1), yi(y2)).</li><li>Sum width · height of marked cells.</li></ol>

```swift
func rectangleArea(_ rectangles: [[Int]]) -> Int {
    let xs = Array(Set(rectangles.flatMap { [$0[0], $0[2]] })).sorted()
    let ys = Array(Set(rectangles.flatMap { [$0[1], $0[3]] })).sorted()
    var xi: [Int: Int] = [:], yi: [Int: Int] = [:]
    for (i, x) in xs.enumerated() { xi[x] = i }
    for (i, y) in ys.enumerated() { yi[y] = i }
    let row = [Bool](repeating: false, count: ys.count)
    var grid = [[Bool]](repeating: row, count: xs.count)
    for r in rectangles {
        for i in xi[r[0]]!..<xi[r[2]]! {
            for j in yi[r[1]]!..<yi[r[3]]! { grid[i][j] = true }
        }
    }
    var area = 0
    for i in 0..<(xs.count - 1) {
        for j in 0..<(ys.count - 1) where grid[i][j] {
            area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
        }
    }
    return area % 1_000_000_007
}
```

<p class="dsa-note">400 × 400 cells × 200 rectangles: fine here.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sweep x, merge active y intervals" time="O(n² log n)" space="O(n)" >}}
<p><b>Idea.</b> events at x1 (open) and x2 (close). Before applying each event, the strip from the previous x has a fixed active set: merge its sorted y intervals to get the covered length.</p>

<ol><li>Sort events by x.</li><li>covered = length of the union of active y intervals.</li><li>area += covered · (x − prevX); then open or close the interval.</li></ol>

```swift
func rectangleArea(_ rectangles: [[Int]]) -> Int {
    var events: [(x: Int, open: Bool, y1: Int, y2: Int)] = []
    for r in rectangles {
        events.append((r[0], true, r[1], r[3]))
        events.append((r[2], false, r[1], r[3]))
    }
    events.sort { $0.x < $1.x }
    var active: [(Int, Int)] = [], area = 0
    var prevX = events[0].x
    for e in events {
        var covered = 0, top = Int.min    // union of active y ranges
        for (y1, y2) in active.sorted(by: { $0.0 < $1.0 }) {
            let start = max(y1, top)
            if y2 > start { covered += y2 - start }
            top = max(top, y2)
        }
        area += covered * (e.x - prevX)   // strip [prevX, e.x)
        prevX = e.x
        if e.open {
            active.append((e.y1, e.y2))
        } else if let k = active.firstIndex(where: { $0 == (e.y1, e.y2) }) {
            active.remove(at: k)
        }
    }
    return area % 1_000_000_007
}
```

<p class="dsa-note">A segment tree over y makes each step O(log n); not needed for 200 rectangles.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0,0,2,2], [1,0,2,3], [1,0,3,1]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Strip</th><th>Active y ranges</th><th>Covered</th><th>Area</th></tr></thead><tbody><tr><td>[0, 1)</td><td class=mono>[0, 2)</td><td class=mono>2</td><td class=mono>2</td></tr><tr><td>[1, 2)</td><td class=mono>[0, 2), [0, 3), [0, 1)</td><td class=mono>3</td><td class=mono>5</td></tr><tr class="hit"><td>[2, 3)</td><td class=mono>[0, 1)</td><td class=mono>1</td><td class=mono>6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Compressed grid</td><td>O(n³)</td><td>O(n²)</td><td>Easy to trust</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sweep + merge</td><td>O(n² log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Area of a union</b> of rectangles → sweep one axis; per strip, the union length on the other axis.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Zero-width rectangles add nothing · huge coordinates: 64-bit products, mod at the end · fully nested rectangles.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#223 Rectangle Area · <a href="/notes/dsa/advanced-algorithms/the-skyline-problem/">#218 The Skyline Problem</a> · <a href="/notes/dsa/advanced-algorithms/perfect-rectangle/">#391 Perfect Rectangle</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Events at x1/x2; before each, area += unionLength(active y) · (x − prevX); then open/close.</p></div></div>
