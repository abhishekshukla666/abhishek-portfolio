---
{
 "title": "Minimum Area Rectangle II",
 "lc": 963,
 "difficulty": "Medium",
 "tags": [
  "Geometry",
  "Hash map"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Geometry",
 "weight": 15,
 "technique": "Rectangle diagonals share a midpoint and a length",
 "description": "Same as Minimum Area Rectangle, but the sides need not be parallel to the axes. Return the minimum area (answers within 10⁻⁵ are accepted), or 0.",
 "problem": [
  "Same as Minimum Area Rectangle, but the sides need not be parallel to the axes. Return the minimum area (answers within 10⁻⁵ are accepted), or 0.",
  "A quadrilateral is a rectangle exactly when its two diagonals have the same midpoint and the same length. Group every pair of points by (sum of x, sum of y, squared length): any two pairs in a group are the diagonals of a rectangle. Its sides are the distances from one diagonal's end to the other diagonal's ends."
 ],
 "constraints": [
  "1 ≤ n ≤ 50; 0 ≤ coordinates ≤ 4 · 10⁴; distinct points."
 ],
 "example": "[[1,2],[2,1],[1,0],[0,1]] → 2.0\n[[0,1],[2,1],[1,1],[1,0],[2,0]] → 1.0\n[[0,3],[1,2],[3,1],[1,3],[2,1]] → 0",
 "exampleNote": "First: a square of side √2 rotated 45°.",
 "approachCount": 2,
 "best": {
  "time": "O(n² + pairs per group²)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Minimum Area Rectangle",
  "url": "/notes/dsa/math-and-geometry/minimum-area-rectangle/"
 },
 "next": {
  "title": "Max Points on a Line",
  "url": "/notes/dsa/math-and-geometry/max-points-on-a-line/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Right angle + fourth corner" time="O(n³)" space="O(n)" >}}
<p><b>Idea.</b> pick a corner a and two others b, c. If ab ⊥ ac (dot product 0), the fourth corner is b + c − a; check the set.</p>

<ol><li>For each ordered triple (a, b, c).</li><li>Dot product of b − a and c − a is 0.</li><li>d = b + c − a in set → area = |ab| · |ac|.</li></ol>

```swift
func minAreaFreeRect(_ points: [[Int]]) -> Double {
    let set = Set(points.map { $0[0] * 80_001 + $0[1] })
    var best = Double.infinity
    for a in points {
        for b in points where b != a {
            for c in points where c != a && c != b {
                let (ux, uy) = (b[0] - a[0], b[1] - a[1])
                let (vx, vy) = (c[0] - a[0], c[1] - a[1])
                if ux * vx + uy * vy != 0 { continue }  // not 90°
                let dx = b[0] + c[0] - a[0], dy = b[1] + c[1] - a[1]
                if dx < 0 || dy < 0 || !set.contains(dx * 80_001 + dy) {
                    continue
                }
                let area = (Double(ux * ux + uy * uy)
                            * Double(vx * vx + vy * vy)).squareRoot()
                best = min(best, area)
            }
        }
    }
    return best == .infinity ? 0 : best
}
```

<p class="dsa-note">n ≤ 50 makes O(n³) fine.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Group diagonals by midpoint and length" time="O(n² + pairs per group²)" space="O(n²)" >}}
<p><b>Idea.</b> key = (x1 + x2, y1 + y2, squared length). Two pairs (a, b) and (c, ·) in a group form a rectangle with sides |ac| and |bc|.</p>

<ol><li>Group all pairs by the key.</li><li>For every two pairs in a group: area = |a − c| · |b − c|.</li><li>Keep the minimum.</li></ol>

```swift
func minAreaFreeRect(_ points: [[Int]]) -> Double {
    struct Key: Hashable { let sx: Int, sy: Int, len: Int }
    func d2(_ a: [Int], _ b: [Int]) -> Int {
        (a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1])
    }
    var groups: [Key: [([Int], [Int])]] = [:]
    for i in points.indices {
        for j in i + 1..<points.count {
            let a = points[i], b = points[j]
            let k = Key(sx: a[0] + b[0], sy: a[1] + b[1], len: d2(a, b))
            groups[k, default: []].append((a, b))
        }
    }
    var best = Double.infinity
    for pairs in groups.values where pairs.count > 1 {
        for i in pairs.indices {
            for j in i + 1..<pairs.count {
                let (a, b) = pairs[i], c = pairs[j].0
                let area = (Double(d2(a, c)) * Double(d2(b, c))).squareRoot()
                best = min(best, area)
            }
        }
    }
    return best == .infinity ? 0 : best
}
```

<p class="dsa-note">Using sums instead of midpoints keeps the key in integers.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1,2],[2,1],[1,0],[0,1]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pair</th><th>Key (sx, sy, len²)</th></tr></thead><tbody><tr><td>(1,2)–(1,0)</td><td>(2, 2, 4)</td></tr><tr><td>(2,1)–(0,1)</td><td>(2, 2, 4) · same group</td></tr><tr><td>other pairs</td><td>unique keys</td></tr><tr class="hit"><td>area</td><td>√(2 · 2) = 2.0 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Right-angle triples</td><td>O(n³)</td><td>O(n)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Diagonal groups</td><td>O(n² + …)</td><td>O(n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rectangles in <b>any orientation</b> → diagonals with equal midpoint and equal length.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No rectangle → 0 · squares count · floating-point output.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/math-and-geometry/minimum-area-rectangle/">#939 Minimum Area Rectangle</a> · <a href="/notes/dsa/math-and-geometry/valid-square/">#593 Valid Square</a> · <a href="/notes/dsa/math-and-geometry/max-points-on-a-line/">#149 Max Points on a Line</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>group pairs by (x1+x2, y1+y2, len²); area = |ac| · |bc|.</p></div></div>
