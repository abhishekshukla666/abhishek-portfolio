---
{
 "title": "Soup Servings",
 "lc": 808,
 "difficulty": "Medium",
 "tags": [
  "Probability DP",
  "Memoisation"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Probability DP",
 "weight": 17,
 "technique": "Units of 25 ml, and a cut-off for large n",
 "description": "Soups A and B start with n ml each. Each turn, with probability 1/4, serve (100, 0), (75, 25), (50, 50) or (25, 75) ml of (A, B), or what is left. Return P",
 "problem": [
  "Soups A and B start with n ml each. Each turn, with probability 1/4, serve (100, 0), (75, 25), (50, 50) or (25, 75) ml of (A, B), or what is left. Return P(A runs out first) + ½ · P(both run out together).",
  "All amounts are multiples of 25, so work in units: four steps (4,0), (3,1), (2,2), (1,3). On average A loses more, so for large n the answer is essentially 1; past about 4800 ml it is within 10⁻⁵ of 1, which is the allowed error."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁹; answers within 10⁻⁵ are accepted."
 ],
 "example": "n = 50 → 0.625\nn = 100 → 0.71875",
 "exampleNote": "n = 50: two units each; (4,0) and (3,1) empty A first, (2,2) empties both, (1,3) empties B.",
 "approachCount": 2,
 "best": {
  "time": "O(m²)",
  "space": "O(m²)"
 },
 "prev": {
  "title": "Knight Probability in Chessboard",
  "url": "/notes/dsa/advanced-dp/knight-probability-in-chessboard/"
 },
 "next": {
  "title": "New 21 Game",
  "url": "/notes/dsa/advanced-dp/new-21-game/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion in 25 ml units" time="O(m²), m = ⌈n / 25⌉ ≤ 192" space="O(m²)" >}}
<p><b>Idea.</b> p(a, b) = ½ if both are empty, 1 if only A is, 0 if only B is, else the average of the four next states.</p>

<ol><li>n ≥ 4800 → 1.</li><li>m = ⌈n / 25⌉.</li><li>Memoise p(a, b) on the four moves.</li></ol>

```swift
func soupServings(_ n: Int) -> Double {
    if n >= 4800 { return 1 }           // within 1e-5 of 1
    let m = (n + 24) / 25               // 25 ml units
    let row = [Double?](repeating: nil, count: m + 1)
    var memo = [[Double?]](repeating: row, count: m + 1)
    func p(_ a: Int, _ b: Int) -> Double {
        if a <= 0 && b <= 0 { return 0.5 }
        if a <= 0 { return 1 }
        if b <= 0 { return 0 }
        if let v = memo[a][b] { return v }
        let v = 0.25 * (p(a - 4, b) + p(a - 3, b - 1)
                        + p(a - 2, b - 2) + p(a - 1, b - 3))
        memo[a][b] = v
        return v
    }
    return p(m, m)
}
```

<p class="dsa-note">The cut-off is what makes 10⁹ manageable.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bottom-up table" time="O(m²)" space="O(m²)" >}}
<p><b>Idea.</b> every move lowers a, so filling rows a = 1, 2, … in order has all needed values ready.</p>

<ol><li>n == 0 → 0.5; n ≥ 4800 → 1.</li><li>at(a, b) handles the empty cases, else reads dp.</li><li>Fill dp[a][b] for a, b in 1…m.</li></ol>

```swift
func soupServings(_ n: Int) -> Double {
    if n == 0 { return 0.5 }
    if n >= 4800 { return 1 }
    let m = (n + 24) / 25
    let row = [Double](repeating: 0, count: m + 1)
    var dp = [[Double]](repeating: row, count: m + 1)
    func at(_ a: Int, _ b: Int) -> Double {
        if a <= 0 && b <= 0 { return 0.5 }
        if a <= 0 { return 1 }
        if b <= 0 { return 0 }
        return dp[a][b]
    }
    for a in 1...m {
        for b in 1...m {
            dp[a][b] = 0.25 * (at(a - 4, b) + at(a - 3, b - 1)
                               + at(a - 2, b - 2) + at(a - 1, b - 3))
        }
    }
    return dp[m][m]
}
```

<p class="dsa-note">No recursion; same table.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 50 → m = 2 · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Move</th><th>Next (a, b)</th><th>Value</th></tr></thead><tbody><tr><td>(4, 0)</td><td>(−2, 2)</td><td>1</td></tr><tr><td>(3, 1)</td><td>(−1, 1)</td><td>1</td></tr><tr><td>(2, 2)</td><td>(0, 0)</td><td>0.5</td></tr><tr><td>(1, 3)</td><td>(1, −1)</td><td>0</td></tr><tr class="hit"><td>average</td><td>—</td><td>2.5 / 4 = 0.625 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo recursion</td><td>O(m²)</td><td>O(m²)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bottom-up</td><td>O(m²)</td><td>O(m²)</td><td>No recursion</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Probability over a <b>random process on amounts</b> with a tolerance → DP on the state, plus a cut-off where the answer stops changing.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 0 → 0.5 · round up to whole units · the threshold is checked, not guessed (1 − p(4800) &lt; 10⁻⁵).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/knight-probability-in-chessboard/">#688 Knight Probability in Chessboard</a> · <a href="/notes/dsa/advanced-dp/new-21-game/">#837 New 21 Game</a> · #1227 Airplane Seat Assignment Probability</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Units of 25; p(a, b) = average of 4 moves; empty cases 0.5 / 1 / 0; n ≥ 4800 → 1.</p></div></div>
