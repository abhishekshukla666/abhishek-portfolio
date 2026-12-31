---
{
 "title": "Increment Submatrices by One",
 "lc": 2536,
 "difficulty": "Medium",
 "tags": [
  "2D difference array",
  "Inclusion–exclusion"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Difference array",
 "weight": 12,
 "technique": "Four corners, then 2D prefix",
 "description": "Start with an n × n zero matrix. Each query [r1, c1, r2, c2] adds 1 to every cell in that rectangle. Return the matrix.",
 "problem": [
  "Start with an n × n zero matrix. Each query [r1, c1, r2, c2] adds 1 to every cell in that rectangle. Return the matrix.",
  "Range Addition in two dimensions: mark the rectangle's four corners with +1 / −1 so that a 2D running sum spreads the +1 over exactly that rectangle."
 ],
 "constraints": [
  "1 ≤ n ≤ 500; 1 ≤ queries ≤ 10⁴."
 ],
 "example": "n = 3\nqueries = [[1, 1, 2, 2], [0, 0, 1, 1]]\n→ [[1, 1, 0],\n   [1, 2, 1],\n   [0, 1, 1]]",
 "exampleNote": "Cell (1, 1) is in both rectangles.",
 "approachCount": 3,
 "best": {
  "time": "O(q + n²)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Car Pooling",
  "url": "/notes/dsa/prefix-sum/car-pooling/"
 },
 "next": {
  "title": "Range Sum Query 2D - Immutable",
  "url": "/notes/dsa/prefix-sum/range-sum-query-2d-immutable/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Fill every rectangle" time="O(q · n²)" space="O(1) extra" >}}
<p><b>Idea.</b> loop over each query's cells and add 1.</p>

<ol><li>For each query, two nested loops.</li></ol>

```swift
func rangeAddQueries(_ n: Int, _ queries: [[Int]]) -> [[Int]] {
    var m = Array(repeating: [Int](repeating: 0, count: n), count: n)
    for q in queries {
        for r in q[0]...q[2] {
            for c in q[1]...q[3] { m[r][c] += 1 }
        }
    }
    return m
}
```

<p class="dsa-note">Up to 2.5 × 10⁹ steps.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="A difference array per row" time="O(q · n + n²)" space="O(n²)" >}}
<p><b>Idea.</b> for each row in the rectangle, mark +1 at c1 and −1 at c2 + 1; then prefix-sum each row.</p>

<ol><li>Each query touches its rows twice.</li><li>Running sum along each row.</li></ol>

```swift
func rangeAddQueries(_ n: Int, _ queries: [[Int]]) -> [[Int]] {
    var d = Array(repeating: [Int](repeating: 0, count: n + 1),
                  count: n)
    for q in queries {
        for r in q[0]...q[2] {
            d[r][q[1]] += 1
            d[r][q[3] + 1] -= 1
        }
    }
    return d.map { row in
        var running = 0
        return row.dropLast().map { running += $0; return running }
    }
}
```

<p class="dsa-note">One dimension solved with difference arrays.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="2D difference array" time="O(q + n²)" space="O(n²)" >}}
<p><b>Idea.</b> mark the four corners: +1 at (r1, c1), −1 at (r1, c2 + 1) and (r2 + 1, c1), +1 at (r2 + 1, c2 + 1). A 2D prefix sum then adds 1 exactly inside the rectangle.</p>

<ol><li>Four updates per query.</li><li>d[r][c] += up + left − diagonal.</li><li>Return the n × n corner.</li></ol>

```swift
func rangeAddQueries(_ n: Int, _ queries: [[Int]]) -> [[Int]] {
    var d = Array(repeating: [Int](repeating: 0, count: n + 1),
                  count: n + 1)
    for q in queries {
        let (r1, c1, r2, c2) = (q[0], q[1], q[2], q[3])
        d[r1][c1] += 1
        d[r1][c2 + 1] -= 1
        d[r2 + 1][c1] -= 1
        d[r2 + 1][c2 + 1] += 1  // add back the double-cancel
    }
    for r in 0..<n {
        for c in 0..<n {
            if r > 0 { d[r][c] += d[r - 1][c] }
            if c > 0 { d[r][c] += d[r][c - 1] }
            if r > 0 && c > 0 { d[r][c] -= d[r - 1][c - 1] }
        }
    }
    return (0..<n).map { Array(d[$0][..<n]) }
}
```

<p class="dsa-note">Each query is O(1).</p><p class="dsa-why"><b>Why +1 at the far corner?</b> The two −1 marks both cancel the region below-right of (r2 + 1, c2 + 1), so it would end up at −1. The fourth corner adds it back: inclusion–exclusion.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 3, queries = [[1, 1, 2, 2], [0, 0, 1, 1]] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Stage</th><th>Matrix (rows)</th></tr></thead><tbody><tr><td>Corner marks</td><td class=mono>[1, 0, −1, 0] · [0, 1, 0, −1] · [−1, 0, 1, 0] · [0, −1, 0, 1]</td></tr><tr class="hit"><td>After 2D prefix sum</td><td class=mono>[1, 1, 0] · [1, 2, 1] · [0, 1, 1] ✓</td></tr></tbody></table></div>

<p class="dsa-note">The 4 × 4 mark grid has one spare row and column for r2 + 1 and c2 + 1.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Fill rectangles</td><td>O(q · n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Row differences</td><td>O(q · n + n²)</td><td>O(n²)</td><td>Halfway</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>2D difference</td><td>O(q + n²)</td><td>O(n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Many <b>rectangle updates</b> on a grid → 2D difference array (four corners) + 2D prefix sum.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Rectangles touching the last row/column (spare row and column) · single cells · full-grid updates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/range-addition/">#370 Range Addition</a> · <a href="/notes/dsa/prefix-sum/range-sum-query-2d-immutable/">#304 Range Sum Query 2D - Immutable</a> · #2132 Stamping the Grid</p></div><div class="tk hue-green"><span class="num">In one line</span><p>+1 (r1, c1), −1 (r1, c2+1), −1 (r2+1, c1), +1 (r2+1, c2+1); then d += up + left − diagonal.</p></div></div>
