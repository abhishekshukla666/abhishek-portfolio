---
{
 "title": "Number of Distinct Substrings in a String",
 "lc": 1698,
 "difficulty": "Medium",
 "tags": [
  "Trie",
  "Rolling hash"
 ],
 "chapter": "String Matching",
 "chapterNum": "35",
 "chapterSlug": "string-matching",
 "hue": "blue",
 "subtopic": "",
 "weight": 3,
 "technique": "Insert every suffix into a trie; each new node is a new substring",
 "description": "Return the number of distinct non-empty substrings of s.",
 "problem": [
  "Return the number of distinct non-empty substrings of s.",
  "Every substring is a prefix of some suffix. Insert all suffixes into a trie: each path from the root spells a distinct substring, so the number of trie nodes (excluding the root) is the answer. Hashing every substring of each length gives the same count with less memory per item."
 ],
 "constraints": [
  "1 ≤ s.length ≤ 500; lowercase letters. Follow-up: O(n) (suffix automaton)."
 ],
 "example": "\"aabbaba\" → 21\n\"abcdefg\" → 28",
 "exampleNote": "All distinct letters: n(n + 1) / 2 = 28.",
 "approachCount": 3,
 "best": {
  "time": "O(n²)",
  "space": "O(n² · 26) worst"
 },
 "prev": {
  "title": "Repeated String Match",
  "url": "/notes/dsa/string-matching/repeated-string-match/"
 },
 "next": {
  "title": "Shortest Palindrome",
  "url": "/notes/dsa/string-matching/shortest-palindrome/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set of all substrings" time="O(n³)" space="O(n³) chars" >}}
<p><b>Idea.</b> generate every substring and let a set remove duplicates.</p>

<ol><li>For each start i and end j &gt; i.</li><li>Insert String(s[i..&lt;j]).</li><li>Return set.count.</li></ol>

```swift
func countDistinct(_ s: String) -> Int {
    let c = Array(s)
    var seen = Set<String>()
    for i in c.indices {
        for j in i + 1...c.count { seen.insert(String(c[i..<j])) }
    }
    return seen.count
}
```

<p class="dsa-note">Fine at n = 500, but heavy on memory.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Double rolling hash per length" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> prefix hashes give any substring's hash in O(1). For each length, count distinct hashes; two moduli make collisions practically impossible.</p>

<ol><li>Prefix hashes h1, h2 and powers for two moduli.</li><li>For each L: set of (hash1, hash2) packed in one Int.</li><li>Sum the set sizes.</li></ol>

```swift
func countDistinct(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) }, n = c.count, base = 131
    let mods = [1_000_000_007, 998_244_353]
    var h = [[Int]](repeating: [Int](repeating: 0, count: n + 1), count: 2)
    var pw = h
    for k in 0..<2 {
        pw[k][0] = 1
        for i in 0..<n {
            h[k][i + 1] = (h[k][i] * base + c[i]) % mods[k]
            pw[k][i + 1] = pw[k][i] * base % mods[k]
        }
    }
    func sub(_ k: Int, _ i: Int, _ L: Int) -> Int {  // hash of c[i..<i+L]
        let m = mods[k]
        return ((h[k][i + L] - h[k][i] * pw[k][L]) % m + m) % m
    }
    var total = 0
    for L in stride(from: 1, through: n, by: 1) {
        var seen = Set<Int>()
        for i in 0...(n - L) { seen.insert(sub(0, i, L) * mods[1] + sub(1, i, L)) }
        total += seen.count
    }
    return total
}
```

<p class="dsa-note">h1 · M2 + h2 &lt; 10¹⁸ fits in Int.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Trie of all suffixes" time="O(n²)" space="O(n² · 26) worst" >}}
<p><b>Idea.</b> walk each suffix down an array-based trie; whenever a child is missing, create it and count one new substring.</p>

<ol><li>Node = 26 child indices (0 = none).</li><li>For each start i, walk s[i…], creating missing nodes.</li><li>Answer = nodes created.</li></ol>

```swift
func countDistinct(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) - 97 }
    var next = [[Int]](repeating: [Int](repeating: 0, count: 26), count: 1)
    var count = 0
    for i in c.indices {
        var node = 0  // root
        for ch in c[i...] {
            if next[node][ch] == 0 {
                next.append([Int](repeating: 0, count: 26))
                next[node][ch] = next.count - 1
                count += 1  // a substring not seen before
            }
            node = next[node][ch]
        }
    }
    return count
}
```

<p class="dsa-note">Exact: no hashing involved.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"aabbaba" · approach 3 (new nodes per suffix)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Suffix</th><th>New nodes</th><th>Running total</th></tr></thead><tbody><tr><td>aabbaba</td><td>7</td><td>7</td></tr><tr><td>abbaba</td><td>5</td><td>12</td></tr><tr><td>bbaba</td><td>5</td><td>17</td></tr><tr><td>baba</td><td>3</td><td>20</td></tr><tr><td>aba</td><td>1</td><td>21</td></tr><tr class="hit"><td>ba, a</td><td>0</td><td>21 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Substring set</td><td>O(n³)</td><td>O(n³)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Rolling hash</td><td>O(n²)</td><td>O(n)</td><td>Low memory</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Suffix trie</td><td>O(n²)</td><td>O(26n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count or compare <b>all substrings</b> → suffix trie (prefixes of suffixes) or rolling hashes per length.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All same letter → n · all distinct → n(n + 1)/2 · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-matching/longest-duplicate-substring/">#1044 Longest Duplicate Substring</a> · <a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie</a> · #2261 K Divisible Elements Subarrays</p></div><div class="tk hue-green"><span class="num">In one line</span><p>insert every suffix into a trie; answer = new nodes.</p></div></div>
