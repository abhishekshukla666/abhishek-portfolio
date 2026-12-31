---
{
 "title": "Perfect Squares",
 "lc": 279,
 "difficulty": "Medium",
 "tags": [
  "Unbounded knapsack",
  "BFS",
  "Math"
 ],
 "chapter": "Knapsack",
 "chapterNum": "27",
 "chapterSlug": "knapsack",
 "hue": "coral",
 "subtopic": "Unbounded knapsack",
 "weight": 8,
 "technique": "Coin Change with coins 1, 4, 9, 16, …",
 "description": "Return the least number of perfect squares (1, 4, 9, 16, …) that sum to n.",
 "problem": [
  "Return the least number of perfect squares (1, 4, 9, 16, …) that sum to n.",
  "This is Coin Change where the coins are the squares ≤ n, so dp[i] = 1 + min dp[i − j²]. A number theory fact makes it O(√n): every n is a sum of at most four squares, and exactly four only when n = 4ᵃ(8b + 7)."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴."
 ],
 "example": "n = 12 → 3\nn = 13 → 2",
 "exampleNote": "12 = 4 + 4 + 4; 13 = 4 + 9.",
 "approachCount": 3,
 "best": {
  "time": "O(√n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Coin Change II",
  "url": "/notes/dsa/knapsack/coin-change-ii/"
 },
 "next": {
  "title": "Minimum Cost For Tickets",
  "url": "/notes/dsa/knapsack/minimum-cost-for-tickets/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Unbounded knapsack table" time="O(n√n)" space="O(n)" >}}
<p><b>Idea.</b> dp[i] = fewest squares for i; the last square used is j² for some j.</p>

<ol><li>dp[0] = 0.</li><li>dp[i] = min over j² ≤ i of dp[i − j²] + 1.</li><li>Return dp[n].</li></ol>

```swift
func numSquares(_ n: Int) -> Int {
    var dp = [Int](repeating: Int.max, count: n + 1)
    dp[0] = 0
    for i in 1...n {
        var j = 1
        while j * j <= i {
            dp[i] = min(dp[i], dp[i - j * j] + 1)
            j += 1
        }
    }
    return dp[n]
}
```

<p class="dsa-note">Same shape as Coin Change.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="BFS by number of squares" time="O(n√n)" space="O(n)" >}}
<p><b>Idea.</b> start at n; each level subtracts one square. The first level reaching 0 is the answer.</p>

<ol><li>level = 0, frontier = [n].</li><li>Subtract every square; hitting exactly a square returns level + 1.</li><li>Skip remainders already seen.</li></ol>

```swift
func numSquares(_ n: Int) -> Int {
    let sq = (1...n).lazy.map { $0 * $0 }.prefix { $0 <= n }
    var seen: Set<Int> = [n], cur = [n], level = 0
    while true {
        level += 1
        var next: [Int] = []
        for x in cur {
            for s in sq where s <= x {
                if s == x { return level }
                if seen.insert(x - s).inserted { next.append(x - s) }
            }
        }
        cur = next
    }
}
```

<p class="dsa-note">Usually stops after a few levels.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Four-square theorem" time="O(√n)" space="O(1)" >}}
<p><b>Idea.</b> Lagrange: the answer is ≤ 4. It's 1 if n is a square; 4 if n = 4ᵃ(8b + 7) (Legendre); 2 if n − j² is a square for some j; otherwise 3.</p>

<ol><li>Square → 1.</li><li>Strip factors of 4; remainder ≡ 7 mod 8 → 4.</li><li>Try j: n − j² square → 2.</li><li>Else 3.</li></ol>

```swift
func numSquares(_ n: Int) -> Int {
    func isSquare(_ x: Int) -> Bool {
        let r = Int(Double(x).squareRoot())
        return r * r == x
    }
    if isSquare(n) { return 1 }
    var m = n
    while m % 4 == 0 { m /= 4 }
    if m % 8 == 7 { return 4 }  // Legendre's form
    var j = 1
    while j * j <= n {
        if isSquare(n - j * j) { return 2 }
        j += 1
    }
    return 3
}
```

<p class="dsa-note">Worth knowing; the DP is the expected real-world answer.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 12 · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th></tr></thead><tbody><tr class="hit"><td>dp</td><td class=mono>1</td><td class=mono>2</td><td class=mono>3</td><td class=mono>1</td><td class=mono>2</td><td class=mono>3</td><td class=mono>4</td><td class=mono>2</td><td class=mono>1</td><td class=mono>2</td><td class=mono>3</td><td class=mono>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">dp[12] = 1 + min(dp[11], dp[8], dp[3]) = 1 + 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Knapsack table</td><td>O(n√n)</td><td>O(n)</td><td>Best general choice</td></tr><tr><td><span class="dsa-dot hue-amber"></span>BFS</td><td>O(n√n)</td><td>O(n)</td><td>Early stop</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Four-square math</td><td>O(√n)</td><td>O(1)</td><td>Fastest</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fewest pieces from an <b>infinite set of sizes</b> (squares, coins) → unbounded knapsack min.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n a perfect square → 1 · n = 7 → 4 · n = 1 → 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/coin-change/">#322 Coin Change</a> · <a href="/notes/dsa/math-and-geometry/count-primes/">#204 Count Primes</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/integer-break/">#343 Integer Break</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[i] = min(dp[i − j²]) + 1; math: 1, 4 (4ᵃ(8b + 7)), 2, else 3.</p></div></div>
