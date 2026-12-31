---
{
 "title": "Number of Ways to Paint N × 3 Grid",
 "lc": 1411,
 "difficulty": "Hard",
 "tags": [
  "DP over row patterns",
  "Counting"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "More 1-D DP",
 "weight": 11,
 "technique": "Two row shapes: ABA and ABC",
 "description": "Paint an n × 3 grid with three colours so that no two adjacent cells (horizontally or vertically) share a colour. Return the number of ways modulo 10⁹ + 7.",
 "problem": [
  "Paint an n × 3 grid with three colours so that no two adjacent cells (horizontally or vertically) share a colour. Return the number of ways modulo 10⁹ + 7.",
  "A valid row is one of 12 colourings. DP over rows: ways for each row pattern = sum over compatible patterns of the row above. Better still, the 12 patterns split into 6 of shape ABA and 6 of shape ABC, and the transition counts between shapes are fixed."
 ],
 "constraints": [
  "1 ≤ n ≤ 5000."
 ],
 "example": "n = 1 → 12\nn = 2 → 54\nn = 5000 → 30228214",
 "exampleNote": "Each row is ABA-type (like 1 2 1) or ABC-type (like 1 2 3).",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Frog Jump",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/frog-jump/"
 },
 "next": {
  "title": "Jump Game VI",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/jump-game-vi/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DP over the 12 row patterns" time="O(n · 144)" space="O(144)" >}}
<p><b>Idea.</b> list the 12 valid rows and which pairs can stack (no column repeats). ways[i] for the next row = sum of ways[j] over compatible j.</p>

<ol><li>Build patterns and a 12 × 12 fits table.</li><li>ways = all 1s for the first row.</li><li>n − 1 times: ways[i] = Σ ways[j] where fits[j][i].</li></ol>

```swift
func numOfWays(_ n: Int) -> Int {
    let mod = 1_000_000_007
    var pats: [[Int]] = []  // the 12 valid rows
    for a in 0..<3 {
        for b in 0..<3 where b != a {
            for c in 0..<3 where c != b { pats.append([a, b, c]) }
        }
    }
    let fits = pats.map { p in
        pats.map { q in (0..<3).allSatisfy { p[$0] != q[$0] } }
    }
    var ways = [Int](repeating: 1, count: 12)
    for _ in 1..<n {
        ways = (0..<12).map { i in
            (0..<12).filter { fits[$0][i] }
                .reduce(0) { ($0 + ways[$1]) % mod }
        }
    }
    return ways.reduce(0) { ($0 + $1) % mod }
}
```

<p class="dsa-note">Generalises to other widths (with more patterns).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two counters: ABA and ABC rows" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> below an ABA row fit 3 ABA and 2 ABC rows; below an ABC row fit 2 ABA and 2 ABC rows. So aba′ = 3·aba + 2·abc and abc′ = 2·aba + 2·abc.</p>

<ol><li>aba = abc = 6 for the first row.</li><li>n − 1 times apply the recurrence mod 10⁹ + 7.</li><li>Return aba + abc.</li></ol>

```swift
func numOfWays(_ n: Int) -> Int {
    let mod = 1_000_000_007
    var aba = 6, abc = 6  // rows like 0 1 0 / like 0 1 2
    for _ in 1..<n {
        (aba, abc) = ((3 * aba + 2 * abc) % mod,
                      (2 * aba + 2 * abc) % mod)
    }
    return (aba + abc) % mod
}
```

<p class="dsa-note">The counts can be checked by listing the 12 patterns once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>aba</th><th>abc</th><th>Total</th></tr></thead><tbody><tr><td>1</td><td>6</td><td>6</td><td>12</td></tr><tr><td>2</td><td>3·6 + 2·6 = 30</td><td>2·6 + 2·6 = 24</td><td>54</td></tr><tr class="hit"><td>3</td><td>3·30 + 2·24 = 138</td><td>2·30 + 2·24 = 108</td><td>246 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>12 patterns</td><td>O(144 · n)</td><td>O(144)</td><td>Any width</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>ABA / ABC</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count colourings of a narrow grid row by row → <b>DP over row patterns</b>; group equivalent patterns.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 12 · reduce mod at every step · large n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/painting-a-grid-with-three-different-colors/">#1931 Painting a Grid With Three Different Colors</a> · #276 Paint Fence · <a href="/notes/dsa/grid-dp/paint-house/">#256 Paint House</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>aba′ = 3aba + 2abc, abc′ = 2aba + 2abc; start 6, 6.</p></div></div>
