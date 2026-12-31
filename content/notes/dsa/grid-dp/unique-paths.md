---
{
 "title": "Unique Paths",
 "lc": 62,
 "difficulty": "Medium",
 "tags": [
  "Grid DP",
  "Combinatorics"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 2,
 "technique": "paths(r, c) = paths from above + paths from the left",
 "description": "A robot at the top-left of an m × n grid moves only right or down. Return how many distinct paths reach the bottom-right.",
 "problem": [
  "A robot at the top-left of an m × n grid moves only right or down. Return how many distinct paths reach the bottom-right.",
  "Every path into a cell comes from the cell above or the cell to its left, so paths(r, c) = paths(r − 1, c) + paths(r, c − 1), with the first row and column all 1. Or count directly: a path is m − 1 downs and n − 1 rights in some order, C(m + n − 2, m − 1)."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 100; the answer ≤ 2 · 10⁹."
 ],
 "example": "m = 3, n = 7 → 28\nm = 3, n = 2 → 3",
 "exampleNote": "Second: R↓↓, ↓R↓, ↓↓R.",
 "approachCount": 3,
 "best": {
  "time": "O(min(m, n))",
  "space": "O(1)"
 },
 "prev": {
  "title": "Pascal's Triangle",
  "url": "/notes/dsa/grid-dp/pascals-triangle/"
 },
 "next": {
  "title": "Unique Paths II",
  "url": "/notes/dsa/grid-dp/unique-paths-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised recursion" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> f(r, c) = ways to reach (r, c). Edge cells have exactly one way.</p>

<ol><li>r == 0 or c == 0 → 1.</li><li>Else f(r − 1, c) + f(r, c − 1), cached.</li></ol>

```swift
func uniquePaths(_ m: Int, _ n: Int) -> Int {
    var memo: [Int: Int] = [:]
    func f(_ r: Int, _ c: Int) -> Int {
        if r == 0 || c == 0 { return 1 }  // straight line
        if let v = memo[r * 100 + c] { return v }
        let v = f(r - 1, c) + f(r, c - 1)
        memo[r * 100 + c] = v
        return v
    }
    return f(m - 1, n - 1)
}
```

<p class="dsa-note">Without the memo it's exponential.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="One row" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> dp[c] before the update is "from above"; dp[c − 1] after its update is "from the left".</p>

<ol><li>dp = all 1s (first row).</li><li>Each later row: dp[c] += dp[c − 1].</li><li>Return dp[n − 1].</li></ol>

```swift
func uniquePaths(_ m: Int, _ n: Int) -> Int {
    var dp = [Int](repeating: 1, count: n)  // first row
    for _ in 1..<m {
        for c in 1..<n { dp[c] += dp[c - 1] }  // above + left
    }
    return dp[n - 1]
}
```

<p class="dsa-note">The rolling pattern used across this topic.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Choose the downs" time="O(min(m, n))" space="O(1)" >}}
<p><b>Idea.</b> C(m + n − 2, k) with k = min(m, n) − 1. Multiply and divide step by step so every partial result is an integer.</p>

<ol><li>N = m + n − 2.</li><li>r = r · (N − k + i) / i for i = 1 … k.</li></ol>

```swift
func uniquePaths(_ m: Int, _ n: Int) -> Int {
    let total = m + n - 2, k = min(m, n) - 1
    var r = 1
    for i in stride(from: 1, through: k, by: 1) {
        r = r * (total - k + i) / i  // C(total − k + i, i)
    }
    return r
}
```

<p class="dsa-note">Each partial product is C(N − k + i, i), so the division is exact.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">m = 3, n = 7 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>dp</th></tr></thead><tbody><tr><td>0</td><td>1 1 1 1 1 1 1</td></tr><tr><td>1</td><td>1 2 3 4 5 6 7</td></tr><tr class="hit"><td>2</td><td>1 3 6 10 15 21 28 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(mn)</td><td>O(mn)</td><td>From the recursion</td></tr><tr><td><span class="dsa-dot hue-amber"></span>One row</td><td>O(mn)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Combinatorics</td><td>O(min)</td><td>O(1)</td><td>Fastest</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count <b>right/down paths</b> in a grid → above + left, rolled into one row.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>m = 1 or n = 1 → 1 · the answer can be large: multiply before dividing carefully.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/grid-dp/unique-paths-ii/">#63 Unique Paths II</a> · <a href="/notes/dsa/grid-dp/minimum-path-sum/">#64 Minimum Path Sum</a> · <a href="/notes/dsa/grid-dp/pascals-triangle/">#118 Pascal's Triangle</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp = 1s; for each row: dp[c] += dp[c − 1].</p></div></div>
