---
{
 "title": "Design Search Autocomplete System",
 "lc": 642,
 "difficulty": "Hard",
 "tags": [
  "Trie",
  "Sorting",
  "Premium"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Complex system design",
 "weight": 17,
 "technique": "Walk a trie as the user types; rank what's below the node",
 "description": "Built from past sentences and how often each was typed. input(c) appends c to the current query and returns the top 3 past sentences starting with it: most",
 "problem": [
  "Built from past sentences and how often each was typed. input(c) appends c to the current query and returns the top 3 past sentences starting with it: most typed first, ties by ASCII order. input(\"#\") ends the sentence, records it once more, resets, and returns [].",
  "Keeping the trie node for what's been typed means each new character is one step down, and only sentences below that node are candidates. If the path breaks, nothing matches until \"#\"."
 ],
 "constraints": [
  "Sentences use lowercase letters and spaces; up to 100 sentences of length ≤ 100; up to 5000 calls.",
  "LeetCode Premium problem."
 ],
 "example": "\"i love you\" 5, \"island\" 3,\n\"iroman\" 2, \"i love leetcode\" 2\ninput(\"i\") → [\"i love you\",\n  \"island\", \"i love leetcode\"]\ninput(\" \") → [\"i love you\",\n  \"i love leetcode\"]\ninput(\"a\") → []\ninput(\"#\") → []  // saves \"i a\"",
 "exampleNote": "A trie keeps a child per next character; each node knows how many times its exact sentence was typed.",
 "approachCount": 2,
 "best": {
  "time": "O(subtree) per input",
  "space": "O(N · L)"
 },
 "prev": {
  "title": "Range Module",
  "url": "/notes/dsa/data-structure-design/range-module/"
 },
 "next": {
  "title": "Design In-Memory File System",
  "url": "/notes/dsa/data-structure-design/design-in-memory-file-system/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dictionary of sentences; filter and sort each time" time="O(N · L) per input" space="O(N · L)" >}}
<p><b>Idea.</b> on each character, filter all sentences by the current prefix and sort them by (count desc, text asc).</p>

<ol><li>#: count[typed] += 1; reset; [].</li><li>Else append c; filter hasPrefix; sort; prefix 3.</li></ol>

```swift
class AutocompleteSystem {
    private var count: [String: Int] = [:]
    private var typed = ""
    init(_ sentences: [String], _ times: [Int]) {
        for (s, t) in zip(sentences, times) { count[s, default: 0] += t }
    }
    func input(_ c: Character) -> [String] {
        if c == "#" {
            count[typed, default: 0] += 1; typed = ""
            return []
        }
        typed.append(c)
        return count.keys.filter { $0.hasPrefix(typed) }
            .sorted { a, b in
                count[a]! != count[b]! ? count[a]! > count[b]! : a < b
            }
            .prefix(3).map { $0 }
    }
}
```

<p class="dsa-note">N sentences of length L, checked on every keystroke.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Trie with a cursor node" time="O(subtree) per input" space="O(N · L)" >}}
<p><b>Idea.</b> cur follows the typed prefix one child per character (nil once it breaks). Collect sentences in cur's subtree and rank them. "#" inserts the sentence and resets cur to the root.</p>

<ol><li>cur = cur?.kids[c]; nil → [].</li><li>DFS below cur collecting (sentence, count).</li><li>Sort and take 3. On #: add(typed, 1).</li></ol>

```swift
final class TrieNode {
    var kids: [Character: TrieNode] = [:]
    var count = 0  // times this exact sentence was typed
}

class AutocompleteSystem {
    private let root = TrieNode()
    private var cur: TrieNode?  // node for the typed prefix
    private var typed = ""
    init(_ sentences: [String], _ times: [Int]) {
        for (s, t) in zip(sentences, times) { add(s, t) }
        cur = root
    }
    func input(_ c: Character) -> [String] {
        if c == "#" {
            add(typed, 1); typed = ""; cur = root
            return []
        }
        typed.append(c)
        cur = cur?.kids[c]
        guard let node = cur else { return [] }  // no match
        var found: [(String, Int)] = []
        collect(node, typed, &found)
        return found.sorted { $0.1 != $1.1 ? $0.1 > $1.1 : $0.0 < $1.0 }
            .prefix(3).map { $0.0 }
    }
    private func add(_ s: String, _ times: Int) {
        var node = root
        for ch in s {
            if node.kids[ch] == nil { node.kids[ch] = TrieNode() }
            node = node.kids[ch]!
        }
        node.count += times
    }
    private func collect(_ node: TrieNode, _ prefix: String,
                         _ out: inout [(String, Int)]) {
        if node.count > 0 { out.append((prefix, node.count)) }
        for (ch, kid) in node.kids {
            collect(kid, prefix + String(ch), &out)
        }
    }
}
```

<p class="dsa-note">Caching the top 3 at each node makes queries O(1) at the cost of updating every node on insert.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Input</th><th>cur</th><th>Collected (count)</th><th>Returns</th></tr></thead><tbody><tr><td>i</td><td>node "i"</td><td>i love you 5, island 3, iroman 2, i love leetcode 2</td><td>top 3</td></tr><tr><td>space</td><td>node "i "</td><td>i love you 5, i love leetcode 2</td><td>both</td></tr><tr><td>a</td><td>nil</td><td></td><td>[]</td></tr><tr class="hit"><td>#</td><td>root</td><td>adds "i a" with count 1</td><td>[] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Filter + sort</td><td>O(N · L)</td><td>O(N · L)</td><td>Few sentences</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Trie + cursor</td><td>O(subtree)</td><td>O(N · L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Prefix suggestions while typing → <b>trie</b>; keep the current node instead of re-walking from the root.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Prefix with no match until # · ties ranked by ASCII (space sorts before letters) · fewer than 3 matches.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · <a href="/notes/dsa/tries/search-suggestions-system/">#1268 Search Suggestions System</a> · <a href="/notes/dsa/heaps-and-priority-queues/top-k-frequent-words/">#692 Top K Frequent Words</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>cur = cur?.kids[c]; collect below cur; sort (count desc, text asc); # → insert and reset.</p></div></div>
