---
{
 "title": "Ransom Note",
 "lc": 383,
 "difficulty": "Easy",
 "tags": [
  "Counting",
  "Have vs need"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Frequency counting",
 "weight": 9,
 "technique": "Count magazine, spend on note",
 "description": "Can ransomNote be built from the letters of magazine, using each magazine letter at most once?",
 "problem": [
  "Can <code>ransomNote</code> be built from the letters of <code>magazine</code>, using each magazine letter at most once?",
  "Like cutting letters out of a magazine: each cut-out can only be glued down once."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 10⁵; lowercase letters."
 ],
 "example": "note = \"a\",  magazine = \"b\"   → false\nnote = \"aa\", magazine = \"ab\"  → false\nnote = \"aa\", magazine = \"aab\" → true",
 "exampleNote": "Two a's are needed; \"ab\" has only one.",
 "approachCount": 3,
 "best": {
  "time": "O(m + n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Valid Anagram",
  "url": "/notes/dsa/hashing-and-frequency-counting/valid-anagram/"
 },
 "next": {
  "title": "First Unique Character in a String",
  "url": "/notes/dsa/hashing-and-frequency-counting/first-unique-character-in-a-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Cross off letters one by one" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> for each note letter, find and remove a matching letter from the magazine.</p>

<ol><li>Find the letter in the pool; missing → false.</li><li>Remove it.</li></ol>

```swift
func canConstruct(_ ransomNote: String, _ magazine: String) -> Bool {
    var pool = Array(magazine)
    for ch in ransomNote {
        guard let i = pool.firstIndex(of: ch) else { return false }
        pool.remove(at: i)
    }
    return true
}
```

<p class="dsa-note">Each search and removal is O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Dictionary of counts" time="O(m + n)" space="O(k)" >}}
<p><b>Idea.</b> count the magazine, then spend those counts on the note. A count going below zero means a missing letter.</p>

<ol><li>Count magazine letters.</li><li>For each note letter: decrement; below 0 → false.</li></ol>

```swift
func canConstruct(_ ransomNote: String, _ magazine: String) -> Bool {
    var have: [Character: Int] = [:]
    for ch in magazine { have[ch, default: 0] += 1 }
    for ch in ransomNote {
        have[ch, default: 0] -= 1
        if have[ch]! < 0 { return false }
    }
    return true
}
```

<p class="dsa-note">Works for any alphabet.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="26 counters with an early length check" time="O(m + n)" space="O(1)" >}}
<p><b>Idea.</b> a longer note can never fit. Otherwise, the same counting with a fixed array.</p>

<ol><li>Note longer than magazine → false.</li><li>Count magazine bytes.</li><li>Spend on the note; negative → false.</li></ol>

```swift
func canConstruct(_ ransomNote: String, _ magazine: String) -> Bool {
    guard ransomNote.utf8.count <= magazine.utf8.count else {
        return false
    }
    var have = [Int](repeating: 0, count: 26)
    for c in magazine.utf8 { have[Int(c) - 97] += 1 }
    for c in ransomNote.utf8 {
        have[Int(c) - 97] -= 1
        if have[Int(c) - 97] < 0 { return false }
    }
    return true
}
```

<p class="dsa-note">No hashing.</p><p class="dsa-why"><b>Swift detail:</b> <code>utf8.count</code> is O(1) for native strings, while <code>count</code> walks the whole string to count Characters. That makes the early length check essentially free.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">note = <code>"aa"</code>, magazine = <code>"aab"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Letter</th><th>have[a]</th><th>have[b]</th></tr></thead><tbody><tr><td>count magazine</td><td>—</td><td>2</td><td>1</td></tr><tr><td>note[0]</td><td>a</td><td>1</td><td>1</td></tr><tr class="hit"><td>note[1]</td><td>a</td><td>0</td><td>1 → never negative → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">With magazine "ab", have[a] would reach −1 at the second a.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Cross off letters</td><td>O(m · n)</td><td>O(n)</td><td>Simulates the story</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Dictionary</td><td>O(m + n)</td><td>O(k)</td><td>Any alphabet</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>26 counters</td><td>O(m + n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Can A be built from the pieces of B" → count B, <b>spend the counts</b> on A, fail on a negative.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Note longer than magazine → false straight away · a letter missing from the magazine · repeated letters in the note.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/valid-anagram/">#242 Valid Anagram</a> · <a href="/notes/dsa/hashing-and-frequency-counting/maximum-number-of-balloons/">#1189 Maximum Number of Balloons</a> · #2287 Rearrange Characters to Make Target String</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Count magazine letters; for each note letter decrement; any negative → false. O(m + n), O(1).</p></div></div>
