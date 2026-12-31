---
{
 "title": "Palindrome Pairs",
 "lc": 336,
 "difficulty": "Hard",
 "tags": [
  "Trie",
  "Hash map",
  "Palindromes"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Hard trie",
 "weight": 14,
 "technique": "Split each word: palindrome part + reversed partner",
 "description": "Return all pairs of distinct indices (i, j) where words[i] + words[j] is a palindrome.",
 "problem": [
  "Return all pairs of distinct indices (i, j) where <code>words[i] + words[j]</code> is a palindrome.",
  "Split words[i] into left + right. If right is a palindrome and some word equals reverse(left), then words[i] + that word reads left · right · reverse(left), a palindrome. Mirror it for the other order. Trying all L + 1 splits per word avoids comparing every pair."
 ],
 "constraints": [
  "1 ≤ words.length ≤ 5000; word length ≤ 300; lowercase; unique.",
  "The empty string may appear."
 ],
 "example": "[abcd, dcba, lls, s, sssll] → [[0,1], [1,0], [3,2], [2,4]]\n[a, \"\"] → [[0,1], [1,0]]",
 "exampleNote": "s + lls = slls; lls + sssll = llssssll.",
 "approachCount": 3,
 "best": {
  "time": "O(n · L²)",
  "space": "O(n · L)"
 },
 "prev": {
  "title": "Word Squares",
  "url": "/notes/dsa/tries/word-squares/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every ordered pair" time="O(n² · L)" space="O(L)" >}}
<p><b>Idea.</b> join each ordered pair and test whether it reads the same backwards.</p>

<ol><li>For i ≠ j: palindrome(words[i] + words[j]) → record.</li></ol>

```swift
func palindromePairs(_ words: [String]) -> [[Int]] {
    let w = words.map { Array($0.utf8) }
    func isPal(_ s: [UInt8]) -> Bool {
        s.elementsEqual(s.reversed())
    }
    var out: [[Int]] = []
    for i in w.indices {
        for j in w.indices where i != j && isPal(w[i] + w[j]) {
            out.append([i, j])
        }
    }
    return out
}
```

<p class="dsa-note">2.5 · 10⁷ pairs × 600 letters: too slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Trie of reversed words with palindrome lists" time="O(n · L²)" space="O(26 · nodes)" >}}
<p><b>Idea.</b> walk words[i] forward down a trie of reversed words. A reversed word ending early pairs if the rest of words[i] is a palindrome. If words[i] runs out first, every longer word whose unread part is a palindrome pairs; each node keeps that list.</p>

<ol><li>Insert words reversed; at each depth, if the unread start of the word is a palindrome, add its index to <code>palRest</code>.</li><li>For words[i]: while walking, if a word ends here and the rest of words[i] is a palindrome → (i, id).</li><li>After the walk, every j in the final node's palRest → (i, j).</li></ol>

```swift
func palindromePairs(_ words: [String]) -> [[Int]] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var id = -1               // a reversed word ends here
        var palRest: [Int] = []   // words whose rest is a palindrome
    }
    let w = words.map { $0.utf8.map { Int($0) - 97 } }
    func isPal(_ s: [Int], _ lo: Int, _ hi: Int) -> Bool {
        var lo = lo, hi = hi
        while lo < hi {
            if s[lo] != s[hi] { return false }
            lo += 1; hi -= 1
        }
        return true
    }
    let root = Node()
    for (i, s) in w.enumerated() {      // insert s reversed
        var node = root
        for k in stride(from: s.count - 1, through: 0, by: -1) {
            if isPal(s, 0, k) { node.palRest.append(i) }
            if node.next[s[k]] == nil { node.next[s[k]] = Node() }
            node = node.next[s[k]]!
        }
        node.id = i
        node.palRest.append(i)
    }
    var out: [[Int]] = []
    for (i, s) in w.enumerated() {
        var node: Node? = root, k = 0
        while let cur = node, k < s.count {
            if cur.id >= 0, cur.id != i,
               isPal(s, k, s.count - 1) {  // shorter partner
                out.append([i, cur.id])
            }
            node = cur.next[s[k]]; k += 1
        }
        guard let end = node else { continue }
        for j in end.palRest where j != i { out.append([i, j]) }
    }
    return out
}
```

<p class="dsa-note">The trie version of the same split idea.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Hash map of reversed words, try every split" time="O(n · L²)" space="O(n · L)" >}}
<p><b>Idea.</b> store reverse(word) → index. For each split left | right of words[i]: right palindrome and left reversed is a word → (i, j); left palindrome and right reversed is a word → (j, i).</p>

<ol><li><code>index[reversed(word)] = i</code>.</li><li>For k = 0…len: left = s[..&lt;k], right = s[k...].</li><li>Case 1 for every k; case 2 only for k &gt; 0, so the empty split isn't counted twice.</li></ol>

```swift
func palindromePairs(_ words: [String]) -> [[Int]] {
    let w = words.map { Array($0.utf8) }
    var index: [[UInt8]: Int] = [:]
    for (i, s) in w.enumerated() { index[Array(s.reversed())] = i }
    func isPal(_ s: ArraySlice<UInt8>) -> Bool {
        s.elementsEqual(s.reversed())
    }
    var out: [[Int]] = []
    for (i, s) in w.enumerated() {
        for k in 0...s.count {
            let left = s[..<k], right = s[k...]
            // s + t: t == reverse(left), right is a palindrome
            if isPal(right), let j = index[Array(left)], j != i {
                out.append([i, j])
            }
            // t + s: t == reverse(right), left is a palindrome
            if k > 0, isPal(left), let j = index[Array(right)],
               j != i {
                out.append([j, i])
            }
        }
    }
    return out
}
```

<p class="dsa-note">Same complexity as the trie, far less code.</p><p class="dsa-why"><b>Why skip k = 0 in case 2?</b> Case 2 at k = 0 finds the same pair that the partner word finds through case 1 at k = len.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">word "lls" (i = 2), index has reversed words · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>k</th><th>left | right</th><th>Case 1</th><th>Case 2</th></tr></thead><tbody><tr><td>0</td><td class=mono>"" | lls</td><td class=mono>lls not a palindrome</td><td class=mono>skipped (k = 0)</td></tr><tr><td>1</td><td class=mono>l | ls</td><td class=mono>ls no</td><td class=mono>l pal; reverse(ls) = sl? no</td></tr><tr class="hit"><td>2</td><td class=mono>ll | s</td><td class=mono>s pal; reverse(ll) = ll? no</td><td class=mono>ll pal; word "s" reversed = s → (3, 2) ✓</td></tr><tr><td>3</td><td class=mono>lls | ""</td><td class=mono>"" pal; reverse(lls) = sll? no</td><td class=mono>lls not a palindrome</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²·L)</td><td>O(L)</td><td>Tiny lists</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Reversed trie</td><td>O(n·L²)</td><td>O(26·nodes)</td><td>Trie practice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Map + splits</td><td>O(n·L²)</td><td>O(n·L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pairs whose <b>concatenation is a palindrome</b> → split each word into a palindrome part and a part whose reverse must exist.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty string pairs with every palindrome, both orders · a word with its own reverse in the list → both orders · avoid duplicates at the empty split.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/longest-palindromic-substring/">#5 Longest Palindromic Substring</a> · <a href="/notes/dsa/string-matching/shortest-palindrome/">#214 Shortest Palindrome</a> · <a href="/notes/dsa/hashing-and-frequency-counting/two-sum/">#1 Two Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>index[rev(w)] = i; for each split: right pal & left in index → (i, j); k &gt; 0, left pal & right in index → (j, i).</p></div></div>
