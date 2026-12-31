---
{
 "title": "Count Primes",
 "lc": 204,
 "difficulty": "Medium",
 "tags": [
  "Sieve of Eratosthenes"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Number properties",
 "weight": 11,
 "technique": "Cross out multiples of each prime, starting at p²",
 "description": "Return the number of primes strictly less than n.",
 "problem": [
  "Return the number of primes strictly less than n.",
  "Testing every number separately repeats the same divisions. The sieve marks all composites at once: for each prime p, cross out p², p² + p, … Starting at p² is enough because smaller multiples k·p (k &lt; p) were already crossed out by k's prime factors. Stop once p² ≥ n."
 ],
 "constraints": [
  "0 ≤ n ≤ 5 · 10⁶."
 ],
 "example": "10 → 4\n0 → 0\n1 → 0",
 "exampleNote": "2, 3, 5, 7.",
 "approachCount": 2,
 "best": {
  "time": "O(n log log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Ugly Number II",
  "url": "/notes/dsa/math-and-geometry/ugly-number-ii/"
 },
 "next": {
  "title": "Count Good Numbers",
  "url": "/notes/dsa/math-and-geometry/count-good-numbers/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Trial division for each number" time="O(n√n)" space="O(1)" >}}
<p><b>Idea.</b> x is prime if no d with d² ≤ x divides it.</p>

<ol><li>For x in 2 ..&lt; n.</li><li>Check divisors up to √x.</li><li>Count the primes.</li></ol>

```swift
func countPrimes(_ n: Int) -> Int {
    func isPrime(_ x: Int) -> Bool {
        var d = 2
        while d * d <= x {
            if x % d == 0 { return false }
            d += 1
        }
        return true
    }
    return n < 3 ? 0 : (2..<n).filter(isPrime).count
}
```

<p class="dsa-note">About 10¹⁰ operations at n = 5 · 10⁶.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sieve of Eratosthenes" time="O(n log log n)" space="O(n)" >}}
<p><b>Idea.</b> one Boolean per number; every still-unmarked p with p² &lt; n is prime and crosses out its multiples from p².</p>

<ol><li>isPrime = true for 2 ..&lt; n.</li><li>For p while p² &lt; n: if isPrime[p], mark p², p² + p, ….</li><li>Count the trues.</li></ol>

```swift
func countPrimes(_ n: Int) -> Int {
    if n < 3 { return 0 }
    var isPrime = [Bool](repeating: true, count: n)
    isPrime[0] = false
    isPrime[1] = false
    var p = 2
    while p * p < n {
        if isPrime[p] {
            for m in stride(from: p * p, to: n, by: p) {
                isPrime[m] = false  // smaller multiples already done
            }
        }
        p += 1
    }
    return isPrime.filter { $0 }.count
}
```

<p class="dsa-note">The classic answer; a bit array would save memory.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 20 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>p</th><th>Crossed out</th></tr></thead><tbody><tr><td>2</td><td>4 6 8 10 12 14 16 18</td></tr><tr><td>3</td><td>9 (12) 15 (18)</td></tr><tr><td>4</td><td>not prime, skip</td></tr><tr><td>5</td><td>25 ≥ 20, stop</td></tr><tr class="hit"><td>left</td><td>2 3 5 7 11 13 17 19 → 8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Trial division</td><td>O(n√n)</td><td>O(1)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sieve</td><td>O(n log log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Many prime questions <b>up to n</b> → sieve once, then look up.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n ≤ 2 → 0 · "less than n" excludes n itself · large n memory.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/math-and-geometry/ugly-number/">#263 Ugly Number</a> · #2523 Closest Prime Numbers in Range · <a href="/notes/dsa/math-and-geometry/factorial-trailing-zeroes/">#172 Factorial Trailing Zeroes</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>for p while p² &lt; n: if prime, cross out p², p² + p, …</p></div></div>
