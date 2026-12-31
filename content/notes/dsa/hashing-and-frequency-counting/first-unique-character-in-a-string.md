---
{
 "title": "First Unique Character in a String",
 "lc": 387,
 "difficulty": "Easy",
 "tags": [
  "Counting",
  "Two passes"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Frequency counting",
 "weight": 10,
 "technique": "Count, then scan",
 "description": "Return the index of the first character that appears only once, or −1 if there's none.",
 "problem": [
  "Return the index of the <b>first character that appears only once</b>, or −1 if there's none.",
  "Like a class photo: find the first student in the row whose name nobody else shares."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; lowercase letters."
 ],
 "example": "Input:  \"leetcode\"     → 0\nInput:  \"loveleetcode\" → 2\nInput:  \"aabb\"         → -1",
 "exampleNote": "In \"loveleetcode\", l and o repeat; v at index 2 doesn't.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Ransom Note",
  "url": "/notes/dsa/hashing-and-frequency-counting/ransom-note/"
 },
 "next": {
  "title": "Maximum Number of Balloons",
  "url": "/notes/dsa/hashing-and-frequency-counting/maximum-number-of-balloons/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count each character by scanning" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> for each index, check whether the same character appears anywhere else.</p>

<ol><li>For each i: does any j ≠ i hold the same character?</li><li>No → return i.</li></ol>

```swift
func firstUniqChar(_ s: String) -> Int {
    let a = Array(s.utf8)
    for i in a.indices {
        let repeated = a.indices.contains { $0 != i && a[$0] == a[i] }
        if !repeated { return i }
    }
    return -1
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Dictionary counts, then scan" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> count every character first; then the first character with count 1 is the answer.</p>

<ol><li>Count.</li><li>Scan in order; count 1 → return its index.</li></ol>

```swift
func firstUniqChar(_ s: String) -> Int {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    for (i, ch) in s.enumerated() where freq[ch] == 1 {
        return i
    }
    return -1
}
```

<p class="dsa-note">Works for any characters.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="26 counters, then scan" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> lowercase only, so a fixed array of 26 counts replaces the dictionary.</p>

<ol><li><code>count[byte - 97] += 1</code>.</li><li>First index with count 1.</li></ol>

```swift
func firstUniqChar(_ s: String) -> Int {
    let a = Array(s.utf8)
    var count = [Int](repeating: 0, count: 26)
    for c in a { count[Int(c) - 97] += 1 }
    for i in a.indices where count[Int(a[i]) - 97] == 1 {
        return i
    }
    return -1
}
```

<p class="dsa-note">No hashing at all.</p><p class="dsa-why"><b>Why <code>enumerated()</code> works in version 2:</b> it counts Characters, which matches LeetCode's index for ASCII input. For general Unicode text, "index" would need to mean a String.Index, not an integer.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"loveleetcode"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Character</th><th>Count</th></tr></thead><tbody><tr><td>l</td><td>2</td></tr><tr><td>o</td><td>2</td></tr><tr class="hit"><td>v</td><td>1 → first with count 1, at index 2 ✓</td></tr><tr><td>e</td><td>4</td></tr><tr><td>t, c, d</td><td>1 each (later)</td></tr></tbody></table></div>

<p class="dsa-note">The second pass stops at index 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan for each index</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Dictionary counts</td><td>O(n)</td><td>O(k)</td><td>Any alphabet</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>26 counters</td><td>O(n)</td><td>O(1)</td><td>Default for lowercase</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"First element that is unique" → <b>count first</b>, then scan in the original order.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All characters repeat → −1 · single character → 0 · the unique character is last.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/ransom-note/">#383 Ransom Note</a> · <a href="/notes/dsa/hashing-and-frequency-counting/valid-anagram/">#242 Valid Anagram</a> · <a href="/notes/dsa/sorting/sort-characters-by-frequency/">#451 Sort Characters by Frequency</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Count all characters; return the first index whose count is 1. O(n), O(1) with 26 counters.</p></div></div>
