---
{
 "title": "Words Within Two Edits of Dictionary",
 "lc": 2452,
 "difficulty": "Medium",
 "tags": [
  "Strings",
  "Trie"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Trie string operations",
 "weight": 8,
 "technique": "Count mismatches, stop at three",
 "description": "All words in queries and dictionary have the same length. An edit changes one letter. Return, in order, the queries that can become some dictionary word wi",
 "problem": [
  "All words in <code>queries</code> and <code>dictionary</code> have the same length. An edit changes one letter. Return, in order, the queries that can become some dictionary word with at most two edits.",
  "With equal lengths, the number of edits is just the number of positions where the letters differ. So each check is a mismatch count that can stop as soon as it passes two."
 ],
 "constraints": [
  "1 ≤ queries.length, dictionary.length ≤ 100; word length ≤ 100; lowercase."
 ],
 "example": "queries = [word, note, ants, wood]\ndictionary = [wood, joke, moat]\n→ [word, note, wood]",
 "exampleNote": "word → wood (1 edit), note → joke (2), wood → wood (0). ants needs more than 2 for every word.",
 "approachCount": 2,
 "best": {
  "time": "O(q · d · L)",
  "space": "O(d · L)"
 },
 "prev": {
  "title": "Find the Length of the Longest Common Prefix",
  "url": "/notes/dsa/tries/find-the-length-of-the-longest-common-prefix/"
 },
 "next": {
  "title": "Maximum XOR of Two Numbers in an Array",
  "url": "/notes/dsa/tries/maximum-xor-of-two-numbers-in-an-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Trie" hue="blue" title="Trie walk with an edit budget" time="O(q · 26 · L · branches)" space="O(26 · nodes)" >}}
<p><b>Idea.</b> walk the dictionary trie, following any child. Matching the query's letter is free; any other child costs one edit. Fail when the budget runs out.</p>

<ol><li>Insert the dictionary.</li><li><code>fits(q, node, k, edits)</code>: at the end → true.</li><li>For each child c: cost = c == q[k] ? 0 : 1; recurse if edits ≥ cost.</li></ol>

```swift
func twoEditWords(_ queries: [String],
                  _ dictionary: [String]) -> [String] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
    }
    let root = Node()
    for w in dictionary {
        var node = root
        for b in w.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
    }
    func fits(_ q: [Int], _ node: Node,
              _ k: Int, _ edits: Int) -> Bool {
        if k == q.count { return true }
        for c in 0..<26 {
            guard let nxt = node.next[c] else { continue }
            let cost = c == q[k] ? 0 : 1
            if edits >= cost && fits(q, nxt, k + 1, edits - cost) {
                return true
            }
        }
        return false
    }
    return queries.filter {
        fits($0.utf8.map { Int($0) - 97 }, root, 0, 2)
    }
}
```

<p class="dsa-note">Shares work across dictionary words with common prefixes, but branches a lot.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Compare with every dictionary word" time="O(q · d · L)" space="O(d · L)" >}}
<p><b>Idea.</b> for each query, look for one dictionary word with at most two differing positions. Stop counting at the third mismatch.</p>

<ol><li>Store dictionary words as byte arrays.</li><li>For each query: any word where mismatches ≤ 2?</li><li>Keep the query if so (order preserved by filter).</li></ol>

```swift
func twoEditWords(_ queries: [String],
                  _ dictionary: [String]) -> [String] {
    let dict = dictionary.map { Array($0.utf8) }
    return queries.filter { q in
        let a = Array(q.utf8)
        return dict.contains { w in
            var diff = 0
            for i in a.indices where a[i] != w[i] {
                diff += 1
                if diff > 2 { return false }   // give up early
            }
            return true
        }
    }
}
```

<p class="dsa-note">10⁶ letter comparisons at the limit; simple and fast.</p><p class="dsa-why"><b>Why not use the trie here?</b> With only 100 words, the trie's branching costs more than it saves. It pays off when the dictionary is large and the budget small.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">query "note" against [wood, joke, moat] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Word</th><th>Mismatches</th><th>≤ 2?</th></tr></thead><tbody><tr><td>wood</td><td class=mono>n/w, t/d → then e/d: 3</td><td class=mono>no, stop</td></tr><tr class="hit"><td>joke</td><td class=mono>n/j, t/k: 2</td><td class=mono>yes ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Trie + budget</td><td>branches</td><td>O(26·nodes)</td><td>Big dictionary</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Compare all</td><td>O(q·d·L)</td><td>O(d·L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Same-length words within <b>k substitutions</b> → count mismatched positions with an early exit (a trie with a budget when the dictionary is huge).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Query in the dictionary → 0 edits, kept · one-letter words always fit · keep queries in input order.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/design-add-and-search-words-data-structure/">#211 Design Add and Search Words Data Structure</a> · <a href="/notes/dsa/string-dp/edit-distance/">#72 Edit Distance</a> · <a href="/notes/dsa/arrays-and-strings-basics/one-edit-distance/">#161 One Edit Distance</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each query: any dictionary word with ≤ 2 mismatched positions; break at the third.</p></div></div>
