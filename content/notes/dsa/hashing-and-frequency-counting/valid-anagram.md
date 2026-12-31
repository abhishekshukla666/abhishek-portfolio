---
{
 "title": "Valid Anagram",
 "lc": 242,
 "difficulty": "Easy",
 "tags": [
  "Counting",
  "Fixed alphabet"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Frequency counting",
 "weight": 8,
 "technique": "Letter counts",
 "description": "Is t a rearrangement of the letters of s, using every letter exactly once?",
 "problem": [
  "Is <code>t</code> a rearrangement of the letters of <code>s</code>, using every letter exactly once?",
  "Like checking two Scrabble racks: same tiles, possibly in a different order."
 ],
 "constraints": [
  "1 ≤ |s|, |t| ≤ 5 × 10⁴; lowercase letters.",
  "Follow-up: what if the input contains Unicode?"
 ],
 "example": "Input:  s = \"anagram\", t = \"nagaram\"\nOutput: true\n\nInput:  s = \"rat\", t = \"car\"\nOutput: false",
 "exampleNote": "Same letters with the same counts → anagram.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Valid Sudoku",
  "url": "/notes/dsa/hashing-and-frequency-counting/valid-sudoku/"
 },
 "next": {
  "title": "Ransom Note",
  "url": "/notes/dsa/hashing-and-frequency-counting/ransom-note/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort both" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> anagrams become identical once sorted.</p>

<ol><li><code>s.sorted() == t.sorted()</code>.</li></ol>

```swift
func isAnagram(_ s: String, _ t: String) -> Bool {
    s.sorted() == t.sorted()
}
```

<p class="dsa-note">One line; the sort dominates.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Dictionary of counts" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> count the letters of s, subtract the letters of t; a count going negative means t has a letter s doesn't.</p>

<ol><li>Lengths differ → false.</li><li>Count s up, t down.</li><li>Negative → false.</li></ol>

```swift
func isAnagram(_ s: String, _ t: String) -> Bool {
    guard s.count == t.count else { return false }
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    for ch in t {
        freq[ch, default: 0] -= 1
        if freq[ch]! < 0 { return false }
    }
    return true
}
```

<p class="dsa-note">Works for any Unicode text: the follow-up answer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="26 counters" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> with only lowercase letters, a fixed array of 26 counts replaces the dictionary.</p>

<ol><li><code>counts[ch - 'a'] += 1</code> for s.</li><li><code>-= 1</code> for t.</li><li>All zero → true.</li></ol>

```swift
func isAnagram(_ s: String, _ t: String) -> Bool {
    guard s.utf8.count == t.utf8.count else { return false }
    var counts = [Int](repeating: 0, count: 26)
    let a = UInt8(ascii: "a")
    for ch in s.utf8 { counts[Int(ch - a)] += 1 }
    for ch in t.utf8 { counts[Int(ch - a)] -= 1 }
    return counts.allSatisfy { $0 == 0 }
}
```

<p class="dsa-note">No hashing; the fastest for this input.</p><p class="dsa-why"><b>Swift detail:</b> <code>s.count</code> counts grapheme clusters and is O(n); <code>s.utf8.count</code> is O(1) for native strings. For the Unicode follow-up, use version 2 with <code>Character</code> keys, so "é" written as one or two scalars still compares equal.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"anagram"</code>, t = <code>"nagaram"</code> · approach 3, letters that appear</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Letter</th><th>Count in s</th><th>Count in t</th><th>Net</th></tr></thead><tbody><tr><td>a</td><td>3</td><td>3</td><td>0</td></tr><tr><td>g</td><td>1</td><td>1</td><td>0</td></tr><tr><td>m</td><td>1</td><td>1</td><td>0</td></tr><tr><td>n</td><td>1</td><td>1</td><td>0</td></tr><tr class="hit"><td>r</td><td>1</td><td>1</td><td>0 → all zero → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">The other 21 counters stay 0.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort both</td><td>O(n log n)</td><td>O(n)</td><td>Quickest to write</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Dictionary</td><td>O(n)</td><td>O(k)</td><td>Unicode follow-up</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>26 counters</td><td>O(n)</td><td>O(1)</td><td>Default for lowercase</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Same characters, any order" → compare <b>character counts</b>, not positions.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Different lengths → false immediately · Unicode (use Character keys) · uppercase isn't in this alphabet.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/group-anagrams/">#49 Group Anagrams</a> · <a href="/notes/dsa/sliding-window/find-all-anagrams-in-a-string/">#438 Find All Anagrams in a String</a> · <a href="/notes/dsa/hashing-and-frequency-counting/ransom-note/">#383 Ransom Note</a> · <a href="/notes/dsa/hashing-and-frequency-counting/determine-if-two-strings-are-close/">#1657 Determine if Two Strings Are Close</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Lengths equal; count s up and t down in 26 slots; all zero → anagram. O(n), O(1). Unicode → [Character: Int].</p></div></div>
