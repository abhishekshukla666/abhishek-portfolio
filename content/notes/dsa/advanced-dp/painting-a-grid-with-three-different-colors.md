---
{
 "title": "Painting a Grid With Three Different Colors",
 "lc": 1931,
 "difficulty": "Hard",
 "tags": [
  "Profile DP",
  "Bitmask DP"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Bitmask DP",
 "weight": 11,
 "technique": "States are whole valid columns",
 "description": "Count the ways to colour an m × n grid with three colours so that no two adjacent cells match, modulo 10⁹ + 7.",
 "problem": [
  "Count the ways to colour an m × n grid with three colours so that no two adjacent cells match, modulo 10⁹ + 7.",
  "With m ≤ 5, a column has at most 3 · 2⁴ = 48 valid colourings. A column only interacts with its neighbour: two columns fit if they differ in every row. So count over columns, with the state being the last column's colouring."
 ],
 "constraints": [
  "1 ≤ m ≤ 5; 1 ≤ n ≤ 1000."
 ],
 "example": "m = 1, n = 1 → 3\nm = 1, n = 2 → 6\nm = 5, n = 5 → 580986",
 "exampleNote": "m = 1, n = 2: 3 choices, then 2.",
 "approachCount": 2,
 "best": {
  "time": "O(n · S²), S ≤ 48",
  "space": "O(S²)"
 },
 "prev": {
  "title": "Optimal Account Balancing",
  "url": "/notes/dsa/advanced-dp/optimal-account-balancing/"
 },
 "next": {
  "title": "Shortest Path Visiting All Nodes",
  "url": "/notes/dsa/advanced-dp/shortest-path-visiting-all-nodes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Fill cell by cell (backtracking)" time="O(3^(m·n))" space="O(m · n)" >}}
<p><b>Idea.</b> go column by column, top to bottom, trying every colour that differs from the cell above and the cell to the left.</p>

<ol><li>Cell k: row k % m, column k / m.</li><li>Try colours not equal to the top and left neighbours.</li><li>Count completed grids.</li></ol>

```swift
func colorTheGrid(_ m: Int, _ n: Int) -> Int {
    let row = [Int](repeating: -1, count: n)
    var g = [[Int]](repeating: row, count: m)
    func fill(_ k: Int) -> Int {
        if k == m * n { return 1 }
        let r = k % m, c = k / m        // column by column
        var ways = 0
        for color in 0..<3 {
            if r > 0 && g[r - 1][c] == color { continue }
            if c > 0 && g[r][c - 1] == color { continue }
            g[r][c] = color
            ways = (ways + fill(k + 1)) % 1_000_000_007
        }
        g[r][c] = -1
        return ways
    }
    return fill(0)
}
```

<p class="dsa-note">Only for checking tiny grids.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="DP over valid columns" time="O(n · S²), S ≤ 48" space="O(S²)" >}}
<p><b>Idea.</b> list every valid column, precompute which pairs can stand side by side, then count column by column: ways[b] = sum of ways[a] over compatible a.</p>

<ol><li>Build columns top to bottom, each colour differing from the one above.</li><li>fits[a] = columns differing from a in every row.</li><li>Start with 1 way per column; n − 1 transitions; sum.</li></ol>

```swift
func colorTheGrid(_ m: Int, _ n: Int) -> Int {
    let mod = 1_000_000_007
    var cols: [[Int]] = [[]]            // every valid column
    for _ in 0..<m {
        cols = cols.flatMap { c in
            (0..<3).filter { c.last != $0 }.map { c + [$0] }
        }
    }
    let s = cols.count
    var fits = [[Int]](repeating: [], count: s)
    for a in 0..<s {
        for b in 0..<s
        where zip(cols[a], cols[b]).allSatisfy({ $0 != $1 }) {
            fits[a].append(b)
        }
    }
    var ways = [Int](repeating: 1, count: s)
    for _ in 1..<n {
        var next = [Int](repeating: 0, count: s)
        for a in 0..<s {
            for b in fits[a] { next[b] = (next[b] + ways[a]) % mod }
        }
        ways = next
    }
    return ways.reduce(0) { ($0 + $1) % mod }
}
```

<p class="dsa-note">A matrix power would make n huge feasible; not needed for n ≤ 1000.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">m = 1, n = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Columns</th><th>ways</th></tr></thead><tbody><tr><td>valid columns</td><td>[0], [1], [2]</td><td>1, 1, 1</td></tr><tr><td>fits</td><td>each fits the other two</td><td>—</td></tr><tr class="hit"><td>column 2</td><td>2 + 2 + 2</td><td>6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Cell by cell</td><td>O(3^(mn))</td><td>O(mn)</td><td>Checking only</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Column-state DP</td><td>O(n·S²)</td><td>O(S²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count fillings of a <b>narrow grid</b> with local rules → the state is a whole column (row); precompute which states can be neighbours.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>m = 1 → 3 · 2ⁿ⁻¹ · n = 1 → number of valid columns · take the modulus at every addition.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/number-of-ways-to-paint-n-3-grid/">#1411 Number of Ways to Paint N × 3 Grid</a> · #1659 Maximize Grid Happiness · #935 Knight Dialer</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Enumerate valid columns; fits = differ in every row; ways[b] = Σ ways[a] over fits; n − 1 rounds.</p></div></div>
