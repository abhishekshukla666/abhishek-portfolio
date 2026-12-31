---
{
 "title": "Pow(x, n)",
 "lc": 50,
 "difficulty": "Medium",
 "tags": [
  "Recursion",
  "Fast power"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Recursion basics",
 "weight": 1,
 "technique": "xⁿ = (xⁿᐟ²)², halve n each step",
 "description": "Compute xⁿ for a Double x and an integer n (possibly negative).",
 "problem": [
  "Compute xⁿ for a Double x and an integer n (possibly negative).",
  "Multiplying x by itself n times is too slow for n ≈ 2³¹. Squaring halves the exponent: x⁸ = ((x²)²)², just 3 multiplications."
 ],
 "constraints": [
  "−100 &lt; x &lt; 100; −2³¹ ≤ n ≤ 2³¹ − 1.",
  "Negative n → 1 / x⁻ⁿ."
 ],
 "example": "x = 2.0, n = 10  → 1024.0\nx = 2.1, n = 3   → 9.261\nx = 2.0, n = -2  → 0.25",
 "exampleNote": "2⁻² = 1 / 2² = 0.25.",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Subsets",
  "url": "/notes/dsa/backtracking/subsets/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Multiply |n| times" time="O(|n|)" space="O(1)" >}}
<p><b>Idea.</b> the definition: x · x · … · x.</p>

<ol><li>Multiply |n| times; invert if n &lt; 0.</li></ol>

```swift
func myPow(_ x: Double, _ n: Int) -> Double {
    var result = 1.0
    for _ in 0..<abs(n) { result *= x }
    return n < 0 ? 1 / result : result
}
```

<p class="dsa-note">2 · 10⁹ multiplications: times out.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Recursive halving" time="O(log n)" space="O(log n) stack" >}}
<p><b>Idea.</b> xⁿ = (xⁿᐟ²)² when n is even, and (xⁿᐟ²)² · x when odd. Compute the half once and square it.</p>

<ol><li>n &lt; 0 → 1 / myPow(x, −n).</li><li>n == 0 → 1.</li><li>half = myPow(x, n / 2); combine.</li></ol>

```swift
func myPow(_ x: Double, _ n: Int) -> Double {
    if n < 0 { return 1 / myPow(x, -n) }
    if n == 0 { return 1 }
    let half = myPow(x, n / 2)  // computed once
    return n % 2 == 0 ? half * half : half * half * x
}
```

<p class="dsa-note">Calling myPow(x, n / 2) twice instead of once would make it O(n) again.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Iterative binary exponentiation" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> write n in binary. Square the base each step; multiply it into the result whenever the current bit of n is 1.</p>

<ol><li>base = n &lt; 0 ? 1 / x : x; e = |n|.</li><li>e odd → result *= base.</li><li>base *= base; e &gt;&gt;= 1.</li></ol>

```swift
func myPow(_ x: Double, _ n: Int) -> Double {
    var base = n < 0 ? 1 / x : x, e = abs(n), result = 1.0
    while e > 0 {
        if e & 1 == 1 { result *= base }  // this bit is set
        base *= base
        e >>= 1
    }
    return result
}
```

<p class="dsa-note">Swift's Int is 64-bit, so −Int32.min doesn't overflow.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">x = 2, n = 10 (binary 1010) · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>e (binary)</th><th>Bit</th><th>result</th><th>base after</th></tr></thead><tbody><tr><td>1010</td><td>0</td><td>1</td><td>4</td></tr><tr><td>101</td><td>1</td><td>4</td><td>16</td></tr><tr><td>10</td><td>0</td><td>4</td><td>256</td></tr><tr class="hit"><td>1</td><td>1</td><td>1024</td><td>… → 1024 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Loop</td><td>O(|n|)</td><td>O(1)</td><td>Too slow</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Recursion</td><td>O(log n)</td><td>O(log n)</td><td>Clear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Binary exponentiation</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Huge exponent (or repeated application) → <b>square and halve</b>: O(log n).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 0 · negative n · n = Int32.min · x = 0 with n ≥ 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#372 Super Pow · <a href="/notes/dsa/math-and-geometry/count-good-numbers/">#1922 Count Good Numbers</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/fibonacci-number/">#509 Fibonacci Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>while e &gt; 0 { if e odd, result *= base; base *= base; e /= 2 }.</p></div></div>
