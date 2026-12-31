---
{
 "title": "Multiply Strings",
 "lc": 43,
 "difficulty": "Medium",
 "tags": [
  "Big numbers",
  "Schoolbook multiplication"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "coral",
 "subtopic": "Number basics",
 "weight": 7,
 "technique": "Digit i × digit j lands in positions i + j and i + j + 1",
 "description": "num1 and num2 are non-negative integers as strings. Return their product as a string, without converting them to integers directly.",
 "problem": [
  "num1 and num2 are non-negative integers as strings. Return their product as a string, without converting them to integers directly.",
  "Long multiplication by hand: each pair of digits multiplies into a two-digit number. The product of num1[i] and num2[j] belongs at positions i + j (tens) and i + j + 1 (units) of an n + m digit result. Add into an array, carrying as you go, then strip leading zeros."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 200; digits only; no leading zeros except \"0\"."
 ],
 "example": "\"2\", \"3\" → \"6\"\n\"123\", \"456\" → \"56088\"",
 "exampleNote": "A 3-digit × 3-digit product has at most 6 digits.",
 "approachCount": 2,
 "best": {
  "time": "O(n · m)",
  "space": "O(n + m)"
 },
 "prev": {
  "title": "Reverse Integer",
  "url": "/notes/dsa/math-and-geometry/reverse-integer/"
 },
 "next": {
  "title": "Factorial Trailing Zeroes",
  "url": "/notes/dsa/math-and-geometry/factorial-trailing-zeroes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Add shifted partial products" time="O(n · m)" space="O(n + m)" >}}
<p><b>Idea.</b> multiply num1 by each digit of num2 (with a carry), shift by that digit's position, and add into a running total.</p>

<ol><li>For each digit of num2 from the right: partial = num1 × digit.</li><li>Append k zeros (k = position).</li><li>total = add(total, partial).</li></ol>

```swift
func multiply(_ num1: String, _ num2: String) -> String {
    if num1 == "0" || num2 == "0" { return "0" }
    let a = num1.reversed().map { Int($0.asciiValue! - 48) }
    var total: [Int] = []  // little-endian digits
    for (k, ch) in num2.reversed().enumerated() {
        let d = Int(ch.asciiValue! - 48)
        var part = [Int](repeating: 0, count: k), carry = 0
        for x in a {  // a × d, shifted by k
            let p = x * d + carry
            part.append(p % 10)
            carry = p / 10
        }
        if carry > 0 { part.append(carry) }
        var sum: [Int] = []
        carry = 0
        for i in 0..<max(total.count, part.count) {  // total += part
            let s = (i < total.count ? total[i] : 0)
                  + (i < part.count ? part[i] : 0) + carry
            sum.append(s % 10)
            carry = s / 10
        }
        if carry > 0 { sum.append(carry) }
        total = sum
    }
    return String(total.reversed().map { Character(String($0)) })
}
```

<p class="dsa-note">Two helpers: string × digit and string + string.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One result array, positions i + j" time="O(n · m)" space="O(n + m)" >}}
<p><b>Idea.</b> for every pair, add the product plus what's already at i + j + 1; keep the units digit there and push the tens to i + j.</p>

<ol><li>res = n + m zeros.</li><li>p = a[i] · b[j] + res[i + j + 1]; res[i + j + 1] = p % 10; res[i + j] += p / 10.</li><li>Skip leading zeros.</li></ol>

```swift
func multiply(_ num1: String, _ num2: String) -> String {
    if num1 == "0" || num2 == "0" { return "0" }
    let a = num1.map { Int($0.asciiValue! - 48) }
    let b = num2.map { Int($0.asciiValue! - 48) }
    var res = [Int](repeating: 0, count: a.count + b.count)
    for i in stride(from: a.count - 1, through: 0, by: -1) {
        for j in stride(from: b.count - 1, through: 0, by: -1) {
            let p = a[i] * b[j] + res[i + j + 1]
            res[i + j + 1] = p % 10  // units
            res[i + j] += p / 10  // tens carried left
        }
    }
    let digits = res.drop { $0 == 0 }  // at most one leading zero
    return String(digits.map { Character(String($0)) })
}
```

<p class="dsa-note">res[i + j] may briefly exceed 9; a later step normalises it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"123" × "456" · approach 2 (res after each i)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i (digit)</th><th>res</th><th>Meaning</th></tr></thead><tbody><tr><td>2 (3)</td><td>0 0 1 3 6 8</td><td>3 × 456 = 1368</td></tr><tr><td>1 (2)</td><td>0 1 0 4 8 8</td><td>+ 9120 = 10488</td></tr><tr class="hit"><td>0 (1)</td><td>0 5 6 0 8 8</td><td>+ 45600 = 56088 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Shifted partials</td><td>O(nm)</td><td>O(n+m)</td><td>Mirrors paper method</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Position array</td><td>O(nm)</td><td>O(n+m)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Arithmetic on numbers <b>too big for Int</b> → digit arrays; product digits land at i + j and i + j + 1.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Either "0" → "0" · single digits · result with no leading carry.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#415 Add Strings · <a href="/notes/dsa/math-and-geometry/plus-one/">#66 Plus One</a> · #67 Add Binary</p></div><div class="tk hue-green"><span class="num">In one line</span><p>p = a[i]·b[j] + res[i+j+1]; res[i+j+1] = p%10; res[i+j] += p/10.</p></div></div>
