---
{
 "title": "Longest Common Prefix",
 "lc": 14,
 "difficulty": "Easy",
 "tags": [
  "Vertical scan",
  "Early exit"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Traversal and counting",
 "weight": 3,
 "technique": "Column-by-column scan",
 "description": "Return the longest string that every word in strs starts with, or \"\" if there is none.",
 "problem": [
  "Return the longest string that <b>every</b> word in <code>strs</code> starts with, or <code>\"\"</code> if there is none.",
  "Like several people reading the same phone number aloud together: you stop at the first digit where anyone says something different."
 ],
 "constraints": [
  "1 ≤ strs.count ≤ 200; 0 ≤ each length ≤ 200.",
  "Lowercase letters only."
 ],
 "example": "Input:  [\"flower\", \"flow\", \"flight\"]\nOutput: \"fl\"\n\nInput:  [\"dog\", \"racecar\", \"car\"]\nOutput: \"\"",
 "exampleNote": "Column 2 has o, o, i: the first mismatch ends the prefix.",
 "approachCount": 3,
 "best": {
  "time": "O(n·m)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Length of Last Word",
  "url": "/notes/dsa/arrays-and-strings-basics/length-of-last-word/"
 },
 "next": {
  "title": "Find the Index of the First Occurrence in a String",
  "url": "/notes/dsa/arrays-and-strings-basics/find-the-index-of-the-first-occurrence-in-a-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Simple" hue="blue" title="Shrink a candidate prefix" time="O(n·L + L²)" space="O(L)" >}}
<p><b>Idea.</b> start with the first word as the prefix. For each other word, chop characters off the end until that word starts with it.</p>

<ol><li><code>prefix = strs[0]</code>.</li><li>While a word doesn't start with it: <code>removeLast()</code>.</li></ol>

```swift
func longestCommonPrefix(_ strs: [String]) -> String {
    var prefix = strs[0]
    for s in strs.dropFirst() {
        while !s.hasPrefix(prefix) {
            prefix.removeLast()
        }
    }
    return prefix
}
```

<p class="dsa-note">Easy to write; re-checks the prefix from the start each time.</p>
{{< /approach >}}

{{< approach n="2" kind="Neat trick" hue="blue" title="Sort, compare first and last" time="O(n·L log n)" space="O(n·L)" >}}
<p><b>Idea.</b> after sorting, the first and last words are the most different. Whatever they share, every word in between shares too.</p>

<ol><li>Sort.</li><li>Compare the first and last word character by character.</li></ol>

```swift
func longestCommonPrefix(_ strs: [String]) -> String {
    let sorted = strs.sorted()
    let first = Array(sorted.first!), last = Array(sorted.last!)
    let n = min(first.count, last.count)
    var i = 0
    while i < n && first[i] == last[i] { i += 1 }
    return String(first[..<i])
}
```

<p class="dsa-note">Memorable, but the sort costs more than a direct scan.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Scan column by column" time="O(n·m)" space="O(n)" >}}
<p><b>Idea.</b> read the words in parallel, one column at a time. Stop at the first column where a word ends or disagrees. m is the answer's length, so short answers finish fast.</p>

<ol><li>One iterator per word.</li><li>Next char of word 0; every other word must match.</li><li>Mismatch or end → return prefix.</li></ol>

```swift
func longestCommonPrefix(_ strs: [String]) -> String {
    var iterators = strs.map { $0.makeIterator() }
    var prefix = ""
    while true {
        guard let ch = iterators[0].next() else { return prefix }
        for k in 1..<iterators.count {
            guard iterators[k].next() == ch else { return prefix }
        }
        prefix.append(ch)
    }
}
```

<p class="dsa-note">Iterators avoid copying any word into an array.</p><p class="dsa-why"><b>Swift detail:</b> String iterators yield <code>Character</code>s, so this is correct for any Unicode text, and it never copies a word. <code>1..&lt;1</code> is an empty range, so a single-word input simply returns that word.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">strs = <code>["flower", "flow", "flight"]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Column</th><th>flower</th><th>flow</th><th>flight</th><th>Prefix after</th></tr></thead><tbody><tr><td>0</td><td>f</td><td>f</td><td>f</td><td>"f"</td></tr><tr><td>1</td><td>l</td><td>l</td><td>l</td><td>"fl"</td></tr><tr class="hit"><td>2</td><td>o</td><td>o</td><td>i</td><td>mismatch → "fl" ✓</td></tr></tbody></table></div>

<p class="dsa-note">Only 3 columns are read, even though "flower" has 6 letters.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Shrink a candidate</td><td>O(n·L + L²)</td><td>O(L)</td><td>Quick to write</td></tr><tr><td><span class="dsa-dot hue-blue"></span>Sort + first/last</td><td>O(n·L log n)</td><td>O(n·L)</td><td>Nice trick to mention</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Column scan</td><td>O(n·m)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"What do all of these share at the start" → <b>scan columns</b> and stop at the first disagreement. Many prefix queries → a <b>trie</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One word → itself · an empty word anywhere → "" · no shared first letter → "" · one word is a prefix of another ("flow" in "flower").</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie</a> · <a href="/notes/dsa/tries/search-suggestions-system/">#1268 Search Suggestions System</a> · <a href="/notes/dsa/tries/find-the-length-of-the-longest-common-prefix/">#3043 Find the Length of the Longest Common Prefix</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Read all words column by column; stop when a word ends or a character differs. O(n·m) where m is the answer length.</p></div></div>
