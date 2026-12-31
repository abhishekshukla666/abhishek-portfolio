---
{
 "title": "Valid Square",
 "lc": 593,
 "difficulty": "Medium",
 "tags": [
  "Geometry",
  "Distances"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Geometry",
 "weight": 13,
 "technique": "Six squared distances: four equal sides, two equal diagonals = 2 · side",
 "description": "Given four points in any order, return true if they form a square with positive side length.",
 "problem": [
  "Given four points in any order, return true if they form a square with positive side length.",
  "Among the six pairwise distances of a square, the four sides are equal and the two diagonals are equal and longer (diagonal² = 2 · side²). Using squared distances keeps everything in integers. Any two distinct values, with no zero, is enough."
 ],
 "constraints": [
  "−10⁴ ≤ coordinates ≤ 10⁴."
 ],
 "example": "[0,0], [1,1], [1,0], [0,1] → true\n[0,0], [1,1], [1,0], [0,12] → false",
 "exampleNote": "The points can come in any order.",
 "approachCount": 2,
 "best": {
  "time": "O(1)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Count Good Numbers",
  "url": "/notes/dsa/math-and-geometry/count-good-numbers/"
 },
 "next": {
  "title": "Minimum Area Rectangle",
  "url": "/notes/dsa/math-and-geometry/minimum-area-rectangle/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort the six squared distances" time="O(1)" space="O(1)" >}}
<p><b>Idea.</b> sorted, a square gives s, s, s, s, d, d with s &gt; 0 and d = 2s.</p>

<ol><li>Compute all 6 squared distances.</li><li>Sort.</li><li>Check d[0] &gt; 0, d[0] == d[3], d[4] == d[5] == 2 · d[0].</li></ol>

```swift
func validSquare(_ p1: [Int], _ p2: [Int],
                 _ p3: [Int], _ p4: [Int]) -> Bool {
    let p = [p1, p2, p3, p4]
    func d2(_ a: [Int], _ b: [Int]) -> Int {
        (a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1])
    }
    var d: [Int] = []
    for i in 0..<4 { for j in i + 1..<4 { d.append(d2(p[i], p[j])) } }
    d.sort()
    return d[0] > 0 && d[0] == d[3] && d[4] == d[5] && d[4] == 2 * d[0]
}
```

<p class="dsa-note">The 2s check rules out a rhombus.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Set of distances" time="O(1)" space="O(1)" >}}
<p><b>Idea.</b> for four points, exactly two distinct non-zero distances already forces a square.</p>

<ol><li>Insert the 6 squared distances into a set.</li><li>No 0 and exactly 2 values → true.</li></ol>

```swift
func validSquare(_ p1: [Int], _ p2: [Int],
                 _ p3: [Int], _ p4: [Int]) -> Bool {
    let p = [p1, p2, p3, p4]
    var seen = Set<Int>()
    for i in 0..<4 {
        for j in i + 1..<4 {
            let dx = p[i][0] - p[j][0], dy = p[i][1] - p[j][1]
            seen.insert(dx * dx + dy * dy)
        }
    }
    return !seen.contains(0) && seen.count == 2  // side, diagonal
}
```

<p class="dsa-note">Shorter, but relies on a geometry fact worth remembering.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[0,0], [1,1], [1,0], [0,1] · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pair</th><th>Squared distance</th></tr></thead><tbody><tr><td>(0,0)–(1,1)</td><td>2</td></tr><tr><td>(0,0)–(1,0), (0,0)–(0,1)</td><td>1, 1</td></tr><tr><td>(1,1)–(1,0), (1,1)–(0,1)</td><td>1, 1</td></tr><tr><td>(1,0)–(0,1)</td><td>2</td></tr><tr class="hit"><td>sorted</td><td>1 1 1 1 2 2 → true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sorted distances</td><td>O(1)</td><td>O(1)</td><td>Explicit checks</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Distance set</td><td>O(1)</td><td>O(1)</td><td>Shortest</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shape tests on a <b>few points</b> → compare squared pairwise distances (integers, no square roots).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicate points → false · rhombus (equal sides, unequal diagonals) · rotated squares.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/math-and-geometry/minimum-area-rectangle/">#939 Minimum Area Rectangle</a> · <a href="/notes/dsa/math-and-geometry/minimum-area-rectangle-ii/">#963 Minimum Area Rectangle II</a> · #1232 Check If It Is a Straight Line</p></div><div class="tk hue-green"><span class="num">In one line</span><p>6 squared distances: 4 equal sides &gt; 0, 2 diagonals = 2 · side.</p></div></div>
