---
{
 "title": "Replace Words",
 "lc": 648,
 "difficulty": "Medium",
 "tags": [
  "Trie",
  "Strings"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Trie string operations",
 "weight": 5,
 "technique": "Stop at the first word end on the path",
 "description": "Given dictionary roots and a sentence, replace every word that starts with a root by the shortest such root. Words with no root stay as they are.",
 "problem": [
  "Given dictionary roots and a sentence, replace every word that starts with a root by the <b>shortest</b> such root. Words with no root stay as they are.",
  "Walk each word down a trie of roots. The first node marked as a root end is the shortest root. If the path breaks first, the word has no root."
 ],
 "constraints": [
  "1 ≤ dictionary.length ≤ 1000; roots of length ≤ 100.",
  "Sentence up to 10⁶ characters, words separated by single spaces."
 ],
 "example": "dictionary = [cat, bat, rat]\nsentence = \"the cattle was rattled by the battery\"\n→ \"the cat was rat by the bat\"",
 "exampleNote": "\"cattle\" → cat, \"rattled\" → rat, \"battery\" → bat.",
 "approachCount": 2,
 "best": {
  "time": "O(total chars)",
  "space": "O(26 · nodes)"
 },
 "prev": {
  "title": "Longest Word in Dictionary",
  "url": "/notes/dsa/tries/longest-word-in-dictionary/"
 },
 "next": {
  "title": "Remove Sub-Folders from the Filesystem",
  "url": "/notes/dsa/tries/remove-sub-folders-from-the-filesystem/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set of roots, try every prefix" time="O(words · L²)" space="O(dictionary)" >}}
<p><b>Idea.</b> for each word, try prefixes of length 1, 2, … and return the first that is a root.</p>

<ol><li><code>roots = Set(dictionary)</code>.</li><li>For k = 1…len: if <code>prefix(k)</code> is a root, use it.</li><li>Otherwise keep the word.</li></ol>

```swift
func replaceWords(_ dictionary: [String],
                  _ sentence: String) -> String {
    let roots = Set(dictionary)
    let words = sentence.split(separator: " ").map { w in
        for k in 1...w.count {
            let p = String(w.prefix(k))
            if roots.contains(p) { return p }
        }
        return String(w)
    }
    return words.joined(separator: " ")
}
```

<p class="dsa-note">Building each prefix string costs O(k), hence L² per word.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Trie of roots" time="O(total chars)" space="O(26 · nodes)" >}}
<p><b>Idea.</b> one walk per word. The first <code>isEnd</code> node met is the shortest root; a missing child means no root.</p>

<ol><li>Insert all roots.</li><li>For each word: walk, counting letters; at the first isEnd return the prefix of that length.</li><li>If the walk stops, keep the word.</li></ol>

```swift
func replaceWords(_ dictionary: [String],
                  _ sentence: String) -> String {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    let root = Node()
    for r in dictionary {
        var node = root
        for b in r.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
        node.isEnd = true
    }
    func shortestRoot(_ w: Substring) -> Substring {
        var node = root, len = 0
        for b in w.utf8 {
            guard let nxt = node.next[Int(b) - 97] else { break }
            node = nxt; len += 1
            if node.isEnd { return w.prefix(len) }
        }
        return w
    }
    return sentence.split(separator: " ")
        .map { String(shortestRoot($0)) }
        .joined(separator: " ")
}
```

<p class="dsa-note">Each letter is looked at once, at most.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">roots cat, bat, rat · word "cattle" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Letter</th><th>Node</th><th>isEnd?</th><th>Action</th></tr></thead><tbody><tr><td>c</td><td class=mono>c</td><td class=mono>no</td><td class=mono>go on</td></tr><tr><td>a</td><td class=mono>ca</td><td class=mono>no</td><td class=mono>go on</td></tr><tr class="hit"><td>t</td><td class=mono>cat</td><td class=mono>yes</td><td class=mono>return "cat" ✓</td></tr></tbody></table></div>

<p class="dsa-note">"the": t has no child h in this trie, so "the" stays.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set of roots</td><td>O(words·L²)</td><td>O(dict)</td><td>Short words</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Trie</td><td>O(chars)</td><td>O(26·nodes)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Find the <b>shortest dictionary prefix</b> of each word → walk a trie and stop at the first word end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>A root that is itself a prefix of another root → the shorter one wins automatically · word shorter than any root → unchanged.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · <a href="/notes/dsa/tries/remove-sub-folders-from-the-filesystem/">#1233 Remove Sub-Folders from the Filesystem</a> · <a href="/notes/dsa/tries/longest-word-in-dictionary/">#720 Longest Word in Dictionary</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Trie of roots; walk each word, return at the first isEnd, keep the word if the path breaks.</p></div></div>
