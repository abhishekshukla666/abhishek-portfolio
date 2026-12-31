---
{
 "title": "Word Search II",
 "lc": 212,
 "difficulty": "Hard",
 "tags": [
  "Trie",
  "Backtracking",
  "Grid DFS"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Hard trie",
 "weight": 10,
 "technique": "One DFS, guided by a trie of all words",
 "description": "Return every word from words that can be traced on the letter board through horizontally or vertically adjacent cells, using each cell at most once per wor",
 "problem": [
  "Return every word from <code>words</code> that can be traced on the letter <code>board</code> through horizontally or vertically adjacent cells, using each cell at most once per word.",
  "Searching each word separately repeats the same paths again and again. Put all words in a trie and run one DFS from each cell: a path only continues while it is a prefix of some word, and each word end reached is a found word."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 12; 1 ≤ words.length ≤ 3 · 10⁴; word length ≤ 10.",
  "Lowercase letters; words are unique."
 ],
 "example": "board =\n  o a a n\n  e t a e\n  i h k r\n  i f l v\nwords = [oath, pea, eat, rain] → [oath, eat]",
 "exampleNote": "pea and rain cannot be traced.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n · 3^L)",
  "space": "O(total chars)"
 },
 "prev": {
  "title": "Maximum XOR of Two Numbers in an Array",
  "url": "/notes/dsa/tries/maximum-xor-of-two-numbers-in-an-array/"
 },
 "next": {
  "title": "Stream of Characters",
  "url": "/notes/dsa/tries/stream-of-characters/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Word Search I for every word" time="O(W · m · n · 4^L)" space="O(L)" >}}
<p><b>Idea.</b> for each word, try a backtracking DFS from every cell, marking cells used on the current path.</p>

<ol><li>dfs(w, k, r, c): out of bounds or wrong letter → false; k == len → true.</li><li>Mark the cell, try four directions, unmark (<code>defer</code>).</li><li>Keep words found from some cell.</li></ol>

```swift
func findWords(_ board: [[Character]],
               _ words: [String]) -> [String] {
    var b = board
    let m = b.count, n = b[0].count
    func dfs(_ w: [Character], _ k: Int,
             _ r: Int, _ c: Int) -> Bool {
        if k == w.count { return true }
        guard r >= 0, r < m, c >= 0, c < n,
              b[r][c] == w[k] else { return false }
        b[r][c] = "#"                   // used on this path
        defer { b[r][c] = w[k] }
        return dfs(w, k + 1, r + 1, c) || dfs(w, k + 1, r - 1, c)
            || dfs(w, k + 1, r, c + 1) || dfs(w, k + 1, r, c - 1)
    }
    return words.filter { word in
        let w = Array(word)
        for r in 0..<m {
            for c in 0..<n where dfs(w, 0, r, c) { return true }
        }
        return false
    }
}
```

<p class="dsa-note">3 · 10⁴ words × 144 cells × branching: far too slow at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Trie of words + one DFS, with pruning" time="O(m · n · 3^L)" space="O(total chars)" >}}
<p><b>Idea.</b> the DFS carries a trie node instead of a word. A missing child ends the path at once. A node holding a word is a hit; clear it so the word is reported once, and delete branches that become empty.</p>

<ol><li>Insert all words; store the word on its end node.</li><li>dfs(r, c, parent): no child for this letter → return. Word here → record, set to nil.</li><li>Mark the cell, recurse on neighbours, unmark.</li><li>If the child now has no children and no word, remove it from parent.</li></ol>

```swift
func findWords(_ board: [[Character]],
               _ words: [String]) -> [String] {
    final class Node {
        var next: [Character: Node] = [:]
        var word: String? = nil
    }
    let root = Node()
    for w in words {
        var node = root
        for ch in w {
            if node.next[ch] == nil { node.next[ch] = Node() }
            node = node.next[ch]!
        }
        node.word = w
    }
    var b = board, found: [String] = []
    let m = b.count, n = b[0].count
    let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    func dfs(_ r: Int, _ c: Int, _ parent: Node) {
        let ch = b[r][c]
        guard let node = parent.next[ch] else { return }
        if let w = node.word { found.append(w); node.word = nil }
        b[r][c] = "#"
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n {
                dfs(nr, nc, node)
            }
        }
        b[r][c] = ch
        if node.next.isEmpty && node.word == nil {
            parent.next[ch] = nil       // prune a used-up branch
        }
    }
    for r in 0..<m {
        for c in 0..<n { dfs(r, c, root) }
    }
    return found
}
```

<p class="dsa-note">Pruning matters: without it, found words keep costing DFS time.</p><p class="dsa-why"><b>Why 3^L and not 4^L?</b> After the first step, one direction is the cell you came from, which is marked.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">words oath, pea, eat, rain · start at (0, 0) 'o' · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Cell</th><th>Letter</th><th>Trie node</th><th>Event</th></tr></thead><tbody><tr><td>(0,0)</td><td class=mono>o</td><td class=mono>o</td><td class=mono>go on</td></tr><tr><td>(0,1)</td><td class=mono>a</td><td class=mono>oa</td><td class=mono>go on</td></tr><tr><td>(1,1)</td><td class=mono>t</td><td class=mono>oat</td><td class=mono>go on</td></tr><tr class="hit"><td>(2,1)</td><td class=mono>h</td><td class=mono>oath</td><td class=mono>found oath, prune ✓</td></tr></tbody></table></div>

<p class="dsa-note">From (1,0) 'e', the path e → a → t finds eat later in the same scan.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Per word</td><td>O(W·m·n·4^L)</td><td>O(L)</td><td>One or two words</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Trie + one DFS</td><td>O(m·n·3^L)</td><td>O(chars)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Find <b>many words</b> in one grid → trie of the words, a single backtracking DFS that follows trie children.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Same word reachable twice → report once (clear node.word) · word longer than the cells → never found · one-cell board.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/word-search/">#79 Word Search</a> · <a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · <a href="/notes/dsa/tries/design-add-and-search-words-data-structure/">#211 Design Add and Search Words Data Structure</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>DFS carries a trie node; missing child → stop; node.word → record and clear; mark, recurse, unmark, prune empty child.</p></div></div>
