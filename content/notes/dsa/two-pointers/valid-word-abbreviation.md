---
{
 "title": "Valid Word Abbreviation",
 "lc": 408,
 "difficulty": "Easy",
 "tags": [
  "Two sequences",
  "Parse numbers"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Two sequences (parallel pointers)",
 "weight": 21,
 "technique": "Numbers skip letters",
 "description": "An abbreviation replaces runs of letters with their length. Does abbr match word? Numbers can't have leading zeros, and \"0\" is invalid.",
 "problem": [
  "An abbreviation replaces runs of letters with their length. Does <code>abbr</code> match <code>word</code>? Numbers can't have leading zeros, and \"0\" is invalid.",
  "Like a crossword clue \"i12iz4n\": the numbers are blank squares you skip, the letters must match exactly."
 ],
 "constraints": [
  "1 ≤ |word| ≤ 20; 1 ≤ |abbr| ≤ 10.",
  "LeetCode Premium."
 ],
 "example": "\"internationalization\", \"i12iz4n\" → true\n\"apple\", \"a2e\"  → false\n\"a\",     \"01\"   → false",
 "exampleNote": "a2e covers only 4 letters; apple has 5.",
 "approachCount": 2,
 "best": {
  "time": "O(n + m)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Is Subsequence",
  "url": "/notes/dsa/two-pointers/is-subsequence/"
 },
 "next": {
  "title": "Backspace String Compare",
  "url": "/notes/dsa/two-pointers/backspace-string-compare/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Expand" hue="blue" title="Expand the abbreviation, then compare" time="O(n + m)" space="O(L)" >}}
<p><b>Idea.</b> turn every number into that many wildcards, so "a2e" becomes "a??e". Then the lengths must match and every non-wildcard must equal the word's letter.</p>

<ol><li>Digits build a number; a leading 0 → false.</li><li>Before a letter, add num wildcards.</li><li>Compare lengths, then letters.</li></ol>

```swift
func validWordAbbreviation(_ word: String,
                           _ abbr: String) -> Bool {
    var pattern: [Character] = []
    var num = 0
    for ch in abbr {
        if let d = ch.wholeNumberValue {
            if num == 0 && d == 0 { return false }  // leading 0
            num = num * 10 + d
        } else {
            pattern += Array(repeating: "?", count: num)
            pattern.append(ch)
            num = 0
        }
    }
    pattern += Array(repeating: "?", count: num)
    let w = Array(word)
    guard pattern.count == w.count else { return false }
    return zip(pattern, w).allSatisfy { $0 == "?" || $0 == $1 }
}
```

<p class="dsa-note">L is the expanded length; "a999999999" would build a huge array.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two pointers, skip by the number" time="O(n + m)" space="O(1)" >}}
<p><b>Idea.</b> walk word with i and abbr with j. A letter must match word[i]; a number moves i forward by that many letters.</p>

<ol><li>Digit: reject a leading 0, read the whole number, i += num.</li><li>Letter: must equal word[i]; advance both.</li><li>Valid only if both end together.</li></ol>

```swift
func validWordAbbreviation(_ word: String,
                           _ abbr: String) -> Bool {
    let w = Array(word.utf8), a = Array(abbr.utf8)
    let digits = UInt8(ascii: "0")...UInt8(ascii: "9")
    var i = 0, j = 0
    while i < w.count && j < a.count {
        if digits.contains(a[j]) {
            if a[j] == UInt8(ascii: "0") { return false }
            var num = 0
            while j < a.count && digits.contains(a[j]) {
                num = num * 10 + Int(a[j] - UInt8(ascii: "0"))
                j += 1
            }
            i += num  // skip num letters
        } else {
            if w[i] != a[j] { return false }
            i += 1; j += 1
        }
    }
    return i == w.count && j == a.count
}
```

<p class="dsa-note">Never builds anything.</p><p class="dsa-why"><b>Why check both at the end?</b> A number can jump i past the end ("a" with "2"), or abbr can have letters left over. Only exact simultaneous ends mean a match.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">word = <code>"internationalization"</code> (20 letters), abbr = <code>"i12iz4n"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>abbr token</th><th>Action</th><th>i after</th></tr></thead><tbody><tr><td>i</td><td>matches word[0]</td><td>1</td></tr><tr><td>12</td><td>skip 12 letters</td><td>13</td></tr><tr><td>i</td><td>matches word[13]</td><td>14</td></tr><tr><td>z</td><td>matches word[14]</td><td>15</td></tr><tr><td>4</td><td>skip 4 letters</td><td>19</td></tr><tr class="hit"><td>n</td><td>matches word[19]</td><td>20 = end ✓</td></tr></tbody></table></div>

<p class="dsa-note">Both pointers end exactly at their lengths, so it's valid.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Expand to a pattern</td><td>O(n + m)</td><td>O(L)</td><td>Easy to reason about</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers</td><td>O(n + m)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Compare a <b>compressed</b> form against the original → one pointer each; numbers jump the original's pointer.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Leading zero ("01") or a bare "0" → false · a number jumping past the end · leftover letters in abbr · multi-digit numbers.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#527 Word Abbreviation · #320 Generalized Abbreviation · <a href="/notes/dsa/two-pointers/string-compression/">#443 String Compression</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>i over word, j over abbr. Digit: reject leading 0, read number, i += num. Letter: must match. True only if both end together.</p></div></div>
