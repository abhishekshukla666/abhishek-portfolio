---
{
 "title": "Stream of Characters",
 "lc": 1032,
 "difficulty": "Hard",
 "tags": [
  "Trie",
  "Design",
  "Strings"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Hard trie",
 "weight": 11,
 "technique": "Trie of reversed words, read the stream backwards",
 "description": "Build StreamChecker(words). Each query(letter) appends a letter to a stream and returns true if some word is a suffix of the stream so far.",
 "problem": [
  "Build <code>StreamChecker(words)</code>. Each <code>query(letter)</code> appends a letter to a stream and returns true if some word is a suffix of the stream so far.",
  "A suffix ends at the newest letter, so read the stream from the newest letter backwards. Store the words reversed in a trie; the backward walk then follows the trie and succeeds at the first word end."
 ],
 "constraints": [
  "1 ≤ words.length ≤ 2000; word length ≤ 200; lowercase.",
  "At most 4 · 10⁴ queries."
 ],
 "example": "words = [cd, f, kl]\nquery a → false, b → false, c → false, d → true,\ne → false, f → true, … k → false, l → true",
 "exampleNote": "After d, the stream ends in \"cd\".",
 "approachCount": 2,
 "best": {
  "time": "O(L) per query",
  "space": "O(total chars + stream)"
 },
 "prev": {
  "title": "Word Search II",
  "url": "/notes/dsa/tries/word-search-ii/"
 },
 "next": {
  "title": "Concatenated Words",
  "url": "/notes/dsa/tries/concatenated-words/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every word as a suffix" time="O(W · L) per query" space="O(stream + words)" >}}
<p><b>Idea.</b> append the letter, then ask each word whether it matches the end of the stream.</p>

<ol><li>Keep the stream as an array.</li><li>query: any word w with <code>stream.suffix(w.count) == w</code>.</li></ol>

```swift
class StreamChecker {
    private let words: [[Character]]
    private var stream: [Character] = []

    init(_ words: [String]) {
        self.words = words.map { Array($0) }
    }

    func query(_ letter: Character) -> Bool {
        stream.append(letter)
        return words.contains { w in
            w.count <= stream.count &&
                stream.suffix(w.count).elementsEqual(w)
        }
    }
}
```

<p class="dsa-note">2000 words × 200 letters per query: slow at 4 · 10⁴ queries.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Reversed-word trie, walk back from the newest letter" time="O(L) per query" space="O(total chars + stream)" >}}
<p><b>Idea.</b> insert each word reversed. On a query, start at the newest letter and step back while the trie has a child; hitting a word end means that word is a suffix.</p>

<ol><li>init: insert reversed words; remember the longest length.</li><li>query: append; walk back from the end, at most maxLen letters.</li><li>True at the first <code>isEnd</code>; false when the path breaks.</li></ol>

```swift
class StreamChecker {
    private final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    private let root = Node()
    private var stream: [Int] = []
    private var maxLen = 0

    init(_ words: [String]) {
        for w in words {
            var node = root
            for b in w.utf8.reversed() {    // store reversed
                let i = Int(b) - 97
                if node.next[i] == nil { node.next[i] = Node() }
                node = node.next[i]!
            }
            node.isEnd = true
            maxLen = max(maxLen, w.utf8.count)
        }
    }

    func query(_ letter: Character) -> Bool {
        stream.append(Int(letter.asciiValue!) - 97)
        var node = root, i = stream.count - 1
        while i >= 0, stream.count - i <= maxLen,
              let nxt = node.next[stream[i]] {
            if nxt.isEnd { return true }
            node = nxt; i -= 1
        }
        return false
    }
}
```

<p class="dsa-note">Aho-Corasick also solves this in O(1) amortised per letter, with much more code.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">words cd, f, kl → trie of dc, f, lk · stream "abcd" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step back</th><th>Letter</th><th>Trie node</th><th>isEnd?</th></tr></thead><tbody><tr><td>1</td><td class=mono>d</td><td class=mono>d</td><td class=mono>no</td></tr><tr class="hit"><td>2</td><td class=mono>c</td><td class=mono>dc</td><td class=mono>yes → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">On the query 'e' the first step already fails: no reversed word starts with e.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Check all suffixes</td><td>O(W·L) per query</td><td>O(words)</td><td>Few short words</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Reversed trie</td><td>O(L) per query</td><td>O(chars)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Does the stream <b>end with</b> any of these words?" → reversed trie, walk back from the newest character.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Word longer than the stream so far → can't match yet · overlapping words: the shortest match returns first · stream can be capped at maxLen letters.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · <a href="/notes/dsa/tries/word-search-ii/">#212 Word Search II</a> · #745 Prefix and Suffix Search</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Insert words reversed; per query walk from the last letter backwards; true at the first isEnd.</p></div></div>
