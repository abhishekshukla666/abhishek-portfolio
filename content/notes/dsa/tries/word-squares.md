---
{
 "title": "Word Squares",
 "lc": 425,
 "difficulty": "Hard",
 "tags": [
  "Trie",
  "Backtracking"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Hard trie",
 "weight": 13,
 "technique": "Row k must start with column k",
 "description": "Given unique words of equal length L, return all word squares: L words (repeats allowed) where row k reads the same as column k.",
 "problem": [
  "Given unique words of equal length L, return all word squares: L words (repeats allowed) where row k reads the same as column k.",
  "Once rows 0…k − 1 are chosen, column k is already partly fixed: its first k letters are row 0's k-th letter, row 1's k-th letter, and so on. So row k must start with that prefix. Backtracking needs a fast \"words with this prefix\" lookup."
 ],
 "constraints": [
  "1 ≤ words.length ≤ 1000; 1 ≤ L ≤ 4; lowercase; unique."
 ],
 "example": "[area, lead, wall, lady, ball]\n→ [[ball, area, lead, lady], [wall, area, lead, lady]]",
 "exampleNote": "ball / area / lead / lady reads the same down the columns.",
 "approachCount": 3,
 "best": {
  "time": "O(n · L) to build, then output-sized",
  "space": "O(n · L)"
 },
 "prev": {
  "title": "Concatenated Words",
  "url": "/notes/dsa/tries/concatenated-words/"
 },
 "next": {
  "title": "Palindrome Pairs",
  "url": "/notes/dsa/tries/palindrome-pairs/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtrack, scan all words for the prefix" time="O(n^L · L) in the worst case" space="O(L²)" >}}
<p><b>Idea.</b> for row k, build the prefix from column k of the rows so far and try every word that starts with it.</p>

<ol><li>square empty; build().</li><li>k == L → record.</li><li>prefix = rows' k-th letters; for each word starting with it: add, recurse, remove.</li></ol>

```swift
func wordSquares(_ words: [String]) -> [[String]] {
    let w = words.map { Array($0) }, L = w[0].count
    var square: [[Character]] = [], out: [[String]] = []
    func build() {
        let k = square.count
        if k == L { out.append(square.map { String($0) }); return }
        let prefix = square.map { $0[k] }   // column k so far
        for cand in w where cand.starts(with: prefix) {
            square.append(cand); build(); square.removeLast()
        }
    }
    build()
    return out
}
```

<p class="dsa-note">Each step scans all n words.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Backtrack with a prefix → words map" time="O(n · L²) to build, then output-sized" space="O(n · L²)" >}}
<p><b>Idea.</b> precompute every prefix of every word (including "") and the indices of words with it. Each step is then one lookup.</p>

<ol><li><code>byPrefix[word[..&lt;k]]</code> gets the word's index for k = 0…L.</li><li>Backtrack as before, but iterate only <code>byPrefix[prefix]</code>.</li></ol>

```swift
func wordSquares(_ words: [String]) -> [[String]] {
    let w = words.map { Array($0) }, L = w[0].count
    var byPrefix: [String: [Int]] = [:]
    for (i, word) in w.enumerated() {
        for k in 0...L {
            byPrefix[String(word[..<k]), default: []].append(i)
        }
    }
    var square: [Int] = [], out: [[String]] = []
    func build() {
        let k = square.count
        if k == L { out.append(square.map { words[$0] }); return }
        let prefix = String(square.map { w[$0][k] })
        for i in byPrefix[prefix] ?? [] {
            square.append(i); build(); square.removeLast()
        }
    }
    build()
    return out
}
```

<p class="dsa-note">Simple, with string keys.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Backtrack with a trie that lists word indices" time="O(n · L) to build, then output-sized" space="O(n · L)" >}}
<p><b>Idea.</b> each trie node keeps the indices of the words passing through it. The prefix for row k is found by walking column k down the trie.</p>

<ol><li>Insert each word; append its index on every node passed (root too).</li><li>Row k: walk the trie with letters <code>w[row][k]</code> for the rows chosen.</li><li>Try every index on the node reached.</li></ol>

```swift
func wordSquares(_ words: [String]) -> [[String]] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var ids: [Int] = []             // words through here
    }
    let w = words.map { $0.utf8.map { Int($0) - 97 } }
    let L = w[0].count, root = Node()
    for (i, word) in w.enumerated() {
        var node = root
        node.ids.append(i)
        for c in word {
            if node.next[c] == nil { node.next[c] = Node() }
            node = node.next[c]!
            node.ids.append(i)
        }
    }
    var square: [Int] = [], out: [[String]] = []
    func build() {
        let k = square.count
        if k == L { out.append(square.map { words[$0] }); return }
        var node: Node? = root
        for i in square { node = node?.next[w[i][k]] }  // column k
        for i in node?.ids ?? [] {
            square.append(i); build(); square.removeLast()
        }
    }
    build()
    return out
}
```

<p class="dsa-note">No string keys; same lookups.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[area, lead, wall, lady, ball] · first row ball · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row k</th><th>Prefix (column k)</th><th>Candidates</th><th>Pick</th></tr></thead><tbody><tr><td>0</td><td class=mono>""</td><td class=mono>all five</td><td class=mono>ball</td></tr><tr><td>1</td><td class=mono>a</td><td class=mono>area</td><td class=mono>area</td></tr><tr><td>2</td><td class=mono>le</td><td class=mono>lead</td><td class=mono>lead</td></tr><tr class="hit"><td>3</td><td class=mono>lad</td><td class=mono>lady</td><td class=mono>lady → square ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan words</td><td>n per step</td><td>O(L²)</td><td>Very few words</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix map</td><td>O(1) lookup</td><td>O(n·L²)</td><td>Simplest fast version</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Trie with ids</td><td>O(L) lookup</td><td>O(n·L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Backtracking where each step needs <b>all words with a given prefix</b> → trie (or prefix map) storing word lists per prefix.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>L = 1 → every word is a square · the same word may appear in several rows · no square → [].</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/word-search-ii/">#212 Word Search II</a> · <a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · #422 Valid Word Square</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Row k's prefix = column k so far; look up words with that prefix (trie node ids); add, recurse, remove.</p></div></div>
