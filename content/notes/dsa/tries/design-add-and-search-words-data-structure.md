---
{
 "title": "Design Add and Search Words Data Structure",
 "lc": 211,
 "difficulty": "Medium",
 "tags": [
  "Trie",
  "DFS"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Prefix and search",
 "weight": 2,
 "technique": "Branch into every child on '.'",
 "description": "Support addWord(word) and search(pattern), where the pattern may contain '.' to match any single letter.",
 "problem": [
  "Support <code>addWord(word)</code> and <code>search(pattern)</code>, where the pattern may contain <code>'.'</code> to match any single letter.",
  "Without dots this is trie search. A dot means \"any child\", so the walk becomes a DFS: at a dot try all children, at a letter follow one. With at most two dots per query, the branching stays small."
 ],
 "constraints": [
  "1 ≤ word.length ≤ 25; lowercase letters, and '.' in searches.",
  "At most 2 dots per search; at most 10⁴ calls."
 ],
 "example": "addWord(\"bad\"), addWord(\"dad\"), addWord(\"mad\")\nsearch(\"pad\") → false\nsearch(\"bad\") → true\nsearch(\".ad\") → true\nsearch(\"b..\") → true",
 "exampleNote": "\".ad\" matches bad, dad and mad; one match is enough.",
 "approachCount": 3,
 "best": {
  "time": "O(L) per search without dots; O(26² · L) with two",
  "space": "O(26 · nodes)"
 },
 "prev": {
  "title": "Implement Trie (Prefix Tree)",
  "url": "/notes/dsa/tries/implement-trie-prefix-tree/"
 },
 "next": {
  "title": "Search Suggestions System",
  "url": "/notes/dsa/tries/search-suggestions-system/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare with every stored word" time="O(n · L) per search" space="O(total chars)" >}}
<p><b>Idea.</b> a word matches if it has the same length and agrees with the pattern at every non-dot position.</p>

<ol><li>Store words as byte arrays.</li><li>search: any word with equal length where each pair is equal or the pattern has '.'.</li></ol>

```swift
class WordDictionary {
    private var words: [[UInt8]] = []

    func addWord(_ word: String) {
        words.append(Array(word.utf8))
    }

    func search(_ word: String) -> Bool {
        let p = Array(word.utf8), dot = UInt8(ascii: ".")
        return words.contains { w in
            w.count == p.count &&
                zip(w, p).allSatisfy { $1 == dot || $0 == $1 }
        }
    }
}
```

<p class="dsa-note">Every search touches every word.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Bucket words by length" time="O(k · L) per search, k = words of that length" space="O(total chars)" >}}
<p><b>Idea.</b> only words of the pattern's length can match, so group them by length first.</p>

<ol><li><code>byLength[count]</code> holds the words of that length.</li><li>search: compare only inside the matching bucket.</li></ol>

```swift
class WordDictionary {
    private var byLength: [Int: [[UInt8]]] = [:]

    func addWord(_ word: String) {
        let w = Array(word.utf8)
        byLength[w.count, default: []].append(w)
    }

    func search(_ word: String) -> Bool {
        let p = Array(word.utf8), dot = UInt8(ascii: ".")
        return (byLength[p.count] ?? []).contains { w in
            zip(w, p).allSatisfy { $1 == dot || $0 == $1 }
        }
    }
}
```

<p class="dsa-note">A cheap filter that helps when lengths vary a lot.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Trie + DFS on dots" time="O(L) per search without dots; O(26² · L) with two" space="O(26 · nodes)" >}}
<p><b>Idea.</b> letters follow one child; a dot tries every child. Shared prefixes are checked once, not once per word.</p>

<ol><li>addWord: normal trie insert.</li><li>dfs(node, k): at the end return isEnd.</li><li>Letter: follow that child or fail. Dot: true if any child's dfs(k + 1) is true.</li></ol>

```swift
class WordDictionary {
    private final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    private let root = Node()

    func addWord(_ word: String) {
        var node = root
        for b in word.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
        node.isEnd = true
    }

    func search(_ word: String) -> Bool {
        let p = Array(word.utf8)
        func dfs(_ node: Node, _ k: Int) -> Bool {
            if k == p.count { return node.isEnd }
            if p[k] == UInt8(ascii: ".") {      // any child
                return node.next.contains {
                    $0.map { dfs($0, k + 1) } ?? false
                }
            }
            guard let nxt = node.next[Int(p[k]) - 97] else {
                return false
            }
            return dfs(nxt, k + 1)
        }
        return dfs(root, 0)
    }
}
```

<p class="dsa-note"><code>contains</code> stops at the first child that matches.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">trie holds bad, dad, mad · search "b.." · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>k</th><th>Pattern char</th><th>Nodes tried</th><th>Survive</th></tr></thead><tbody><tr><td>0</td><td class=mono>b</td><td class=mono>root → b</td><td class=mono>b</td></tr><tr><td>1</td><td class=mono>.</td><td class=mono>children of b: a</td><td class=mono>ba</td></tr><tr><td>2</td><td class=mono>.</td><td class=mono>children of ba: d</td><td class=mono>bad</td></tr><tr class="hit"><td>3</td><td class=mono>end</td><td class=mono>bad.isEnd</td><td class=mono>true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Compare all</td><td>O(n·L)</td><td>O(chars)</td><td>Very few words</td></tr><tr><td><span class="dsa-dot hue-amber"></span>By length</td><td>O(k·L)</td><td>O(chars)</td><td>Lengths vary</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Trie + DFS</td><td>O(L) to O(26²·L)</td><td>O(26·nodes)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pattern search with a <b>wildcard for one letter</b> over a growing word set → trie, and branch into all children only at the wildcard.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Pattern of only dots → any word of that length · pattern longer than every word → false · a prefix that exists but isn't a word → false.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · <a href="/notes/dsa/tries/word-search-ii/">#212 Word Search II</a> · <a href="/notes/dsa/string-dp/regular-expression-matching/">#10 Regular Expression Matching</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dfs(node, k): end → isEnd; '.' → any child dfs(k + 1); letter → that child or false.</p></div></div>
