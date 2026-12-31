---
{
 "title": "Ugly Number",
 "lc": 263,
 "difficulty": "Easy",
 "tags": [
  "Math",
  "Prime factors"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Number properties",
 "weight": 9,
 "technique": "Divide out 2, 3 and 5; ugly iff 1 remains",
 "description": "An ugly number is a positive integer whose only prime factors are 2, 3 and 5. Return true if n is ugly.",
 "problem": [
  "An ugly number is a positive integer whose only prime factors are 2, 3 and 5. Return true if n is ugly.",
  "Remove every factor 2, then 3, then 5. If anything other than 1 is left, it has another prime factor. Zero and negatives are not ugly."
 ],
 "constraints": [
  "−2³¹ ≤ n ≤ 2³¹ − 1."
 ],
 "example": "6 → true\n1 → true\n14 → false",
 "exampleNote": "1 has no prime factors, so it counts. 14 = 2 · 7.",
 "approachCount": 2,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Factorial Trailing Zeroes",
  "url": "/notes/dsa/math-and-geometry/factorial-trailing-zeroes/"
 },
 "next": {
  "title": "Ugly Number II",
  "url": "/notes/dsa/math-and-geometry/ugly-number-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every prime factor" time="O(√n)" space="O(1)" >}}
<p><b>Idea.</b> factor n by trial division and reject if any prime factor exceeds 5.</p>

<ol><li>n ≤ 0 → false.</li><li>For d = 2, 3, …, d² ≤ n: divide out d; d &gt; 5 → false.</li><li>Leftover n &gt; 5 → false.</li></ol>

```swift
func isUgly(_ n: Int) -> Bool {
    if n <= 0 { return false }
    var n = n, d = 2
    while d * d <= n {
        while n % d == 0 {
            if d > 5 { return false }  // a bigger prime factor
            n /= d
        }
        d += 1
    }
    return n <= 5  // leftover is 1 or a prime
}
```

<p class="dsa-note">Works for any "allowed primes" set.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Divide out 2, 3, 5" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> only three divisors matter.</p>

<ol><li>n ≤ 0 → false.</li><li>For p in [2, 3, 5]: while divisible, divide.</li><li>Return n == 1.</li></ol>

```swift
func isUgly(_ n: Int) -> Bool {
    if n <= 0 { return false }
    var n = n
    for p in [2, 3, 5] {
        while n % p == 0 { n /= p }
    }
    return n == 1
}
```

<p class="dsa-note">Each division at least halves n.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 300 and 14 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>n</th><th>After 2s</th><th>After 3s</th><th>After 5s</th><th>Ugly?</th></tr></thead><tbody><tr class="hit"><td>300</td><td>75</td><td>25</td><td>1</td><td>yes ✓</td></tr><tr><td>14</td><td>7</td><td>7</td><td>7</td><td>no</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Trial division</td><td>O(√n)</td><td>O(1)</td><td>Any prime set</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Divide 2, 3, 5</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Is n built only from <b>a few given primes</b> → divide them out and check for 1.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>0 and negatives → false · 1 → true · a large prime → false.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/math-and-geometry/ugly-number-ii/">#264 Ugly Number II</a> · #313 Super Ugly Number · #1201 Ugly Number III</p></div><div class="tk hue-green"><span class="num">In one line</span><p>for p in 2, 3, 5: while n % p == 0: n /= p; return n == 1.</p></div></div>
