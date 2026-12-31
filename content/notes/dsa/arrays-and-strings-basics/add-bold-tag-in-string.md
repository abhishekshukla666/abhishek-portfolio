---
{
 "title": "Add Bold Tag in String",
 "lc": 616,
 "difficulty": "Medium",
 "tags": [
  "Mark + merge",
  "Trie"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Simulation and string building",
 "weight": 20,
 "technique": "Furthest bold end",
 "description": "Wrap every substring of s that matches a word in words with  and . Overlapping or touching bold parts merge into one tag pair.",
 "problem": [
  "Wrap every substring of <code>s</code> that matches a word in <code>words</code> with <code>&lt;b&gt;</code> and <code>&lt;/b&gt;</code>. Overlapping or touching bold parts merge into one tag pair.",
  "Like highlighting search hits in a document: overlapping highlights become one continuous highlight."
 ],
 "constraints": [
  "1 ≤ |s| ≤ 1000; 0 ≤ words.count ≤ 100; 1 ≤ word length ≤ 1000.",
  "LeetCode Premium. Same problem as #758 Bold Words in String."
 ],
 "example": "Input:  s = \"aaabbcc\", words = [\"aaa\",\"aab\",\"bc\"]\nOutput: \"<b>aaabbc</b>c\"\n\nInput:  s = \"abcxyz123\", words = [\"abc\",\"123\"]\nOutput: \"<b>abc</b>xyz<b>123</b>\"",
 "exampleNote": "aaa (0–2), aab (1–3) and bc (4–5) overlap or touch, so they merge.",
 "approachCount": 3,
 "best": {
  "time": "O(Σ|w| + n·L)",
  "space": "O(Σ|w|)"
 },
 "prev": {
  "title": "One Edit Distance",
  "url": "/notes/dsa/arrays-and-strings-basics/one-edit-distance/"
 },
 "next": {
  "title": "Integer to English Words",
  "url": "/notes/dsa/arrays-and-strings-basics/integer-to-english-words/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Mark every matched character" time="O(n·W·L)" space="O(n)" >}}
<p><b>Idea.</b> for each start and each word that matches there, mark all its characters bold. Then open a tag where bold starts and close it where bold ends.</p>

<ol><li>Each i, each word: <code>a[i...].starts(with: w)</code> → mark <code>i..&lt;i + |w|</code>.</li><li>Build the output from the marks.</li></ol>

```swift
func addBoldTag(_ s: String, _ words: [String]) -> String {
    let a = Array(s), ws = words.map { Array($0) }
    var bold = [Bool](repeating: false, count: a.count)
    for i in a.indices {
        for w in ws where a[i...].starts(with: w) {
            for k in i..<(i + w.count) { bold[k] = true }
        }
    }
    return wrap(a, bold)
}

func wrap(_ a: [Character], _ bold: [Bool]) -> String {
    var out = ""
    for i in a.indices {
        if bold[i] && (i == 0 || !bold[i - 1]) { out += "<b>" }
        out.append(a[i])
        let last = i == a.count - 1
        if bold[i] && (last || !bold[i + 1]) { out += "</b>" }
    }
    return out
}
```

<p class="dsa-note">Overlapping matches mark the same characters many times.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Track the furthest bold end" time="O(n·W·L)" space="O(n)" >}}
<p><b>Idea.</b> keep one number: <code>end</code>, the furthest point any match so far reaches. Character i is bold exactly when <code>i &lt; end</code>.</p>

<ol><li>Each i: for each matching word, <code>end = max(end, i + |w|)</code>.</li><li><code>bold[i] = i &lt; end</code>.</li><li><code>wrap</code> as before.</li></ol>

```swift
func addBoldTag(_ s: String, _ words: [String]) -> String {
    let a = Array(s), ws = words.map { Array($0) }
    var bold = [Bool](repeating: false, count: a.count)
    var end = 0  // bold reaches up to, not including, end
    for i in a.indices {
        for w in ws where a[i...].starts(with: w) {
            end = max(end, i + w.count)
        }
        bold[i] = i < end
    }
    return wrap(a, bold)
}
```

<p class="dsa-note">No re-marking: merging overlaps is built in.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Trie walk from each start" time="O(Σ|w| + n·L)" space="O(Σ|w|)" >}}
<p><b>Idea.</b> put all words in a trie. From each start, walk down the trie along s; every word ending on the way extends <code>end</code>. One walk checks all words at once.</p>

<ol><li>Insert every word into the trie.</li><li>From each i, follow s while the trie has the next character.</li><li>Word end at j → <code>end = max(end, j)</code>.</li></ol>

```swift
final class TrieNode {
    var next: [Character: TrieNode] = [:]
    var isWord = false
}

func addBoldTag(_ s: String, _ words: [String]) -> String {
    let root = TrieNode()
    for w in words {
        var node = root
        for ch in w {
            if node.next[ch] == nil { node.next[ch] = TrieNode() }
            node = node.next[ch]!
        }
        node.isWord = true
    }
    let a = Array(s)
    var bold = [Bool](repeating: false, count: a.count)
    var end = 0
    for i in a.indices {
        var node = root, j = i
        while j < a.count, let child = node.next[a[j]] {
            node = child
            j += 1
            if node.isWord { end = max(end, j) }
        }
        bold[i] = i < end
    }
    return wrap(a, bold)  // wrap from version 1
}
```

<p class="dsa-note">L = longest word. Wins when there are many words.</p><p class="dsa-why"><b>Why does "touching" merge?</b> If one match ends at index 4 and the next starts at index 4, characters 3 and 4 are both bold, so <code>wrap</code> sees no gap and emits a single tag pair.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"aaabbcc"</code>, words = [aaa, aab, bc] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>s[i]</th><th>Matches starting here</th><th>end</th><th>Bold?</th></tr></thead><tbody><tr><td>0</td><td class=mono>a</td><td class=mono>aaa</td><td class=mono>3</td><td class=mono>yes</td></tr><tr><td>1</td><td class=mono>a</td><td class=mono>aab</td><td class=mono>4</td><td class=mono>yes</td></tr><tr><td>2</td><td class=mono>a</td><td class=mono>—</td><td class=mono>4</td><td class=mono>yes</td></tr><tr><td>3</td><td class=mono>b</td><td class=mono>—</td><td class=mono>4</td><td class=mono>yes</td></tr><tr><td>4</td><td class=mono>b</td><td class=mono>bc</td><td class=mono>6</td><td class=mono>yes</td></tr><tr><td>5</td><td class=mono>c</td><td class=mono>—</td><td class=mono>6</td><td class=mono>yes</td></tr><tr class="hit"><td>6</td><td class=mono>c</td><td class=mono>—</td><td class=mono>6</td><td class=mono>no → &lt;b&gt;aaabbc&lt;/b&gt;c ✓</td></tr></tbody></table></div>

<p class="dsa-note">end only grows, so overlapping matches merge automatically.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Mark every character</td><td>O(n·W·L)</td><td>O(n)</td><td>Most direct</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Furthest end</td><td>O(n·W·L)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Trie walk</td><td>O(Σ|w| + n·L)</td><td>O(Σ|w|)</td><td>Many words</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Highlight or merge <b>overlapping matches</b> → keep the furthest covered end (interval merging in one pass). Many patterns → a trie.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No words → s unchanged · matches that only touch still merge · a word longer than s · duplicate words.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#758 Bold Words in String · <a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a> · <a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie</a> · <a href="/notes/dsa/tries/stream-of-characters/">#1032 Stream of Characters</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>end = furthest index any match reaches; bold[i] = i < end. Open a tag where bold starts, close where it ends. Trie for many words.</p></div></div>
