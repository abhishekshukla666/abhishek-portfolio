---
{
 "title": "Search Suggestions System",
 "lc": 1268,
 "difficulty": "Medium",
 "tags": [
  "Trie",
  "Sorting",
  "Binary search"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Prefix and search",
 "weight": 3,
 "technique": "Sorted list + moving lower bound",
 "description": "After each character typed of searchWord, suggest up to three products that start with the typed prefix, the lexicographically smallest ones. Return the li",
 "problem": [
  "After each character typed of <code>searchWord</code>, suggest up to three products that start with the typed prefix, the lexicographically smallest ones. Return the list of suggestions per character.",
  "Sort the products once. All products with a given prefix then sit in one contiguous block, starting at the prefix's lower bound. The first three in the block are the answer. As the prefix grows, the block only moves right."
 ],
 "constraints": [
  "1 ≤ products.length ≤ 1000; total length ≤ 2 · 10⁴.",
  "1 ≤ searchWord.length ≤ 1000; lowercase letters."
 ],
 "example": "products = [mobile, mouse, moneypot, monitor, mousepad]\nsearchWord = \"mouse\"\n→ [[mobile, moneypot, monitor], [mobile, moneypot, monitor],\n   [mouse, mousepad], [mouse, mousepad], [mouse, mousepad]]",
 "exampleNote": "Sorted: mobile, moneypot, monitor, mouse, mousepad. \"mou\" starts at index 3.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n + L · log n)",
  "space": "O(1) beyond the sort"
 },
 "prev": {
  "title": "Design Add and Search Words Data Structure",
  "url": "/notes/dsa/tries/design-add-and-search-words-data-structure/"
 },
 "next": {
  "title": "Longest Word in Dictionary",
  "url": "/notes/dsa/tries/longest-word-in-dictionary/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Filter the sorted list per prefix" time="O(n log n + L · n · L)" space="O(n)" >}}
<p><b>Idea.</b> for every prefix, scan all sorted products, keep those with the prefix, and take the first three.</p>

<ol><li>Sort products.</li><li>For each prefix: filter by <code>hasPrefix</code>, take <code>prefix(3)</code>.</li></ol>

```swift
func suggestedProducts(_ products: [String],
                       _ searchWord: String) -> [[String]] {
    let sorted = products.sorted()
    var out: [[String]] = [], prefix = ""
    for c in searchWord {
        prefix.append(c)
        let hits = sorted.filter { $0.hasPrefix(prefix) }
        out.append(Array(hits.prefix(3)))
    }
    return out
}
```

<p class="dsa-note">Simple; repeats the whole scan for every character.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Trie that keeps three suggestions per node" time="O(n log n + total chars)" space="O(total chars)" >}}
<p><b>Idea.</b> insert products in sorted order. The first three that pass through a node are exactly that prefix's suggestions, so store them on the node.</p>

<ol><li>Sort, then insert each product; on every node passed, append it if the node has fewer than 3.</li><li>Walk <code>searchWord</code>; each step's node holds the answer (empty once the path is gone).</li></ol>

```swift
func suggestedProducts(_ products: [String],
                       _ searchWord: String) -> [[String]] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var top: [String] = []          // first three, sorted
    }
    let root = Node()
    for p in products.sorted() {
        var node = root
        for b in p.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
            if node.top.count < 3 { node.top.append(p) }
        }
    }
    var out: [[String]] = [], node: Node? = root
    for b in searchWord.utf8 {
        node = node?.next[Int(b) - 97]
        out.append(node?.top ?? [])
    }
    return out
}
```

<p class="dsa-note">Answers each character in O(1) after building.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort + binary search, lower bound moves right" time="O(n log n + L · log n)" space="O(1) beyond the sort" >}}
<p><b>Idea.</b> the block for a prefix starts at its lower bound. A longer prefix sorts later, so the next search can start from the previous lower bound.</p>

<ol><li>Sort.</li><li>For each prefix: binary-search the first index with <code>a[i] ≥ prefix</code>, starting lo where it was.</li><li>Take up to three from there that still have the prefix.</li></ol>

```swift
func suggestedProducts(_ products: [String],
                       _ searchWord: String) -> [[String]] {
    let a = products.sorted()
    var out: [[String]] = [], prefix = "", lo = 0
    for c in searchWord {
        prefix.append(c)
        var hi = a.count                // first a[i] >= prefix
        while lo < hi {
            let mid = (lo + hi) / 2
            if a[mid] < prefix { lo = mid + 1 } else { hi = mid }
        }
        let block = a[lo..<min(lo + 3, a.count)]
        out.append(block.filter { $0.hasPrefix(prefix) })
    }
    return out
}
```

<p class="dsa-note">No extra structure, and the least memory.</p><p class="dsa-why"><b>Why can lo carry over?</b> If p is a prefix of q, then p ≤ q, so everything before p's lower bound is also smaller than q.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">sorted = [mobile, moneypot, monitor, mouse, mousepad] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Prefix</th><th>Lower bound</th><th>Next three</th><th>Kept</th></tr></thead><tbody><tr><td>m</td><td>0</td><td>mobile, moneypot, monitor</td><td>all 3</td></tr><tr><td>mo</td><td>0</td><td>mobile, moneypot, monitor</td><td>all 3</td></tr><tr><td>mou</td><td>3</td><td>mouse, mousepad</td><td>both</td></tr><tr><td>mous</td><td>3</td><td>mouse, mousepad</td><td>both</td></tr><tr class="hit"><td>mouse</td><td>3</td><td>mouse, mousepad</td><td>both ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Filter per prefix</td><td>O(L·n·L)</td><td>O(n)</td><td>Tiny input</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Trie, top 3 per node</td><td>O(chars)</td><td>O(chars)</td><td>Many searches on one list</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + lower bound</td><td>O(n log n + L log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Top k <b>smallest</b> words with this prefix, for every prefix typed" → sort once; a prefix's matches form one block.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No product with the first letter → every list empty · duplicate products are fine · fewer than three matches → return what there is.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · <a href="/notes/dsa/data-structure-design/design-search-autocomplete-system/">#642 Design Search Autocomplete System</a> · <a href="/notes/dsa/binary-search/search-insert-position/">#35 Search Insert Position</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; for each prefix, lower bound (lo carries over) and take the next three that still match.</p></div></div>
