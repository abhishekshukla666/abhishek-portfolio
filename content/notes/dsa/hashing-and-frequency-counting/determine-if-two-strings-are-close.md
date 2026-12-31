---
{
 "title": "Determine if Two Strings Are Close",
 "lc": 1657,
 "difficulty": "Medium",
 "tags": [
  "Counting",
  "Invariants"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Frequency counting",
 "weight": 14,
 "technique": "Same letters, same count multiset",
 "description": "Two operations are allowed, any number of times: swap any two characters, or swap two letters everywhere (every a becomes b and every b becomes a). Can wor",
 "problem": [
  "Two operations are allowed, any number of times: <b>swap</b> any two characters, or <b>swap two letters everywhere</b> (every a becomes b and every b becomes a). Can <code>word1</code> become <code>word2</code>?",
  "Like relabelling paint tins: you can reorder the tins freely and swap two colour names on every tin, but you can't invent a new colour or change how many tins of each there are."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 10⁵; lowercase letters."
 ],
 "example": "Input:  \"abc\", \"bca\"        → true\nInput:  \"a\", \"aa\"           → false\nInput:  \"cabbba\", \"abbccc\" → true",
 "exampleNote": "cabbba has counts {a: 2, b: 3, c: 1}; abbccc has {a: 1, b: 2, c: 3}. Same letters, same counts {1, 2, 3}.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Longest Palindrome",
  "url": "/notes/dsa/hashing-and-frequency-counting/longest-palindrome/"
 },
 "next": {
  "title": "Minimum Deletions to Make Character Frequencies Unique",
  "url": "/notes/dsa/hashing-and-frequency-counting/minimum-deletions-to-make-character-frequencies-unique/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dictionaries, keys and sorted counts" time="O(n + k log k)" space="O(k)" >}}
<p><b>Idea.</b> operation 1 means positions don't matter. Operation 2 can shuffle the counts among letters that are present. So both words need the same set of letters and the same multiset of counts.</p>

<ol><li>Count both words.</li><li>Same key sets?</li><li>Same sorted counts?</li></ol>

```swift
func closeStrings(_ word1: String, _ word2: String) -> Bool {
    guard word1.count == word2.count else { return false }
    var f1: [Character: Int] = [:], f2: [Character: Int] = [:]
    for ch in word1 { f1[ch, default: 0] += 1 }
    for ch in word2 { f2[ch, default: 0] += 1 }
    return Set(f1.keys) == Set(f2.keys)
        && f1.values.sorted() == f2.values.sorted()
}
```

<p class="dsa-note">k = distinct letters.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="26 counters, presence check, sort" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the same two checks with fixed arrays: a letter must be used in both words or in neither, and the sorted 26 counts must match.</p>

<ol><li>Count into two arrays of 26.</li><li>Used in one word only → false.</li><li>Compare the sorted arrays.</li></ol>

```swift
func closeStrings(_ word1: String, _ word2: String) -> Bool {
    let a = counts(word1), b = counts(word2)
    for i in 0..<26 where (a[i] == 0) != (b[i] == 0) {
        return false  // a letter used in only one word
    }
    return a.sorted() == b.sorted()
}

private func counts(_ w: String) -> [Int] {
    var c = [Int](repeating: 0, count: 26)
    for ch in w.utf8 { c[Int(ch) - 97] += 1 }
    return c
}
```

<p class="dsa-note">Sorting 26 numbers is constant time.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Count of counts, no sort" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> instead of sorting, count how many letters have each count in word1 and cancel them with word2. Everything cancelling to 0 means the count multisets match.</p>

<ol><li>Presence check as before.</li><li>+1 per count in word1, −1 per count in word2.</li><li>All zero → true.</li></ol>

```swift
func closeStrings(_ word1: String, _ word2: String) -> Bool {
    let a = counts(word1), b = counts(word2)
    var countOfCounts: [Int: Int] = [:]
    for i in 0..<26 {
        if (a[i] == 0) != (b[i] == 0) { return false }
        countOfCounts[a[i], default: 0] += 1
        countOfCounts[b[i], default: 0] -= 1
    }
    return countOfCounts.values.allSatisfy { $0 == 0 }
}
```

<p class="dsa-note">Shows the multiset comparison directly.</p><p class="dsa-why"><b>Why these two checks are enough:</b> operation 1 sorts the letters any way you like; operation 2 swaps the counts of two present letters, and repeated swaps give any permutation of counts. Neither can add a letter or change the multiset of counts.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">word1 = <code>"cabbba"</code>, word2 = <code>"abbccc"</code></p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Letter</th><th>Count in word1</th><th>Count in word2</th></tr></thead><tbody><tr><td>a</td><td class=mono>2</td><td class=mono>1</td></tr><tr><td>b</td><td class=mono>3</td><td class=mono>2</td></tr><tr><td>c</td><td class=mono>1</td><td class=mono>3</td></tr><tr class="hit"><td>check</td><td class=mono>letters {a, b, c} in both; counts {1, 2, 3} in both</td><td class=mono>→ true ✓</td></tr></tbody></table></div>

<p class="dsa-note">Swap the names a ↔ c, then b ↔ a, then reorder: word1 becomes word2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Dictionaries</td><td>O(n)</td><td>O(k)</td><td>Works for any alphabet</td></tr><tr><td><span class="dsa-dot hue-amber"></span>26 counters + sort</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Count of counts</td><td>O(n)</td><td>O(1)</td><td>No sort</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Can A be transformed into B with these operations" → find what the operations <b>can't change</b> (invariants) and compare those.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Different lengths → false · same counts but different letters ("aab" vs "bbc" passes counts but fails the letter check... and "a" vs "b" fails it) · one letter only.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/valid-anagram/">#242 Valid Anagram</a> · <a href="/notes/dsa/sorting/sort-characters-by-frequency/">#451 Sort Characters by Frequency</a> · #1347 Minimum Number of Steps to Make Two Strings Anagram</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Same set of letters AND same multiset of letter counts. 26 counters, presence check, compare sorted counts. O(n).</p></div></div>
