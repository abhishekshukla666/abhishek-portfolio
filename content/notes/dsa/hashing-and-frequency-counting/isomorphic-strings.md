---
{
 "title": "Isomorphic Strings",
 "lc": 205,
 "difficulty": "Easy",
 "tags": [
  "Bijection",
  "Last-seen index"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Canonical keys and bijection",
 "weight": 17,
 "technique": "Same last-seen positions",
 "description": "Can the characters of s be replaced to get t, so that each character maps to exactly one character and no two characters map to the same one?",
 "problem": [
  "Can the characters of <code>s</code> be replaced to get <code>t</code>, so that each character maps to exactly one character and no two characters map to the same one?",
  "Like a substitution cipher: once p becomes t, every p must become t, and nothing else may become t."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 × 10⁴; |s| = |t|.",
  "Any ASCII characters."
 ],
 "example": "s = \"egg\",   t = \"add\"   → true\ns = \"foo\",   t = \"bar\"   → false\ns = \"paper\", t = \"title\" → true",
 "exampleNote": "\"foo\" fails: o would have to map to both a and r.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Number of Good Ways to Split a String",
  "url": "/notes/dsa/hashing-and-frequency-counting/number-of-good-ways-to-split-a-string/"
 },
 "next": {
  "title": "Word Pattern",
  "url": "/notes/dsa/hashing-and-frequency-counting/word-pattern/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every pair of positions" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> positions i and j must agree: equal in s exactly when equal in t.</p>

<ol><li>For every i, j: <code>(s[i] == s[j]) != (t[i] == t[j])</code> → false.</li></ol>

```swift
func isIsomorphic(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8), b = Array(t.utf8)
    for i in a.indices {
        for j in a.indices where (a[i] == a[j]) != (b[i] == b[j]) {
            return false
        }
    }
    return true
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Two dictionaries" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> map s→t and t→s; a clash in either direction means it's not a bijection.</p>

<ol><li>Existing s→t mapping differs → false.</li><li>Existing t→s mapping differs → false.</li><li>Record both.</li></ol>

```swift
func isIsomorphic(_ s: String, _ t: String) -> Bool {
    var s2t: [Character: Character] = [:]
    var t2s: [Character: Character] = [:]
    for (x, y) in zip(s, t) {
        if let m = s2t[x], m != y { return false }
        if let m = t2s[y], m != x { return false }
        s2t[x] = y
        t2s[y] = x
    }
    return true
}
```

<p class="dsa-note">Exactly Word Pattern with characters.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Last-seen index arrays" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> two arrays of 256 store where each byte was last seen in s and in t. A bijection means s[i] and t[i] were always last seen at the same position.</p>

<ol><li><code>lastS[s[i]] != lastT[t[i]]</code> → false.</li><li>Set both to i.</li></ol>

```swift
func isIsomorphic(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8), b = Array(t.utf8)
    var lastS = [Int](repeating: -1, count: 256)
    var lastT = [Int](repeating: -1, count: 256)
    for i in a.indices {
        let x = Int(a[i]), y = Int(b[i])
        if lastS[x] != lastT[y] { return false }
        lastS[x] = i
        lastT[y] = i
    }
    return true
}
```

<p class="dsa-note">Fixed-size arrays instead of hashing.</p><p class="dsa-why"><b>Why last-seen works:</b> if x always pairs with y, they appear at exactly the same positions, so their last positions always match. Any break in the pairing shows up as different last positions at that step.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"paper"</code>, t = <code>"title"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>s[i]</th><th>t[i]</th><th>lastS[s[i]]</th><th>lastT[t[i]]</th><th>Match?</th></tr></thead><tbody><tr><td>0</td><td>p</td><td>t</td><td>−1</td><td>−1</td><td>yes</td></tr><tr><td>1</td><td>a</td><td>i</td><td>−1</td><td>−1</td><td>yes</td></tr><tr><td>2</td><td>p</td><td>t</td><td>0</td><td>0</td><td>yes</td></tr><tr><td>3</td><td>e</td><td>l</td><td>−1</td><td>−1</td><td>yes</td></tr><tr class="hit"><td>4</td><td>r</td><td>e</td><td>−1</td><td>−1</td><td>yes → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">p and t were both last seen at index 0 when they meet again at index 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every pair</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Two dictionaries</td><td>O(n)</td><td>O(k)</td><td>Any character set</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Last-seen arrays</td><td>O(n)</td><td>O(1)</td><td>Default for ASCII</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Consistent one-to-one character mapping" → check both directions, or compare <b>last-seen positions</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Two characters mapping to one ("ab" → "aa") · a character mapping to itself is allowed · |s| = 1 → true.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/word-pattern/">#290 Word Pattern</a> · #890 Find and Replace Pattern · <a href="/notes/dsa/hashing-and-frequency-counting/group-shifted-strings/">#249 Group Shifted Strings</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each i: lastS[s[i]] must equal lastT[t[i]]; then set both to i. O(n), O(1) with 256-slot arrays.</p></div></div>
