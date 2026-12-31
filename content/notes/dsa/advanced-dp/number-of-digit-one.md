---
{
 "title": "Number of Digit One",
 "lc": 233,
 "difficulty": "Hard",
 "tags": [
  "Digit DP",
  "Math"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Digit DP",
 "weight": 14,
 "technique": "Count ones position by position",
 "description": "Count how many times the digit 1 appears in all numbers from 0 to n.",
 "problem": [
  "Count how many times the digit 1 appears in all numbers from 0 to n.",
  "Look at one position at a time, say the tens. Split n into the digits above it (high), the digit there (cur) and below it (low). The ones at this position come in full cycles of 10 each per value of high, plus a partial cycle that depends on cur."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁹."
 ],
 "example": "n = 13 → 6\nn = 0 → 0",
 "exampleNote": "1, 10, 11 (two), 12, 13.",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Count Numbers with Unique Digits",
  "url": "/notes/dsa/advanced-dp/count-numbers-with-unique-digits/"
 },
 "next": {
  "title": "Numbers At Most N Given Digit Set",
  "url": "/notes/dsa/advanced-dp/numbers-at-most-n-given-digit-set/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count digits of every number" time="O(n log n)" space="O(1)" >}}
<p><b>Idea.</b> walk 1…n and count the 1s in each.</p>

<ol><li>For x in 1…n: peel digits, count 1s.</li></ol>

```swift
func countDigitOne(_ n: Int) -> Int {
    var total = 0
    for x in stride(from: 1, through: n, by: 1) {
        var y = x
        while y > 0 {
            if y % 10 == 1 { total += 1 }
            y /= 10
        }
    }
    return total
}
```

<p class="dsa-note">10⁹ numbers: too slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Digit DP with a tight flag" time="O(d² · 10)" space="O(d²)" >}}
<p><b>Idea.</b> build numbers digit by digit from the left. While still equal to n's prefix (tight), the next digit is at most n's; once below, any digit works and the result can be memoised by (position, ones so far).</p>

<ol><li>f(pos, ones, tight): end → ones.</li><li>Try digits 0…(tight ? n[pos] : 9).</li><li>Memoise only when not tight.</li></ol>

```swift
func countDigitOne(_ n: Int) -> Int {
    let d = String(n).utf8.map { Int($0) - 48 }
    let row = [Int?](repeating: nil, count: d.count + 1)
    var memo = [[Int?]](repeating: row, count: d.count)
    func f(_ pos: Int, _ ones: Int, _ tight: Bool) -> Int {
        if pos == d.count { return ones }
        if !tight, let v = memo[pos][ones] { return v }
        var total = 0
        for digit in 0...(tight ? d[pos] : 9) {
            total += f(pos + 1, ones + (digit == 1 ? 1 : 0),
                       tight && digit == d[pos])
        }
        if !tight { memo[pos][ones] = total }
        return total
    }
    return f(0, 0, true)
}
```

<p class="dsa-note">The general template for counting numbers ≤ n with a digit property.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Formula per position" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> at position p (1, 10, 100, …): high · p ones from complete cycles; plus p more if cur &gt; 1, or low + 1 if cur == 1.</p>

<ol><li>high = n / (10p), cur = (n / p) % 10, low = n % p.</li><li>total += high · p.</li><li>cur &gt; 1 → + p; cur == 1 → + low + 1.</li></ol>

```swift
func countDigitOne(_ n: Int) -> Int {
    var total = 0, p = 1
    while p <= n {
        let high = n / (p * 10), cur = (n / p) % 10, low = n % p
        total += high * p               // full cycles at this place
        if cur > 1 {
            total += p
        } else if cur == 1 {
            total += low + 1
        }
        p *= 10
    }
    return total
}
```

<p class="dsa-note">Same idea works for any digit d ≥ 1 by comparing cur with d.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 13 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>p</th><th>high, cur, low</th><th>Adds</th><th>total</th></tr></thead><tbody><tr><td>1</td><td>1, 3, 0</td><td>1 · 1 + 1 (cur &gt; 1)</td><td>2</td></tr><tr class="hit"><td>10</td><td>0, 1, 3</td><td>0 + (3 + 1)</td><td>6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count each number</td><td>O(n log n)</td><td>O(1)</td><td>Tiny n</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Digit DP</td><td>O(d²·10)</td><td>O(d²)</td><td>General template</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Per-position formula</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count a <b>digit's occurrences</b> (or a digit property) over 0…n → split n at each position into high, cur, low; or digit DP with a tight flag.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 0 → 0 · watch p · 10 overflow only near Int.max · cur == 1 is the partial case.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/count-numbers-with-unique-digits/">#357 Count Numbers with Unique Digits</a> · <a href="/notes/dsa/advanced-dp/numbers-at-most-n-given-digit-set/">#902 Numbers At Most N Given Digit Set</a> · #2376 Count Special Integers</p></div><div class="tk hue-green"><span class="num">In one line</span><p>For p = 1, 10, …: total += high · p + (cur &gt; 1 ? p : cur == 1 ? low + 1 : 0).</p></div></div>
