---
{
 "title": "Length of Last Word",
 "lc": 58,
 "difficulty": "Easy",
 "tags": [
  "Scan from the right",
  "No copy"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Traversal and counting",
 "weight": 2,
 "technique": "Scan from the right",
 "description": "s holds words and spaces. Return the length of the last word.",
 "problem": [
  "<code>s</code> holds words and spaces. Return the length of the <b>last word</b>.",
  "Like reading the last word on a line that may end in trailing spaces: start at the end, skip the blanks, count letters until the next blank."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; letters and spaces; at least one word.",
  "Trailing spaces are allowed."
 ],
 "example": "Input:  \"Hello World\"\nOutput: 5\n\nInput:  \"   fly me   to   the moon  \"\nOutput: 4",
 "exampleNote": "\"moon\": the two trailing spaces are skipped.",
 "approachCount": 3,
 "best": {
  "time": "O(k + t)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Max Consecutive Ones",
  "url": "/notes/dsa/arrays-and-strings-basics/max-consecutive-ones/"
 },
 "next": {
  "title": "Longest Common Prefix",
  "url": "/notes/dsa/arrays-and-strings-basics/longest-common-prefix/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Built-ins" hue="blue" title="Split and take the last" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> <code>split</code> drops empty pieces, so the last piece is the last word.</p>

<ol><li><code>s.split(separator: " ").last!.count</code>.</li></ol>

```swift
func lengthOfLastWord(_ s: String) -> Int {
    s.split(separator: " ").last!.count
}
```

<p class="dsa-note">Builds every word just to read one.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Scan left to right" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> count the current word; a space resets it, but remember the last non-zero length.</p>

<ol><li>Space → <code>length = 0</code>.</li><li>Letter → <code>length += 1</code>, <code>last = length</code>.</li></ol>

```swift
func lengthOfLastWord(_ s: String) -> Int {
    var length = 0, last = 0
    for ch in s {
        if ch == " " {
            length = 0
        } else {
            length += 1
            last = length
        }
    }
    return last
}
```

<p class="dsa-note">Reads the whole string.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Scan from the right" time="O(k + t)" space="O(1)" >}}
<p><b>Idea.</b> walk backwards: skip trailing spaces, count letters, stop at the first space after the word. Reads only the last word and the spaces after it.</p>

<ol><li>Letter → length += 1.</li><li>Space after letters → stop.</li></ol>

```swift
func lengthOfLastWord(_ s: String) -> Int {
    var length = 0
    for ch in s.reversed() {
        if ch != " " {
            length += 1
        } else if length > 0 {
            break  // the word has ended
        }
    }
    return length
}
```

<p class="dsa-note">k = last word length, t = trailing spaces.</p><p class="dsa-why"><b>Swift detail:</b> <code>s.reversed()</code> on a String is a lazy <code>ReversedCollection</code>: it walks the original backwards without copying. <code>Array(s).reversed()</code> would copy all n characters first.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"fly me to the moon  "</code> · approach 3, reading from the right</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Character</th><th>Action</th><th>length</th></tr></thead><tbody><tr><td>space</td><td>skip (no letters yet)</td><td>0</td></tr><tr><td>space</td><td>skip</td><td>0</td></tr><tr><td>n</td><td>count</td><td>1</td></tr><tr><td>o</td><td>count</td><td>2</td></tr><tr><td>o</td><td>count</td><td>3</td></tr><tr><td>m</td><td>count</td><td>4</td></tr><tr class="hit"><td>space</td><td>word ended → stop</td><td>4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Only 7 of 20 characters are read.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Split</td><td>O(n)</td><td>O(n)</td><td>Quickest to write</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Scan left to right</td><td>O(n)</td><td>O(1)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Scan from the right</td><td>O(k + t)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Something about the <b>end</b> of a string → scan <b>backwards</b> and stop early.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Trailing spaces · a single word with no spaces · a one-letter last word · leading spaces don't matter.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/reverse-words-in-a-string/">#151 Reverse Words in a String</a> · #434 Number of Segments in a String · #2114 Maximum Number of Words Found in Sentences</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Walk s.reversed(): skip spaces, count letters, stop at the next space. O(last word + trailing spaces).</p></div></div>
