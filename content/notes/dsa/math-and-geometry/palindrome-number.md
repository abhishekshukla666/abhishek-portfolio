---
{
 "title": "Palindrome Number",
 "lc": 9,
 "difficulty": "Easy",
 "tags": [
  "Digits",
  "Math"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "blue",
 "subtopic": "Number basics",
 "weight": 1,
 "technique": "Reverse only the second half of the digits",
 "description": "Return true if the integer x reads the same forwards and backwards.",
 "problem": [
  "Return true if the integer x reads the same forwards and backwards.",
  "Negatives are never palindromes (the minus sign), and neither is a number ending in 0 other than 0 itself. For the rest, peel digits off the end into a reversed number until it is at least as large as what's left; then the two halves must match (dropping the middle digit for odd lengths). Reversing only half avoids overflow."
 ],
 "constraints": [
  "−2³¹ ≤ x ≤ 2³¹ − 1. Follow-up: without converting to a string."
 ],
 "example": "121 → true\n-121 → false\n10 → false",
 "exampleNote": "-121 reads 121- backwards.",
 "approachCount": 3,
 "best": {
  "time": "O(d)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Plus One",
  "url": "/notes/dsa/math-and-geometry/plus-one/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare with the string reversed" time="O(d)" space="O(d)" >}}
<p><b>Idea.</b> the definition, directly on the decimal string.</p>

<ol><li>s = String(x).</li><li>s == reversed s.</li></ol>

```swift
func isPalindrome(_ x: Int) -> Bool {
    let s = Array(String(x))
    return s == s.reversed()
}
```

<p class="dsa-note">The follow-up forbids this.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Reverse the whole number" time="O(d)" space="O(1)" >}}
<p><b>Idea.</b> build the reversed number digit by digit and compare.</p>

<ol><li>Negative → false.</li><li>r = r · 10 + x % 10 until x is 0.</li><li>r == original.</li></ol>

```swift
func isPalindrome(_ x: Int) -> Bool {
    if x < 0 { return false }
    var n = x, r = 0
    while n > 0 {
        r = r * 10 + n % 10
        n /= 10
    }
    return r == x
}
```

<p class="dsa-note">Fine with 64-bit Int; could overflow in 32-bit.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Reverse half the digits" time="O(d)" space="O(1)" >}}
<p><b>Idea.</b> stop when the reversed part catches up with the remaining part. Even length: they're equal. Odd length: drop the middle digit from r.</p>

<ol><li>x &lt; 0 or (ends in 0 and x ≠ 0) → false.</li><li>While x &gt; r: move a digit.</li><li>x == r || x == r / 10.</li></ol>

```swift
func isPalindrome(_ x: Int) -> Bool {
    if x < 0 || (x % 10 == 0 && x != 0) { return false }
    var x = x, r = 0
    while x > r {  // until halves meet
        r = r * 10 + x % 10
        x /= 10
    }
    return x == r || x == r / 10  // r / 10 drops the middle
}
```

<p class="dsa-note">Never overflows, since r never exceeds the half.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">x = 1221 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>r</th><th>x &gt; r?</th></tr></thead><tbody><tr><td>1221</td><td>0</td><td>yes</td></tr><tr><td>122</td><td>1</td><td>yes</td></tr><tr class="hit"><td>12</td><td>12</td><td>no → 12 == 12 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>String</td><td>O(d)</td><td>O(d)</td><td>Quickest to write</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Full reverse</td><td>O(d)</td><td>O(1)</td><td>64-bit safe</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Half reverse</td><td>O(d)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Digit-symmetry checks <b>without strings</b> → % 10 and / 10, reversing only half.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>0 → true · trailing zero → false · negatives → false.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/math-and-geometry/reverse-integer/">#7 Reverse Integer</a> · <a href="/notes/dsa/two-pointers/valid-palindrome/">#125 Valid Palindrome</a> · <a href="/notes/dsa/linked-list/palindrome-linked-list/">#234 Palindrome Linked List</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>while x &gt; r: r = r·10 + x%10, x /= 10; x == r || x == r/10.</p></div></div>
