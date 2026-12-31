---
{
 "title": "Plus One",
 "lc": 66,
 "difficulty": "Easy",
 "tags": [
  "Digits",
  "Carry"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Number basics",
 "weight": 2,
 "technique": "Trailing 9s become 0; the first non-9 gets +1",
 "description": "digits is a large integer, most significant digit first. Add one and return the resulting digits.",
 "problem": [
  "digits is a large integer, most significant digit first. Add one and return the resulting digits.",
  "Adding one changes only the trailing run of 9s (each becomes 0) and the digit just before them (which goes up by 1). If every digit was 9, the answer is 1 followed by zeros."
 ],
 "constraints": [
  "1 ≤ digits.length ≤ 100; no leading zeros except the number 0."
 ],
 "example": "[1, 2, 3] → [1, 2, 4]\n[9, 9] → [1, 0, 0]\n[4, 3, 2, 1] → [4, 3, 2, 2]",
 "exampleNote": "Up to 100 digits: too big for Int, so work on the array.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1) usually"
 },
 "prev": {
  "title": "Palindrome Number",
  "url": "/notes/dsa/math-and-geometry/palindrome-number/"
 },
 "next": {
  "title": "Roman to Integer",
  "url": "/notes/dsa/math-and-geometry/roman-to-integer/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Schoolbook addition with a carry" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> add 1 at the end and carry leftwards like on paper.</p>

<ol><li>carry = 1.</li><li>From the right: sum = d + carry; d = sum % 10; carry = sum / 10.</li><li>Leftover carry → prepend 1.</li></ol>

```swift
func plusOne(_ digits: [Int]) -> [Int] {
    var d = digits, carry = 1
    for i in stride(from: d.count - 1, through: 0, by: -1) {
        let sum = d[i] + carry
        d[i] = sum % 10
        carry = sum / 10
    }
    return carry > 0 ? [1] + d : d
}
```

<p class="dsa-note">Generalises to adding any number.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stop at the first non-9" time="O(n)" space="O(1) usually" >}}
<p><b>Idea.</b> walk from the right: a digit below 9 just increments and we're done; a 9 becomes 0 and we keep going.</p>

<ol><li>d[i] &lt; 9 → d[i] += 1, return.</li><li>Else d[i] = 0.</li><li>All 9s → [1] + zeros.</li></ol>

```swift
func plusOne(_ digits: [Int]) -> [Int] {
    var d = digits
    for i in stride(from: d.count - 1, through: 0, by: -1) {
        if d[i] < 9 {
            d[i] += 1
            return d  // no further carry
        }
        d[i] = 0
    }
    return [1] + d  // all nines
}
```

<p class="dsa-note">Most inputs return after one step.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 2, 9] and [9, 9] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Input</th><th>Steps</th><th>Result</th></tr></thead><tbody><tr><td>[1, 2, 9]</td><td>9 → 0, then 2 → 3</td><td>[1, 3, 0]</td></tr><tr class="hit"><td>[9, 9]</td><td>9 → 0, 9 → 0, all nines</td><td>[1, 0, 0] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Carry loop</td><td>O(n)</td><td>O(n)</td><td>General addition</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>First non-9</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Arithmetic on <b>digit arrays</b> → carry from the right; special-case all 9s.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>[0] → [1] · all 9s grows the array · a single digit.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#67 Add Binary · #415 Add Strings · <a href="/notes/dsa/math-and-geometry/multiply-strings/">#43 Multiply Strings</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>from right: &lt; 9 → +1 and return; else 0; all 9s → [1] + d.</p></div></div>
