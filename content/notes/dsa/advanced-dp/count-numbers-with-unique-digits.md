---
{
 "title": "Count Numbers with Unique Digits",
 "lc": 357,
 "difficulty": "Medium",
 "tags": [
  "Digit DP",
  "Combinatorics"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Digit DP",
 "weight": 13,
 "technique": "Choices per position: 9, 9, 8, 7, …",
 "description": "Count the numbers x with 0 ≤ x < 10ⁿ whose digits are all different.",
 "problem": [
  "Count the numbers x with 0 ≤ x &lt; 10ⁿ whose digits are all different.",
  "Count by length. One-digit numbers: 10 (including 0). For length L ≥ 2, the first digit has 9 choices (not 0) and each next digit has one fewer than before: 9, then 9, 8, 7, … Add the counts for lengths 1 to n."
 ],
 "constraints": [
  "0 ≤ n ≤ 8."
 ],
 "example": "n = 2 → 91\nn = 0 → 1",
 "exampleNote": "100 numbers below 100, minus 11, 22, …, 99.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Shortest Path Visiting All Nodes",
  "url": "/notes/dsa/advanced-dp/shortest-path-visiting-all-nodes/"
 },
 "next": {
  "title": "Number of Digit One",
  "url": "/notes/dsa/advanced-dp/number-of-digit-one/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every number" time="O(10ⁿ · n)" space="O(1)" >}}
<p><b>Idea.</b> test each number's digits with a 10-bit mask.</p>

<ol><li>For x below 10ⁿ: take digits; a repeated bit → not unique.</li><li>Count the unique ones.</li></ol>

```swift
func countNumbersWithUniqueDigits(_ n: Int) -> Int {
    var limit = 1
    for _ in 0..<n { limit *= 10 }
    var count = 0
    for x in 0..<limit {
        var seen = 0, y = x, unique = true
        repeat {
            let d = y % 10
            if seen & (1 << d) != 0 { unique = false; break }
            seen |= 1 << d
            y /= 10
        } while y > 0
        if unique { count += 1 }
    }
    return count
}
```

<p class="dsa-note">10⁸ numbers at n = 8: slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Count by length" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> length L contributes 9 · 9 · 8 · … (L factors). Build each term from the previous one.</p>

<ol><li>n = 0 → 1.</li><li>total = 10 (lengths 0 and 1), term = 9.</li><li>For L = 2…n: term *= 11 − L; total += term.</li></ol>

```swift
func countNumbersWithUniqueDigits(_ n: Int) -> Int {
    if n == 0 { return 1 }
    var total = 10, term = 9            // 0...9, first digit 1...9
    for len in stride(from: 2, through: min(n, 10), by: 1) {
        term *= 11 - len                // 9, 8, 7, ... digits left
        total += term
    }
    return total
}
```

<p class="dsa-note">Beyond 10 digits a repeat is forced, so the count stops growing.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Length</th><th>term</th><th>total</th></tr></thead><tbody><tr><td>1</td><td>—</td><td>10</td></tr><tr><td>2</td><td>9 · 9 = 81</td><td>91</td></tr><tr class="hit"><td>3</td><td>81 · 8 = 648</td><td>739 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Check all</td><td>O(10ⁿ·n)</td><td>O(1)</td><td>Verifying</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Count by length</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count numbers below 10ⁿ with a <b>digit rule</b> that only depends on which digits are used → count position by position.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 0 → 1 (just 0) · n &gt; 10 → same as n = 10 · leading zeros don't count as digits.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/number-of-digit-one/">#233 Number of Digit One</a> · <a href="/notes/dsa/advanced-dp/numbers-at-most-n-given-digit-set/">#902 Numbers At Most N Given Digit Set</a> · #1012 Numbers With Repeated Digits</p></div><div class="tk hue-green"><span class="num">In one line</span><p>total = 10, term = 9; for L ≥ 2: term *= 11 − L, total += term.</p></div></div>
