---
{
 "title": "Longest Word in Dictionary",
 "lc": 720,
 "difficulty": "Medium",
 "tags": [
  "Trie",
  "Sorting",
  "Hash set"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Prefix and search",
 "weight": 4,
 "technique": "Grow words one letter at a time",
 "description": "Find the longest word in words that can be built one letter at a time, where every prefix along the way is also in words. On a tie, return the lexicographi",
 "problem": [
  "Find the longest word in <code>words</code> that can be built one letter at a time, where every prefix along the way is also in <code>words</code>. On a tie, return the lexicographically smallest. Return \"\" if none.",
  "\"world\" counts only if w, wo, wor and worl are all words. In a trie, that means every node on the path is a word end. So the answer is the deepest node reachable through word ends only."
 ],
 "constraints": [
  "1 ≤ words.length ≤ 1000; 1 ≤ words[i].length ≤ 30; lowercase."
 ],
 "example": "[\"w\", \"wo\", \"wor\", \"worl\", \"world\"] → \"world\"\n[\"a\", \"banana\", \"app\", \"appl\", \"ap\", \"apply\", \"apple\"] → \"apple\"",
 "exampleNote": "apple and apply both qualify; apple is smaller.",
 "approachCount": 2,
 "best": {
  "time": "O(total chars)",
  "space": "O(26 · nodes)"
 },
 "prev": {
  "title": "Search Suggestions System",
  "url": "/notes/dsa/tries/search-suggestions-system/"
 },
 "next": {
  "title": "Replace Words",
  "url": "/notes/dsa/tries/replace-words/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Sort + set" hue="blue" title="Sort + set of buildable words" time="O(n log n · L)" space="O(n · L)" >}}
<p><b>Idea.</b> after sorting, a word's one-shorter prefix comes before it. A word is buildable if that prefix is already in the buildable set.</p>

<ol><li><code>built = [""]</code>.</li><li>For w in sorted order: if <code>w.dropLast()</code> is built, add w.</li><li>Keep the longest; sorted order makes the first of each length the smallest.</li></ol>

```swift
func longestWord(_ words: [String]) -> String {
    var built: Set<String> = [""], best = ""
    for w in words.sorted()
    where built.contains(String(w.dropLast())) {
        built.insert(w)
        if w.count > best.count { best = w }  // first wins ties
    }
    return best
}
```

<p class="dsa-note">Compact, and easy to get right.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Trie, DFS through word ends only" time="O(total chars)" space="O(26 · nodes)" >}}
<p><b>Idea.</b> put every word in a trie and store the word on its end node. A DFS that only enters children which end a word visits exactly the buildable words, in alphabetical order.</p>

<ol><li>Insert all words; <code>node.word = w</code> at the end.</li><li>DFS from root into children whose <code>word</code> is set.</li><li>Keep the first longest seen (a to z order breaks ties).</li></ol>

```swift
func longestWord(_ words: [String]) -> String {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var word: String? = nil
    }
    let root = Node()
    for w in words {
        var node = root
        for b in w.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
        node.word = w
    }
    var best = ""
    func dfs(_ node: Node) {            // only through word ends
        for child in node.next {
            guard let c = child, let w = c.word else { continue }
            if w.count > best.count { best = w }
            dfs(c)
        }
    }
    dfs(root)
    return best
}
```

<p class="dsa-note">No sorting needed: child order is alphabetical.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[a, banana, app, appl, ap, apply, apple] · approach 1, sorted</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>w</th><th>Prefix built?</th><th>built adds</th><th>best</th></tr></thead><tbody><tr><td>a</td><td>"" yes</td><td>a</td><td>a</td></tr><tr><td>ap</td><td>a yes</td><td>ap</td><td>ap</td></tr><tr><td>app</td><td>ap yes</td><td>app</td><td>app</td></tr><tr><td>appl</td><td>app yes</td><td>appl</td><td>appl</td></tr><tr><td>apple</td><td>appl yes</td><td>apple</td><td>apple</td></tr><tr><td>apply</td><td>appl yes</td><td>apply</td><td>apple (tie)</td></tr><tr class="hit"><td>banana</td><td>banan no</td><td>—</td><td>apple ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Sort + set</td><td>O(n log n·L)</td><td>O(n·L)</td><td>Shortest code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Trie DFS</td><td>O(chars)</td><td>O(26·nodes)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A word is valid only if <b>all its prefixes</b> are valid → trie walk that may only pass through word ends (or sort so prefixes come first).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No one-letter word → "" · several longest → smallest · duplicates don't matter.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · #1858 Longest Word With All Prefixes · #524 Longest Word in Dictionary through Deleting</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sorted: keep w if dropLast(w) is built. Trie: DFS only into children that end a word; first longest wins.</p></div></div>
