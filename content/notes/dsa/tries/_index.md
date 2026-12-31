---
{
 "title": "Tries",
 "layout": "dsa-chapter",
 "chapterNum": "18",
 "hue": "green",
 "lead": "A trie stores words letter by letter down a tree, so words with a shared beginning share a path. Every node is a prefix and a flag marks where whole words end. Prefix queries then cost the length of the prefix, not the number of words. The same idea works on bits (for XOR) and on reversed words (for suffixes).",
 "subtopics": [
  {
   "name": "Trie implementation",
   "id": "trie-implementation",
   "count": 1
  },
  {
   "name": "Prefix and search",
   "id": "prefix-and-search",
   "count": 3
  },
  {
   "name": "Trie string operations",
   "id": "trie-string-operations",
   "count": 4
  },
  {
   "name": "Trie + bits",
   "id": "trie-bits",
   "count": 1
  },
  {
   "name": "Hard trie",
   "id": "hard-trie",
   "count": 5
  }
 ],
 "count": 14,
 "description": "A trie stores words letter by letter down a tree, so words with a shared beginning share a path. Every node is a prefix and a flag marks where whole words ",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Trie implementation" id="trie-implementation" ids="implement-trie-prefix-tree" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>insert words, then ask whether a word or any word with a prefix exists.</p></div><div><span class="t-label">Core move</span><p>a node with 26 children and an end flag; insert creates missing nodes, find walks and returns nil at the first missing letter.</p></div></div>

```swift {title="Template"}
final class Node {
    var next = [Node?](repeating: nil, count: 26)
    var isEnd = false
}
var node = root
for b in word.utf8 {
    let i = Int(b) - 97
    if node.next[i] == nil { node.next[i] = Node() }
    node = node.next[i]!
}
node.isEnd = true
```
{{< /pattern >}}

{{< pattern n="2" name="Prefix and search" id="prefix-and-search" ids="design-add-and-search-words-data-structure,search-suggestions-system,longest-word-in-dictionary" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>wildcard search, suggestions for each typed prefix, or words whose every prefix is a word.</p></div><div><span class="t-label">Core move</span><p>walk the trie; branch on wildcards, keep small answers on nodes, or only pass through word ends.</p></div></div>

```swift {title="Template"}
func dfs(_ node: Node, _ k: Int) -> Bool {
    if k == p.count { return node.isEnd }
    if p[k] == dot {             // any child
        return node.next.contains {
            $0.map { dfs($0, k + 1) } ?? false
        }
    }
    guard let nxt = node.next[idx(p[k])] else {
        return false
    }
    return dfs(nxt, k + 1)
}
```
{{< /pattern >}}

{{< pattern n="3" name="Trie string operations" id="trie-string-operations" ids="replace-words,remove-sub-folders-from-the-filesystem,find-the-length-of-the-longest-common-prefix,words-within-two-edits-of-dictionary" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>shortest root of each word, paths inside other paths, shared prefixes between two lists, or near matches.</p></div><div><span class="t-label">Core move</span><p>insert one side, walk the other; stop at the first end, the first break, or when an edit budget runs out.</p></div></div>

```swift {title="Template"}
var node = root, len = 0
for b in word.utf8 {
    guard let nxt = node.next[Int(b) - 97] else { break }
    node = nxt; len += 1
    if node.isEnd { break }      // shortest root
}
// len = matched prefix length
```
{{< /pattern >}}

{{< pattern n="4" name="Trie + bits" id="trie-bits" ids="maximum-xor-of-two-numbers-in-an-array" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>maximise the XOR of two numbers, or of a number with a set.</p></div><div><span class="t-label">Core move</span><p>a binary trie on bits from high to low; walk the opposite bit whenever that child exists.</p></div></div>

```swift {title="Template"}
var node = root, got = 0
for bit in stride(from: 30, through: 0, by: -1) {
    let b = (x >> bit) & 1
    if let opp = node.kid[1 - b] {
        got |= 1 << bit; node = opp
    } else {
        node = node.kid[b]!
    }
}
```
{{< /pattern >}}

{{< pattern n="5" name="Hard trie" id="hard-trie" ids="word-search-ii,stream-of-characters,concatenated-words,word-squares,palindrome-pairs" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>many words at once against a grid, a stream, each other, or a backtracking search.</p></div><div><span class="t-label">Core move</span><p>let the trie guide the search: follow children, record word ends, prune used branches, reverse words for suffixes.</p></div></div>

```swift {title="Template"}
func dfs(_ r: Int, _ c: Int, _ parent: Node) {
    let ch = b[r][c]
    guard let node = parent.next[ch] else { return }
    if let w = node.word { found.append(w); node.word = nil }
    b[r][c] = "#"
    for (nr, nc) in neighbours(r, c) { dfs(nr, nc, node) }
    b[r][c] = ch
}
```
{{< /pattern >}}
