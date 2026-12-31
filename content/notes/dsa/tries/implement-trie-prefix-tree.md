---
{
 "title": "Implement Trie (Prefix Tree)",
 "lc": 208,
 "difficulty": "Medium",
 "tags": [
  "Trie",
  "Design"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Trie implementation",
 "weight": 1,
 "technique": "One node per prefix, an end flag per word",
 "description": "Build a Trie with insert(word), search(word) (was this exact word inserted?) and startsWith(prefix) (was any word with this prefix inserted?).",
 "problem": [
  "Build a <code>Trie</code> with <code>insert(word)</code>, <code>search(word)</code> (was this exact word inserted?) and <code>startsWith(prefix)</code> (was any word with this prefix inserted?).",
  "A trie stores words letter by letter down a tree, so words that share a prefix share the path. Every node is one prefix. A flag on the node says whether a whole word ends there. Both queries walk at most L nodes, however many words are stored."
 ],
 "constraints": [
  "1 ≤ word.length, prefix.length ≤ 2000; lowercase letters.",
  "At most 3 · 10⁴ calls in total."
 ],
 "example": "insert(\"apple\")\nsearch(\"apple\") → true\nsearch(\"app\") → false\nstartsWith(\"app\") → true\ninsert(\"app\")\nsearch(\"app\") → true",
 "exampleNote": "\"app\" is a prefix of \"apple\" but only counts as a word once it is inserted.",
 "approachCount": 3,
 "best": {
  "time": "O(L) per call",
  "space": "O(26 · nodes)"
 },
 "prev": null,
 "next": {
  "title": "Design Add and Search Words Data Structure",
  "url": "/notes/dsa/tries/design-add-and-search-words-data-structure/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="A set of words" time="insert / search O(L), startsWith O(n · L)" space="O(total chars)" >}}
<p><b>Idea.</b> a <code>Set</code> answers exact search directly. For a prefix there is no shortcut: check every stored word.</p>

<ol><li>insert: add to the set.</li><li>search: <code>contains</code>.</li><li>startsWith: any stored word that <code>hasPrefix</code>.</li></ol>

```swift
class Trie {
    private var words = Set<String>()

    func insert(_ word: String) { words.insert(word) }

    func search(_ word: String) -> Bool { words.contains(word) }

    func startsWith(_ prefix: String) -> Bool {
        words.contains { $0.hasPrefix(prefix) }
    }
}
```

<p class="dsa-note">Fine for exact lookups; the prefix query is what a trie fixes.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Trie with dictionary children" time="O(L) per call" space="O(total chars)" >}}
<p><b>Idea.</b> each node maps a character to the next node. Walking a word either finds every letter or stops at the first missing one.</p>

<ol><li>insert: walk, creating missing nodes; mark the last node <code>isEnd</code>.</li><li><code>find(s)</code>: walk; return nil at the first missing letter.</li><li>search: the node exists <b>and</b> isEnd. startsWith: the node exists.</li></ol>

```swift
class Trie {
    private final class Node {
        var next: [Character: Node] = [:]
        var isEnd = false
    }
    private let root = Node()

    func insert(_ word: String) {
        var node = root
        for c in word {
            if node.next[c] == nil { node.next[c] = Node() }
            node = node.next[c]!
        }
        node.isEnd = true
    }

    private func find(_ s: String) -> Node? {
        var node = root
        for c in s {
            guard let nxt = node.next[c] else { return nil }
            node = nxt
        }
        return node
    }

    func search(_ word: String) -> Bool {
        find(word)?.isEnd == true
    }

    func startsWith(_ prefix: String) -> Bool {
        find(prefix) != nil
    }
}
```

<p class="dsa-note">Works for any alphabet. Dictionary lookups cost more than array indexing.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Trie with 26-slot arrays" time="O(L) per call" space="O(26 · nodes)" >}}
<p><b>Idea.</b> the same tree, but children live in a fixed array indexed by <code>letter − 'a'</code>. Reading UTF-8 bytes avoids Character work.</p>

<ol><li>Index = byte − 97.</li><li>insert, find, search and startsWith exactly as before.</li></ol>

```swift
class Trie {
    private final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    private let root = Node()

    func insert(_ word: String) {
        var node = root
        for b in word.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
        node.isEnd = true
    }

    private func find(_ s: String) -> Node? {
        var node = root
        for b in s.utf8 {
            guard let nxt = node.next[Int(b) - 97] else {
                return nil
            }
            node = nxt
        }
        return node
    }

    func search(_ word: String) -> Bool {
        find(word)?.isEnd == true
    }

    func startsWith(_ prefix: String) -> Bool {
        find(prefix) != nil
    }
}
```

<p class="dsa-note">The usual choice for lowercase-only input: no hashing per step.</p><p class="dsa-why"><b>Why a class, not a struct?</b> Nodes are shared and mutated through references while walking. With a struct, <code>node = node.next[i]!</code> would copy the subtree.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example calls · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Walk</th><th>Result</th></tr></thead><tbody><tr><td>insert apple</td><td class=mono>root→a→p→p→l→e, mark e</td><td class=mono>—</td></tr><tr><td>search app</td><td class=mono>reach a→p→p, isEnd false</td><td class=mono>false</td></tr><tr><td>startsWith app</td><td class=mono>reach a→p→p</td><td class=mono>true</td></tr><tr><td>insert app</td><td class=mono>path exists, mark second p</td><td class=mono>—</td></tr><tr class="hit"><td>search app</td><td class=mono>reach a→p→p, isEnd true</td><td class=mono>true ✓</td></tr></tbody></table></div>

<p class="dsa-note">Inserting "app" creates no node; it only sets a flag on the path "apple" already made.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set</td><td>startsWith O(n·L)</td><td>O(chars)</td><td>Exact lookups only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Dictionary trie</td><td>O(L)</td><td>O(chars)</td><td>Large or unknown alphabet</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Array trie</td><td>O(L)</td><td>O(26·nodes)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Many queries about <b>prefixes</b> of a fixed word list, or words that share beginnings → a trie, one node per prefix.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>search on a prefix that exists but was never inserted → false · startsWith("") → true once anything exists · inserting the same word twice is harmless.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/design-add-and-search-words-data-structure/">#211 Design Add and Search Words Data Structure</a> · <a href="/notes/dsa/tries/search-suggestions-system/">#1268 Search Suggestions System</a> · <a href="/notes/dsa/tries/replace-words/">#648 Replace Words</a> · <a href="/notes/dsa/tries/word-search-ii/">#212 Word Search II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Node = 26 children + isEnd. insert walks and creates; search = find(word)?.isEnd; startsWith = find(prefix) != nil.</p></div></div>
