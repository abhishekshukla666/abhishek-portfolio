---
{
 "title": "Concatenated Words",
 "lc": 472,
 "difficulty": "Hard",
 "tags": [
  "Trie",
  "DP",
  "Word break"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Hard trie",
 "weight": 12,
 "technique": "Word Break using only shorter words",
 "description": "Return every word in the list that is made by joining at least two shorter words from the same list (words may repeat).",
 "problem": [
  "Return every word in the list that is made by joining at least two shorter words from the same list (words may repeat).",
  "That is Word Break with the list as the dictionary, except a word may not use itself. Process words from shortest to longest and only allow the words added so far: then any successful split uses at least two pieces."
 ],
 "constraints": [
  "1 ≤ words.length ≤ 10⁴; word length ≤ 30; total ≤ 10⁵ chars.",
  "Words are unique."
 ],
 "example": "[cat, cats, catsdogcats, dog, dogcatsdog, hippopotamuses, rat, ratcatdogcat]\n→ [catsdogcats, dogcatsdog, ratcatdogcat]",
 "exampleNote": "catsdogcats = cats + dog + cats.",
 "approachCount": 2,
 "best": {
  "time": "O(n · L²)",
  "space": "O(26 · nodes)"
 },
 "prev": {
  "title": "Stream of Characters",
  "url": "/notes/dsa/tries/stream-of-characters/"
 },
 "next": {
  "title": "Word Squares",
  "url": "/notes/dsa/tries/word-squares/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort by length, Word Break with a set" time="O(n · L³)" space="O(total chars)" >}}
<p><b>Idea.</b> ok[i] means the first i letters split into dictionary words. ok[i] is true if some ok[j] is true and word[j..&lt;i] is in the set of shorter words.</p>

<ol><li>Sort by length.</li><li>For each word: ok[0] = true; fill ok[1…n].</li><li>ok[n] → concatenated. Then add the word to the set.</li></ol>

```swift
func findAllConcatenatedWordsInADict(
    _ words: [String]
) -> [String] {
    var dict = Set<String>(), out: [String] = []
    for w in words.sorted(by: { $0.count < $1.count }) {
        let s = Array(w), n = s.count
        var ok = [Bool](repeating: false, count: n + 1)
        ok[0] = true
        for i in stride(from: 1, through: n, by: 1) {
            for j in 0..<i
            where ok[j] && dict.contains(String(s[j..<i])) {
                ok[i] = true; break
            }
        }
        if n > 0 && ok[n] { out.append(w) }
        dict.insert(w)
    }
    return out
}
```

<p class="dsa-note">Making each substring costs O(L), hence L³.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort by length, Word Break walking a trie" time="O(n · L²)" space="O(26 · nodes)" >}}
<p><b>Idea.</b> from each reachable position i, walk the trie forward along the word. Every word end met marks a new reachable position, without building substrings.</p>

<ol><li>Sort by length; trie starts empty.</li><li>For each word: ok[0] = true; for every reachable i, walk the trie from i and set ok[j] at each isEnd.</li><li>ok[n] → concatenated. Then insert the word.</li></ol>

```swift
func findAllConcatenatedWordsInADict(
    _ words: [String]
) -> [String] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    let root = Node()
    var out: [String] = []
    for w in words.sorted(by: { $0.count < $1.count }) {
        let s = w.utf8.map { Int($0) - 97 }, n = s.count
        var ok = [Bool](repeating: false, count: n + 1)
        ok[0] = true
        for i in 0..<n where ok[i] {    // walk the trie from i
            var node = root, j = i
            while j < n, let nxt = node.next[s[j]] {
                node = nxt; j += 1
                if node.isEnd { ok[j] = true }
            }
        }
        if n > 0 && ok[n] { out.append(w) }
        var node = root                 // then add w itself
        for c in s {
            if node.next[c] == nil { node.next[c] = Node() }
            node = node.next[c]!
        }
        node.isEnd = true
    }
    return out
}
```

<p class="dsa-note">Each start walks at most L letters: L² per word.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"catsdogcats" with cat, cats, dog in the trie · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>From i</th><th>Walk</th><th>Marks</th></tr></thead><tbody><tr><td>0</td><td class=mono>c-a-t (end), c-a-t-s (end)</td><td class=mono>ok[3], ok[4]</td></tr><tr><td>3</td><td class=mono>s… no word starts with s</td><td class=mono>—</td></tr><tr><td>4</td><td class=mono>d-o-g (end)</td><td class=mono>ok[7]</td></tr><tr><td>7</td><td class=mono>c-a-t (end), c-a-t-s (end)</td><td class=mono>ok[10], ok[11]</td></tr><tr class="hit"><td>end</td><td class=mono>ok[11] true</td><td class=mono>concatenated ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Word Break + set</td><td>O(n·L³)</td><td>O(chars)</td><td>Short words</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Word Break + trie</td><td>O(n·L²)</td><td>O(26·nodes)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Which words <b>split into other words</b> of the same list → sort by length, Word Break against the words seen so far.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty string in the input must not count as a piece (skip n == 0) · a word can reuse the same piece ("aaaa" from "a") · single word list → none.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/word-break/">#139 Word Break</a> · <a href="/notes/dsa/string-dp/word-break-ii/">#140 Word Break II</a> · <a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort by length; ok[0] = true; from each ok[i] walk the trie, set ok[j] at word ends; ok[n] → answer; then insert.</p></div></div>
