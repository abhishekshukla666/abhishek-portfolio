---
{
 "title": "Bit Manipulation",
 "layout": "dsa-chapter",
 "chapterNum": "10",
 "hue": "teal",
 "lead": "A handful of identities do most of the work: XOR cancels pairs, <code>x &amp; (x − 1)</code> clears the lowest set bit, and a mask isolates the bits you care about. Learn the toolkit below; every problem is a short combination of these moves.",
 "subtopics": [
  {
   "name": "XOR tricks",
   "id": "xor-tricks",
   "count": 3
  },
  {
   "name": "Bit counting",
   "id": "bit-counting",
   "count": 3
  },
  {
   "name": "Bit masking",
   "id": "bit-masking",
   "count": 4
  }
 ],
 "count": 10,
 "description": "A handful of identities do most of the work: XOR cancels pairs, x & (x − 1) clears the lowest set bit, and a mask isolates the bits you care about. Learn t",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="XOR tricks" id="xor-tricks" ids="single-number,single-number-ii,single-number-iii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>everything appears in pairs (or triples) except the one or two values you want.</p></div><div><span class="t-label">Core move</span><p>XOR cancels equal values (x ^ x = 0); for triples, count each bit mod 3; for two singles, split on a differing bit.</p></div></div>

```swift {title="Template"}
var x = 0
for v in nums { x ^= v }  // pairs cancel
return x                  // the single one
```
{{< /pattern >}}

{{< pattern n="2" name="Bit counting" id="bit-counting" ids="number-of-1-bits,counting-bits,hamming-distance" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>how many bits are set, in one number, in many, or in the difference of two.</p></div><div><span class="t-label">Core move</span><p>x &amp; (x − 1) drops the lowest set bit; reuse smaller answers (bits[i] = bits[i &gt;&gt; 1] + (i &amp; 1)).</p></div></div>

```swift {title="Template"}
var n = x, count = 0
while n != 0 {
    n &= n - 1  // drop the lowest set bit
    count += 1
}
```
{{< /pattern >}}

{{< pattern n="3" name="Bit masking" id="bit-masking" ids="power-of-two,reverse-bits,bitwise-and-of-numbers-range,sum-of-two-integers" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>test, set, move or combine specific bits: powers of two, reversing, ranges, adding without +.</p></div><div><span class="t-label">Core move</span><p>shifts build masks; AND tests or clears, OR sets, XOR adds without carry.</p></div></div>

```swift {title="Template"}
let isSet = (x >> i) & 1 == 1
x |= 1 << i      // set bit i
x &= ~(1 << i)   // clear bit i
```
{{< /pattern >}}
