---
{
 "title": "Reverse Words in a String",
 "lc": 151,
 "difficulty": "Medium",
 "tags": [
  "Reverse twice",
  "In place"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Simulation and string building",
 "weight": 16,
 "technique": "Reverse all, then each word",
 "description": "Reverse the order of the words. The result has single spaces between words and no leading or trailing spaces, whatever the input had.",
 "problem": [
  "Reverse the <b>order of the words</b>. The result has single spaces between words and no leading or trailing spaces, whatever the input had.",
  "Like reading a sentence written on a train from the last carriage to the first, ignoring the gaps between carriages."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; letters, digits and spaces; at least one word.",
  "Follow-up: O(1) extra space if the string were mutable."
 ],
 "example": "Input:  \"the sky is blue\"\nOutput: \"blue is sky the\"\n\nInput:  \"  hello world  \"\nOutput: \"world hello\"",
 "exampleNote": "Extra spaces disappear; words keep their own spelling.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1) on the buffer"
 },
 "prev": {
  "title": "Majority Element II",
  "url": "/notes/dsa/arrays-and-strings-basics/majority-element-ii/"
 },
 "next": {
  "title": "Zigzag Conversion",
  "url": "/notes/dsa/arrays-and-strings-basics/zigzag-conversion/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Built-ins" hue="blue" title="Split, reverse, join" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> <code>split</code> already drops empty pieces, so the messy spaces vanish. Reverse the words and join with one space.</p>

<ol><li><code>split(separator: " ")</code>.</li><li><code>reversed()</code>.</li><li><code>joined(separator: " ")</code>.</li></ol>

```swift
func reverseWords(_ s: String) -> String {
    s.split(separator: " ")
        .reversed()
        .joined(separator: " ")
}
```

<p class="dsa-note">Perfect in production; but worth knowing how it works underneath.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Scan from the right" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> walk from the end: skip spaces, mark where a word ends, walk to its start, and collect it. Words come out already in reversed order.</p>

<ol><li>Skip spaces leftwards.</li><li><code>end = i</code>; walk left to the word's start.</li><li>Append <code>a[(i + 1)...end]</code>.</li></ol>

```swift
func reverseWords(_ s: String) -> String {
    let a = Array(s)
    var words: [String] = []
    var i = a.count - 1
    while i >= 0 {
        while i >= 0 && a[i] == " " { i -= 1 }  // skip spaces
        guard i >= 0 else { break }
        let end = i
        while i >= 0 && a[i] != " " { i -= 1 }
        words.append(String(a[(i + 1)...end]))
    }
    return words.joined(separator: " ")
}
```

<p class="dsa-note">Shows the parsing without built-ins.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Reverse all, then each word, in place" time="O(n)" space="O(1) on the buffer" >}}
<p><b>Idea.</b> reversing the whole string puts the words in the right order but spelled backwards. Then compact each word to the front with a write pointer, reverse it back, and squeeze the spaces to one.</p>

<ol><li>Reverse the whole byte array.</li><li>Copy each word to <code>write</code>, with one space before it.</li><li>Reverse that word in place; return <code>a[..&lt;write]</code>.</li></ol>

```swift
func reverseWords(_ s: String) -> String {
    var a = Array(s.utf8)
    a.reverse()  // words in order, letters backwards
    let space = UInt8(ascii: " ")
    var write = 0, read = 0
    while read < a.count {
        if a[read] == space { read += 1; continue }
        if write > 0 { a[write] = space; write += 1 }
        let start = write
        while read < a.count && a[read] != space {
            a[write] = a[read]
            write += 1
            read += 1
        }
        a[start..<write].reverse()  // fix this word
    }
    return String(decoding: a[..<write], as: UTF8.self)
}
```

<p class="dsa-note">The same reverse-twice trick as Rotate Array.</p><p class="dsa-why"><b>Why is writing safe?</b> <code>write</code> never passes <code>read</code>: at least one space was skipped before each new word, so the slot we write the separating space into has already been read.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"  hello world  "</code> · approach 3 (· = space)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Action</th><th>a[..&lt;write] after</th></tr></thead><tbody><tr><td>1</td><td class=mono>reverse the whole array → ··dlrow·olleh··</td><td class=mono>—</td></tr><tr><td>2</td><td class=mono>skip 2 spaces, copy "dlrow", reverse it</td><td class=mono>world</td></tr><tr><td>3</td><td class=mono>skip 1 space, write a space, copy "olleh", reverse it</td><td class=mono>world hello</td></tr><tr class="hit"><td>4</td><td class=mono>skip the trailing spaces; done</td><td class=mono>world hello ✓</td></tr></tbody></table></div>

<p class="dsa-note">Leading, trailing and repeated spaces are dropped by the skip; only the write adds single spaces.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Split, reverse, join</td><td>O(n)</td><td>O(n)</td><td>Production code</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Scan from the right</td><td>O(n)</td><td>O(n)</td><td>Parsing without built-ins</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Reverse twice in place</td><td>O(n)</td><td>O(1) on a mutable buffer</td><td>The follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Reverse the order of blocks but keep each block intact" → <b>reverse everything, then reverse each block</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Leading, trailing and repeated spaces · a single word · one-letter words · Swift Strings are immutable values, so "in place" means on a byte array.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#186 Reverse Words in a String II · #557 Reverse Words in a String III · <a href="/notes/dsa/arrays-and-strings-basics/rotate-array/">#189 Rotate Array (same reversal trick)</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Reverse the whole array; then for each word: one space if not first, copy it to write, reverse it. Return a[..<write]. O(n), O(1) extra.</p></div></div>
