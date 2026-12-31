---
{
 "title": "Math and Geometry",
 "layout": "dsa-chapter",
 "chapterNum": "34",
 "hue": "coral",
 "lead": "Math problems reward knowing a few tools well: <b>digit peeling</b> with % 10 and / 10, <b>carries</b> on digit arrays, <b>gcd</b> (Euclid), <b>prime factors</b> and the sieve, and <b>fast power</b> under a modulus. Geometry problems on integer points stay exact by using <b>squared distances</b>, cross products and gcd-reduced directions instead of square roots and floating slopes. <code>Heap&lt;T&gt;</code> is the struct from chapter 19.",
 "subtopics": [
  {
   "name": "Number basics",
   "id": "number-basics",
   "count": 8
  },
  {
   "name": "Number properties",
   "id": "number-properties",
   "count": 4
  },
  {
   "name": "Geometry",
   "id": "geometry",
   "count": 4
  }
 ],
 "count": 16,
 "description": "Math problems reward knowing a few tools well: digit peeling with % 10 and / 10, carries on digit arrays, gcd (Euclid), prime factors and the sieve, and fa",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Number basics" id="number-basics" ids="palindrome-number,plus-one,roman-to-integer,excel-sheet-column-title,greatest-common-divisor-of-strings,reverse-integer,multiply-strings,factorial-trailing-zeroes" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>digits of a number or a numeral system: reverse, add one, convert bases, multiply big numbers, count factors.</p></div><div><span class="t-label">Core move</span><p>peel digits from the right (% 10, / 10), carry leftwards, and check overflow before multiplying.</p></div></div>

```swift {title="Template"}
var x = x, r = 0
while x != 0 {
    let d = x % 10  // last digit
    x /= 10
    if r > limit / 10 { return 0 }
    r = r * 10 + d
}
return r
```
{{< /pattern >}}

{{< pattern n="2" name="Number properties" id="number-properties" ids="ugly-number,ugly-number-ii,count-primes,count-good-numbers" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>primes, allowed prime factors, ordered numbers built from factors, huge counts modulo 10⁹ + 7.</p></div><div><span class="t-label">Core move</span><p>divide factors out, sieve multiples from p², merge with one pointer per factor, square-and-multiply for powers.</p></div></div>

```swift {title="Template"}
func power(_ b: Int, _ e: Int) -> Int {
    var b = b % mod, e = e, r = 1
    while e > 0 {
        if e & 1 == 1 { r = r * b % mod }
        b = b * b % mod
        e >>= 1
    }
    return r
}
```
{{< /pattern >}}

{{< pattern n="3" name="Geometry" id="geometry" ids="valid-square,minimum-area-rectangle,minimum-area-rectangle-ii,max-points-on-a-line" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>integer points: squares, rectangles (axis-aligned or rotated), collinear points.</p></div><div><span class="t-label">Core move</span><p>compare squared distances, hash points for corner lookups, group pairs by shared properties, reduce directions by gcd.</p></div></div>

```swift {title="Template"}
func d2(_ a: [Int], _ b: [Int]) -> Int {
    let dx = a[0] - b[0]
    let dy = a[1] - b[1]
    return dx * dx + dy * dy  // no sqrt
}
// collinear: (b - a) × (p - a) == 0
```
{{< /pattern >}}
