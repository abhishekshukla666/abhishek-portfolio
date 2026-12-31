---
{
 "title": "Integer to English Words",
 "lc": 273,
 "difficulty": "Hard",
 "tags": [
  "Simulation",
  "Groups of three"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Simulation and string building",
 "weight": 21,
 "technique": "Chunks of three + scale words",
 "description": "Convert a non-negative integer to its English words, e.g. 123 → \"One Hundred Twenty Three\". Words are capitalised and separated by single spaces.",
 "problem": [
  "Convert a non-negative integer to its English words, e.g. 123 → \"One Hundred Twenty Three\". Words are capitalised and separated by single spaces.",
  "Like reading a cheque aloud: split the number at the commas, say each three-digit group, then add \"Thousand\", \"Million\" or \"Billion\"."
 ],
 "constraints": [
  "0 ≤ num ≤ 2³¹ − 1 (up to the billions).",
  "No \"and\", no hyphens: \"Forty Five\", not \"forty-five\"."
 ],
 "example": "123     → \"One Hundred Twenty Three\"\n12345   → \"Twelve Thousand Three\n           Hundred Forty Five\"\n1000010 → \"One Million Ten\"",
 "exampleNote": "The empty thousands group in 1,000,010 adds nothing, not \"Zero Thousand\".",
 "approachCount": 2,
 "best": {
  "time": "O(log n)",
  "space": "O(log n)"
 },
 "prev": {
  "title": "Add Bold Tag in String",
  "url": "/notes/dsa/arrays-and-strings-basics/add-bold-tag-in-string/"
 },
 "next": {
  "title": "Text Justification",
  "url": "/notes/dsa/arrays-and-strings-basics/text-justification/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Recursive" hue="blue" title="Recurse on place value" time="O(log n)" space="O(log n)" >}}
<p><b>Idea.</b> the number falls into one range: below 20, below 100, below 1000, or a thousands, millions or billions part. Say the leading part, its scale word, then recurse on the remainder.</p>

<ol><li>Return word arrays, not strings, so spacing can't go wrong.</li><li>1–19 and the tens come from lookup tables.</li><li>Join with single spaces once, at the end; 0 alone is "Zero".</li></ol>

```swift
private let below20 = ["", "One", "Two", "Three", "Four",
    "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven",
    "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
    "Seventeen", "Eighteen", "Nineteen"]
private let tens = ["", "", "Twenty", "Thirty", "Forty",
    "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

func numberToWords(_ num: Int) -> String {
    num == 0 ? "Zero" : words(num).joined(separator: " ")
}

private func words(_ n: Int) -> [String] {
    let (k, m, b) = (1_000, 1_000_000, 1_000_000_000)
    switch n {
    case 0: return []
    case 1..<20: return [below20[n]]
    case 20..<100: return [tens[n / 10]] + words(n % 10)
    case 100..<k:
        return [below20[n / 100], "Hundred"] + words(n % 100)
    case k..<m: return words(n / k) + ["Thousand"] + words(n % k)
    case m..<b: return words(n / m) + ["Million"] + words(n % m)
    default: return words(n / b) + ["Billion"] + words(n % b)
    }
}
```

<p class="dsa-note">Each range is one line of the switch.</p>
{{< /approach >}}

{{< approach n="2" kind="Iterative" hue="blue" title="Groups of three, right to left" time="O(log n)" space="O(log n)" >}}
<p><b>Idea.</b> peel off three digits at a time with % 1000. Each group is said the same way (hundreds, then 1–99); only the scale word differs. Skip groups that are 0.</p>

<ol><li>chunk = n % 1000; skip it if 0.</li><li>Words for the chunk, plus scales[i].</li><li>Prepend; n /= 1000; i += 1.</li></ol>

```swift
func numberToWords(_ num: Int) -> String {
    if num == 0 { return "Zero" }
    let scales = ["", "Thousand", "Million", "Billion"]
    var n = num, i = 0
    var parts: [String] = []
    while n > 0 {
        let chunk = n % 1000
        if chunk > 0 {  // an all-zero group says nothing
            var group = threeDigits(chunk)
            if !scales[i].isEmpty { group.append(scales[i]) }
            parts = group + parts
        }
        n /= 1000
        i += 1
    }
    return parts.joined(separator: " ")
}

private func threeDigits(_ n: Int) -> [String] {
    var out: [String] = []
    if n >= 100 { out += [below20[n / 100], "Hundred"] }
    let r = n % 100
    if r >= 20 {
        out.append(tens[r / 10])
        if r % 10 > 0 { out.append(below20[r % 10]) }
    } else if r > 0 {
        out.append(below20[r])
    }
    return out
}
```

<p class="dsa-note">Uses the same two tables as approach 1.</p><p class="dsa-why"><b>What matters here:</b> the edge cases, not the idea. 0 → "Zero"; 1,000,010 skips its empty group; 20, 30… have no ones word; 10–19 are single words. Building word arrays and joining once avoids every double-space bug.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">num = <code>1234567</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>chunk</th><th>Group words</th><th>parts after</th></tr></thead><tbody><tr><td>0</td><td class=mono>567</td><td class=mono>Five Hundred Sixty Seven</td><td class=mono>Five Hundred Sixty Seven</td></tr><tr><td>1</td><td class=mono>234</td><td class=mono>Two Hundred Thirty Four Thousand</td><td class=mono>Two Hundred Thirty Four Thousand Five Hundred …</td></tr><tr class="hit"><td>2</td><td class=mono>1</td><td class=mono>One Million</td><td class=mono>One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven ✓</td></tr></tbody></table></div>

<p class="dsa-note">Groups are built right to left and prepended, so they come out in reading order.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Recursive by place value</td><td>O(log n)</td><td>O(log n)</td><td>Compact, mirrors the ranges</td></tr><tr class="hit"><td><span class="dsa-dot hue-blue"></span>Groups of three</td><td>O(log n)</td><td>O(log n)</td><td>Easiest to explain</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Number → words, or any <b>positional formatting</b> → split into fixed-size groups, format one group, attach the group's unit.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>0 → "Zero" · empty middle groups (1,000,010) · 10–19 and exact tens · 2³¹ − 1 · no trailing spaces.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#12 Integer to Roman · <a href="/notes/dsa/math-and-geometry/roman-to-integer/">#13 Roman to Integer</a> · #1556 Thousand Separator</p></div><div class="tk hue-green"><span class="num">In one line</span><p>0 → Zero. Take n % 1000 groups right to left; say hundreds, then tens + ones (or 1–19); add Thousand / Million / Billion; skip empty groups; join once.</p></div></div>
