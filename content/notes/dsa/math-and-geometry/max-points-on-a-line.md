---
{
 "title": "Max Points on a Line",
 "lc": 149,
 "difficulty": "Hard",
 "tags": [
  "Geometry",
  "Hash map",
  "GCD"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Geometry",
 "weight": 16,
 "technique": "Fix an anchor; count reduced slopes (dx, dy) / gcd",
 "description": "Given distinct points, return the maximum number of them that lie on one straight line.",
 "problem": [
  "Given distinct points, return the maximum number of them that lie on one straight line.",
  "Fix one point as an anchor. Every other point lies on a line through it described by its direction (dx, dy). Reduce the direction by the gcd and fix its sign so equal lines get equal keys; the most common key, plus the anchor, is the best line through that anchor. Integers avoid floating-point slope errors."
 ],
 "constraints": [
  "1 ≤ n ≤ 300; −10⁴ ≤ coordinates ≤ 10⁴; points are distinct."
 ],
 "example": "[[1,1],[2,2],[3,3]] → 3\n[[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]] → 4",
 "exampleNote": "Second: (3,2), (4,1), (2,3), (1,4) on x + y = 5.",
 "approachCount": 2,
 "best": {
  "time": "O(n² log C)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Minimum Area Rectangle II",
  "url": "/notes/dsa/math-and-geometry/minimum-area-rectangle-ii/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Each pair defines a line; count with cross products" time="O(n³)" space="O(1)" >}}
<p><b>Idea.</b> for points a, b, a third point p is on line ab when the cross product (b − a) × (p − a) is 0.</p>

<ol><li>n ≤ 2 → n.</li><li>For each pair, count points with zero cross product.</li><li>Keep the maximum.</li></ol>

```swift
func maxPoints(_ points: [[Int]]) -> Int {
    let n = points.count
    if n <= 2 { return n }
    var best = 2
    for i in 0..<n {
        for j in i + 1..<n {
            let (a, b) = (points[i], points[j])
            let count = points.filter { p in  // collinear with a, b
                (b[0] - a[0]) * (p[1] - a[1])
                    == (b[1] - a[1]) * (p[0] - a[0])
            }.count
            best = max(best, count)
        }
    }
    return best
}
```

<p class="dsa-note">Exact integer test; 27 million checks at n = 300.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Anchor + slope map" time="O(n² log C)" space="O(n)" >}}
<p><b>Idea.</b> for anchor i, map each later point to its reduced direction. Normalise the sign (dx &gt; 0, or dx = 0 and dy &gt; 0) so opposite directions match.</p>

<ol><li>For each anchor, fresh map.</li><li>g = gcd(|dx|, |dy|); reduce; fix sign; count.</li><li>best = max(best, count + 1).</li></ol>

```swift
func maxPoints(_ points: [[Int]]) -> Int {
    func gcd(_ a: Int, _ b: Int) -> Int { b == 0 ? a : gcd(b, a % b) }
    var best = 1
    for i in points.indices {
        var count: [Int: Int] = [:]
        for j in i + 1..<points.count {
            var dx = points[j][0] - points[i][0]
            var dy = points[j][1] - points[i][1]
            let g = gcd(abs(dx), abs(dy))
            dx /= g; dy /= g
            if dx < 0 || (dx == 0 && dy < 0) { dx = -dx; dy = -dy }
            let key = dx * 100_000 + dy  // |dy| < 50 000
            count[key, default: 0] += 1
            best = max(best, count[key]! + 1)  // + the anchor
        }
    }
    return best
}
```

<p class="dsa-note">Only later points are needed: earlier ones were anchors already.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Anchor</th><th>Slope counts (dx, dy)</th><th>Best + 1</th></tr></thead><tbody><tr><td>(1,1)</td><td>(2,1): 2 · others 1</td><td>3</td></tr><tr class="hit"><td>(3,2)</td><td>(1,−1): 3 · (2,1): 1</td><td>4 ✓</td></tr><tr><td>(5,3), (4,1), …</td><td>at most 2</td><td>≤ 3</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Pairs + cross product</td><td>O(n³)</td><td>O(1)</td><td>Simple, exact</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Anchor + slopes</td><td>O(n² log C)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Collinearity among many points → <b>anchor + reduced (dx, dy)</b> keys; no floating slopes.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n ≤ 2 → n · vertical lines (dx = 0) · negative directions.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1232 Check If It Is a Straight Line · <a href="/notes/dsa/math-and-geometry/minimum-area-rectangle/">#939 Minimum Area Rectangle</a> · #2280 Minimum Lines to Represent a Line Chart</p></div><div class="tk hue-green"><span class="num">In one line</span><p>per anchor: (dx, dy) / gcd, sign-fixed, count; best = max + 1.</p></div></div>
