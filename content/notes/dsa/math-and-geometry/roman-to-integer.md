---
{
 "title": "Roman to Integer",
 "lc": 13,
 "difficulty": "Easy",
 "tags": [
  "Strings",
  "Lookup"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Number basics",
 "weight": 3,
 "technique": "A smaller symbol before a larger one is subtracted",
 "description": "Convert a Roman numeral (I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000) to an integer.",
 "problem": [
  "Convert a Roman numeral (I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000) to an integer.",
  "Symbols are normally added. The six subtractive pairs (IV, IX, XL, XC, CD, CM) place a smaller symbol right before a larger one. So a symbol is subtracted exactly when the next symbol is larger."
 ],
 "constraints": [
  "1 ≤ length ≤ 15; a valid numeral in 1 … 3999."
 ],
 "example": "\"III\" → 3\n\"LVIII\" → 58\n\"MCMXCIV\" → 1994",
 "exampleNote": "1994 = M + CM + XC + IV.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Plus One",
  "url": "/notes/dsa/math-and-geometry/plus-one/"
 },
 "next": {
  "title": "Excel Sheet Column Title",
  "url": "/notes/dsa/math-and-geometry/excel-sheet-column-title/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Match two-letter pairs first" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> at each position, if the next two letters are a subtractive pair, take its value and skip two; otherwise take one symbol.</p>

<ol><li>Table of the 6 pairs.</li><li>Pair matches → add, i += 2.</li><li>Else add the single symbol.</li></ol>

```swift
func romanToInt(_ s: String) -> Int {
    let one: [Character: Int] = ["I": 1, "V": 5, "X": 10, "L": 50,
                                 "C": 100, "D": 500, "M": 1000]
    let two = ["IV": 4, "IX": 9, "XL": 40, "XC": 90,
               "CD": 400, "CM": 900]
    let c = Array(s)
    var i = 0, total = 0
    while i < c.count {
        if i + 1 < c.count, let v = two[String(c[i...i + 1])] {
            total += v
            i += 2
        } else {
            total += one[c[i]]!
            i += 1
        }
    }
    return total
}
```

<p class="dsa-note">Mirrors how the numeral is written.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Subtract when the next is larger" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> one pass, one table: subtract the value if the following symbol is bigger, else add it.</p>

<ol><li>v = value(c[i]).</li><li>Next value &gt; v → total −= v; else total += v.</li></ol>

```swift
func romanToInt(_ s: String) -> Int {
    let value: [Character: Int] = ["I": 1, "V": 5, "X": 10, "L": 50,
                                   "C": 100, "D": 500, "M": 1000]
    let v = s.map { value[$0]! }
    var total = 0
    for i in v.indices {
        if i + 1 < v.count && v[i + 1] > v[i] { total -= v[i] }
        else { total += v[i] }  // smaller before larger subtracts
    }
    return total
}
```

<p class="dsa-note">No pair table needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"MCMXCIV" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Symbol</th><th>Next</th><th>Action</th><th>Total</th></tr></thead><tbody><tr><td>M</td><td>C</td><td>+1000</td><td>1000</td></tr><tr><td>C</td><td>M</td><td>−100</td><td>900</td></tr><tr><td>M</td><td>X</td><td>+1000</td><td>1900</td></tr><tr><td>X</td><td>C</td><td>−10</td><td>1890</td></tr><tr><td>C</td><td>I</td><td>+100</td><td>1990</td></tr><tr><td>I</td><td>V</td><td>−1</td><td>1989</td></tr><tr class="hit"><td>V</td><td>—</td><td>+5</td><td>1994 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Pairs first</td><td>O(n)</td><td>O(1)</td><td>Mirrors the rules</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Look ahead</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Symbol systems where <b>order changes the sign</b> → compare each value with the next.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single symbol · "MMMCMXCIX" = 3999 · only additive symbols.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#12 Integer to Roman · <a href="/notes/dsa/math-and-geometry/excel-sheet-column-title/">#168 Excel Sheet Column Title</a> · #171 Excel Sheet Column Number</p></div><div class="tk hue-green"><span class="num">In one line</span><p>next &gt; current → subtract, else add.</p></div></div>
