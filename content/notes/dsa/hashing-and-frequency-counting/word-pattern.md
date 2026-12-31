---
{
 "title": "Word Pattern",
 "lc": 290,
 "difficulty": "Easy",
 "tags": [
  "Bijection",
  "Two maps"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Canonical keys and bijection",
 "weight": 18,
 "technique": "Two-way mapping",
 "description": "Does s follow pattern? Each letter must map to exactly one word, and each word to exactly one letter (a bijection).",
 "problem": [
  "Does <code>s</code> follow <code>pattern</code>? Each letter must map to exactly one word, and each word to exactly one letter (a <b>bijection</b>).",
  "Like a codebook: \"a\" always means \"dog\", and \"dog\" is only ever written as \"a\"."
 ],
 "constraints": [
  "1 ≤ |pattern| ≤ 300; 1 ≤ |s| ≤ 3000.",
  "Words are separated by single spaces."
 ],
 "example": "pattern = \"abba\"\ns = \"dog cat cat dog\" → true\ns = \"dog cat cat fish\" → false\n\npattern = \"aaaa\"\ns = \"dog cat cat dog\" → false",
 "exampleNote": "\"aaaa\" fails because a can't mean both dog and cat.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Isomorphic Strings",
  "url": "/notes/dsa/hashing-and-frequency-counting/isomorphic-strings/"
 },
 "next": {
  "title": "Group Anagrams",
  "url": "/notes/dsa/hashing-and-frequency-counting/group-anagrams/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every pair of positions" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> positions i and j must agree: equal letters exactly when the words are equal.</p>

<ol><li>Counts differ → false.</li><li>For every i, j: <code>(p[i] == p[j]) != (w[i] == w[j])</code> → false.</li></ol>

```swift
func wordPattern(_ pattern: String, _ s: String) -> Bool {
    let p = Array(pattern), w = s.split(separator: " ")
    guard p.count == w.count else { return false }
    for i in p.indices {
        for j in p.indices where (p[i] == p[j]) != (w[i] == w[j]) {
            return false
        }
    }
    return true
}
```

<p class="dsa-note">No maps, but quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Two dictionaries" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> one map from letter to word, one from word to letter. A clash in either direction breaks the bijection.</p>

<ol><li>Letter already mapped to another word → false.</li><li>Word already mapped to another letter → false.</li><li>Record both directions.</li></ol>

```swift
func wordPattern(_ pattern: String, _ s: String) -> Bool {
    let p = Array(pattern), w = s.split(separator: " ")
    guard p.count == w.count else { return false }
    var p2w: [Character: Substring] = [:]
    var w2p: [Substring: Character] = [:]
    for (c, word) in zip(p, w) {
        if let m = p2w[c], m != word { return false }
        if let m = w2p[word], m != c { return false }
        p2w[c] = word
        w2p[word] = c
    }
    return true
}
```

<p class="dsa-note">The standard answer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Compare first-seen positions" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> a bijection means each letter and its word were first seen at the <b>same</b> position. Store first positions and compare them.</p>

<ol><li><code>a = firstP[c] ?? i</code>, <code>b = firstW[w] ?? i</code>.</li><li>a ≠ b → false.</li><li>Remember first positions.</li></ol>

```swift
func wordPattern(_ pattern: String, _ s: String) -> Bool {
    let p = Array(pattern), w = s.split(separator: " ")
    guard p.count == w.count else { return false }
    var firstP: [Character: Int] = [:]
    var firstW: [Substring: Int] = [:]
    for i in p.indices {
        let a = firstP[p[i]] ?? i, b = firstW[w[i]] ?? i
        if a != b { return false }
        firstP[p[i]] = a
        firstW[w[i]] = b
    }
    return true
}
```

<p class="dsa-note">One comparison per position; generalises to many sequences.</p><p class="dsa-why"><b>Swift detail:</b> <code>split</code> returns <code>Substring</code>s that share the original string's storage. Using them as keys avoids copying every word into a new String.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">pattern = <code>"abba"</code>, s = <code>"dog cat cat dog"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Letter</th><th>Word</th><th>Check</th><th>Maps after</th></tr></thead><tbody><tr><td>0</td><td class=mono>a</td><td class=mono>dog</td><td class=mono>both new</td><td class=mono>a→dog, dog→a</td></tr><tr><td>1</td><td class=mono>b</td><td class=mono>cat</td><td class=mono>both new</td><td class=mono>+ b→cat, cat→b</td></tr><tr><td>2</td><td class=mono>b</td><td class=mono>cat</td><td class=mono>b→cat ✓, cat→b ✓</td><td class=mono>unchanged</td></tr><tr class="hit"><td>3</td><td class=mono>a</td><td class=mono>dog</td><td class=mono>a→dog ✓, dog→a ✓</td><td class=mono>→ true ✓</td></tr></tbody></table></div>

<p class="dsa-note">With "dog cat cat fish", step 3 finds a→dog but sees fish: false.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every pair</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Two dictionaries</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>First-seen positions</td><td>O(n)</td><td>O(n)</td><td>Same idea, one check</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"One-to-one mapping" between two sequences → check <b>both directions</b> (two maps), or compare first-seen positions.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Different counts → false · one direction OK but not the other ("abba" vs "dog dog dog dog") · single letter and single word.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/isomorphic-strings/">#205 Isomorphic Strings</a> · #291 Word Pattern II · #890 Find and Replace Pattern</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Lengths equal; map letter→word and word→letter; any mismatch → false. O(n).</p></div></div>
