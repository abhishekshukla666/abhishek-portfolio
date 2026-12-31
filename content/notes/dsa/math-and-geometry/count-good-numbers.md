---
{
 "title": "Count Good Numbers",
 "lc": 1922,
 "difficulty": "Medium",
 "tags": [
  "Fast exponentiation",
  "Modular arithmetic"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "blue",
 "subtopic": "Number properties",
 "weight": 12,
 "technique": "5^(even slots) · 4^(odd slots) mod 10⁹ + 7",
 "description": "A digit string is good if digits at even indices are even (0, 2, 4, 6, 8) and digits at odd indices are prime (2, 3, 5, 7). Return the number of good strin",
 "problem": [
  "A digit string is good if digits at even indices are even (0, 2, 4, 6, 8) and digits at odd indices are prime (2, 3, 5, 7). Return the number of good strings of length n, modulo 10⁹ + 7.",
  "Positions are independent: ⌈n/2⌉ even positions with 5 choices and ⌊n/2⌋ odd positions with 4 choices. The answer is 5^⌈n/2⌉ · 4^⌊n/2⌋. Since n reaches 10¹⁵, compute the powers by repeated squaring."
 ],
 "constraints": [
  "1 ≤ n ≤ 10¹⁵."
 ],
 "example": "n = 1 → 5\nn = 4 → 400\nn = 50 → 564908303",
 "exampleNote": "n = 4: 5 · 4 · 5 · 4.",
 "approachCount": 2,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Count Primes",
  "url": "/notes/dsa/math-and-geometry/count-primes/"
 },
 "next": {
  "title": "Valid Square",
  "url": "/notes/dsa/math-and-geometry/valid-square/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Multiply slot by slot" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> walk the positions multiplying 5 or 4, taking the remainder each time.</p>

<ol><li>r = 1.</li><li>Even index × 5, odd × 4, mod 10⁹ + 7.</li></ol>

```swift
func countGoodNumbers(_ n: Int) -> Int {
    let mod = 1_000_000_007
    var r = 1
    for i in 0..<n {
        r = r * (i % 2 == 0 ? 5 : 4) % mod  // even slot: 5 choices
    }
    return r
}
```

<p class="dsa-note">10¹⁵ steps: far too slow, but obviously correct.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Fast power" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> bᵉ: square b and halve e each step; multiply into the result when the low bit of e is 1.</p>

<ol><li>pow(5, (n + 1) / 2) · pow(4, n / 2).</li><li>pow: while e &gt; 0, use the low bit, square, shift.</li><li>Reduce mod at every multiplication.</li></ol>

```swift
func countGoodNumbers(_ n: Int) -> Int {
    let mod = 1_000_000_007
    func power(_ b: Int, _ e: Int) -> Int {
        var b = b % mod, e = e, r = 1
        while e > 0 {
            if e & 1 == 1 { r = r * b % mod }  // use this bit
            b = b * b % mod
            e >>= 1
        }
        return r
    }
    return power(5, (n + 1) / 2) * power(4, n / 2) % mod
}
```

<p class="dsa-note">Products stay below (10⁹)², which fits in Int64.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">power(5, 5) inside n = 10 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>e (binary)</th><th>Low bit</th><th>r</th><th>b</th></tr></thead><tbody><tr><td>101</td><td>1</td><td>5</td><td>25</td></tr><tr><td>10</td><td>0</td><td>5</td><td>625</td></tr><tr class="hit"><td>1</td><td>1</td><td>3125 ✓</td><td>…</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Slot loop</td><td>O(n)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Fast power</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Counting with <b>independent positions</b> and huge n → product of choices via modular fast power.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 5 · odd n has one extra even slot · reduce mod after every multiply.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/pow-x-n/">#50 Pow(x, n)</a> · #372 Super Pow · #1012 Numbers With Repeated Digits</p></div><div class="tk hue-green"><span class="num">In one line</span><p>5^⌈n/2⌉ · 4^⌊n/2⌋ with square-and-multiply.</p></div></div>
