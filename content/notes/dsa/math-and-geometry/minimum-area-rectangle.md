---
{
 "title": "Minimum Area Rectangle",
 "lc": 939,
 "difficulty": "Medium",
 "tags": [
  "Geometry",
  "Hash set"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Geometry",
 "weight": 14,
 "technique": "Two points as a diagonal + set lookup of the other two corners",
 "description": "Given distinct points, return the minimum area of a rectangle with sides parallel to the axes whose four corners are all in the set, or 0 if none exists.",
 "problem": [
  "Given distinct points, return the minimum area of a rectangle with sides parallel to the axes whose four corners are all in the set, or 0 if none exists.",
  "An axis-aligned rectangle is fixed by one diagonal: (x1, y1) and (x2, y2) with x1 ≠ x2 and y1 ≠ y2 need (x1, y2) and (x2, y1) as well. Check every pair against a hash set. Alternatively, sweep columns left to right remembering, for each pair of y-values, the last column where both appeared."
 ],
 "constraints": [
  "1 ≤ n ≤ 500; 0 ≤ coordinates ≤ 4 · 10⁴; points are distinct."
 ],
 "example": "[[1,1],[1,3],[3,1],[3,3],[2,2]] → 4\n[[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]] → 2",
 "exampleNote": "Second: x = 3 and x = 4 share y-values 1 and 3.",
 "approachCount": 2,
 "best": {
  "time": "O(n² ) worst",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Valid Square",
  "url": "/notes/dsa/math-and-geometry/valid-square/"
 },
 "next": {
  "title": "Minimum Area Rectangle II",
  "url": "/notes/dsa/math-and-geometry/minimum-area-rectangle-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every pair as a diagonal" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> two points with different x and y define a rectangle; it exists if the other two corners are in the set.</p>

<ol><li>Put points in a set (key x · 40001 + y).</li><li>For each pair with x and y both different: check the two corners.</li><li>Keep the smallest area.</li></ol>

```swift
func minAreaRect(_ points: [[Int]]) -> Int {
    func key(_ x: Int, _ y: Int) -> Int { x * 40_001 + y }
    let set = Set(points.map { key($0[0], $0[1]) })
    var best = Int.max
    for i in points.indices {
        for j in i + 1..<points.count {
            let (x1, y1) = (points[i][0], points[i][1])
            let (x2, y2) = (points[j][0], points[j][1])
            if x1 == x2 || y1 == y2 { continue }  // not a diagonal
            if set.contains(key(x1, y2)) && set.contains(key(x2, y1)) {
                best = min(best, abs(x1 - x2) * abs(y1 - y2))
            }
        }
    }
    return best == .max ? 0 : best
}
```

<p class="dsa-note">Each rectangle is found twice (both diagonals); harmless.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Column sweep with y-pairs" time="O(n² ) worst" space="O(n²)" >}}
<p><b>Idea.</b> group points by x. Walking columns in order, every pair (y1, y2) in a column that appeared in an earlier column closes a rectangle whose width is the gap to the last such column.</p>

<ol><li>Columns sorted by x, each with sorted y's.</li><li>For each pair (y1, y2): if seen at column x′, area = (x − x′)(y2 − y1).</li><li>Record last[y1, y2] = x.</li></ol>

```swift
func minAreaRect(_ points: [[Int]]) -> Int {
    var cols: [Int: [Int]] = [:]
    for p in points { cols[p[0], default: []].append(p[1]) }
    var last: [Int: Int] = [:], best = Int.max  // y-pair → last x
    for x in cols.keys.sorted() {
        let ys = cols[x]!.sorted()
        for i in ys.indices {
            for j in i + 1..<ys.count {
                let pair = ys[i] * 40_001 + ys[j]
                if let px = last[pair] {
                    best = min(best, (x - px) * (ys[j] - ys[i]))
                }
                last[pair] = x
            }
        }
    }
    return best == .max ? 0 : best
}
```

<p class="dsa-note">Only the most recent column can give the narrowest rectangle for that pair.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Column x</th><th>Pairs</th><th>Seen before?</th><th>Area</th></tr></thead><tbody><tr><td>1</td><td>(1, 3)</td><td>no</td><td>—</td></tr><tr><td>3</td><td>(1, 3)</td><td>at x = 1</td><td>2 · 2 = 4</td></tr><tr class="hit"><td>4</td><td>(1, 3)</td><td>at x = 3</td><td>1 · 2 = 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Diagonal pairs</td><td>O(n²)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Column sweep</td><td>O(n²) worst</td><td>O(n²)</td><td>Many shared columns</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Axis-aligned rectangles from a point set → a <b>diagonal pair + hash lookup</b> of the other corners.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No rectangle → 0 · collinear points · many points in one column.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/math-and-geometry/minimum-area-rectangle-ii/">#963 Minimum Area Rectangle II</a> · <a href="/notes/dsa/math-and-geometry/valid-square/">#593 Valid Square</a> · <a href="/notes/dsa/math-and-geometry/max-points-on-a-line/">#149 Max Points on a Line</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>pair with x1≠x2, y1≠y2; corners (x1, y2), (x2, y1) in set → area.</p></div></div>
