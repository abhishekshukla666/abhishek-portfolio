---
{
 "title": "Factorial Trailing Zeroes",
 "lc": 172,
 "difficulty": "Medium",
 "tags": [
  "Math",
  "Prime factors"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Number basics",
 "weight": 8,
 "technique": "Count factors of 5: n/5 + n/25 + n/125 + …",
 "description": "Return the number of trailing zeros in n!.",
 "problem": [
  "Return the number of trailing zeros in n!.",
  "Each trailing zero is a factor 10 = 2 · 5. Factors of 2 are far more common than 5s, so count the 5s. Every multiple of 5 gives one, every multiple of 25 one more, every multiple of 125 another, and so on."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴. Follow-up: O(log n)."
 ],
 "example": "3 → 0\n5 → 1\n25 → 6",
 "exampleNote": "25! has 5, 10, 15, 20 (one 5 each) and 25 (two).",
 "approachCount": 2,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Multiply Strings",
  "url": "/notes/dsa/math-and-geometry/multiply-strings/"
 },
 "next": {
  "title": "Ugly Number",
  "url": "/notes/dsa/math-and-geometry/ugly-number/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count 5s in each multiple of 5" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> for every multiple of 5 up to n, divide out 5s and count them.</p>

<ol><li>For i = 5, 10, … ≤ n.</li><li>While i % 5 == 0: count, i /= 5.</li></ol>

```swift
func trailingZeroes(_ n: Int) -> Int {
    var count = 0
    for i in stride(from: 5, through: n, by: 5) {
        var x = i
        while x % 5 == 0 {  // each factor 5 pairs with a 2
            count += 1
            x /= 5
        }
    }
    return count
}
```

<p class="dsa-note">Computing n! itself overflows almost immediately.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sum of n / 5ᵏ" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> ⌊n/5⌋ multiples of 5, ⌊n/25⌋ of 25 (each adds one more), … Dividing n by 5 repeatedly adds all of them.</p>

<ol><li>n /= 5; count += n.</li><li>Repeat until n is 0.</li></ol>

```swift
func trailingZeroes(_ n: Int) -> Int {
    var n = n, count = 0
    while n > 0 {
        n /= 5
        count += n  // multiples of 5, 25, 125, …
    }
    return count
}
```

<p class="dsa-note">Legendre's formula for the exponent of 5 in n!.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 100 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>n after / 5</th><th>count</th></tr></thead><tbody><tr><td>20</td><td>20</td></tr><tr><td>4</td><td>24</td></tr><tr class="hit"><td>0</td><td>24 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Per multiple</td><td>O(n)</td><td>O(1)</td><td>Shows the idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sum n / 5ᵏ</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Trailing zeros or a prime's power in <b>n!</b> → Legendre: Σ ⌊n / pᵏ⌋.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 0 → 0 · n &lt; 5 → 0 · powers of 5 add extra.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#793 Preimage Size of Factorial Zeroes · <a href="/notes/dsa/math-and-geometry/count-primes/">#204 Count Primes</a> · <a href="/notes/dsa/math-and-geometry/ugly-number/">#263 Ugly Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>while n &gt; 0: n /= 5; count += n.</p></div></div>
