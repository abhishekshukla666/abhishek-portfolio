---
{
 "title": "Group Anagrams",
 "lc": 49,
 "difficulty": "Medium",
 "tags": [
  "Group by key",
  "Canonical form"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Canonical keys and bijection",
 "weight": 19,
 "technique": "Group by a canonical key",
 "description": "Group the strings that are anagrams of each other. Return the groups in any order.",
 "problem": [
  "Group the strings that are <b>anagrams</b> of each other. Return the groups in any order.",
  "Like sorting Scrabble racks: two racks with the same tiles belong together, however the tiles are arranged."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; 0 ≤ |s| ≤ 100; lowercase letters."
 ],
 "example": "Input:  [\"eat\",\"tea\",\"tan\",\"ate\",\"nat\",\"bat\"]\nOutput: [[\"bat\"], [\"nat\",\"tan\"],\n         [\"ate\",\"eat\",\"tea\"]]",
 "exampleNote": "Group order and order inside a group don't matter.",
 "approachCount": 3,
 "best": {
  "time": "O(n · k)",
  "space": "O(n · k)"
 },
 "prev": {
  "title": "Word Pattern",
  "url": "/notes/dsa/hashing-and-frequency-counting/word-pattern/"
 },
 "next": {
  "title": "Group Shifted Strings",
  "url": "/notes/dsa/hashing-and-frequency-counting/group-shifted-strings/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare with each existing group" time="O(n² · k)" space="O(n · k)" >}}
<p><b>Idea.</b> for each string, find an existing group whose first member is an anagram of it; otherwise start a new group.</p>

<ol><li>Compare with each group's first string (count letters).</li><li>Match → append; else new group.</li></ol>

```swift
func groupAnagrams(_ strs: [String]) -> [[String]] {
    var groups: [[String]] = []
    for s in strs {
        let sig = counts(s)
        if let g = groups.firstIndex(where: { counts($0[0]) == sig }) {
            groups[g].append(s)
        } else {
            groups.append([s])
        }
    }
    return groups
}

private func counts(_ s: String) -> [Int] {
    var c = [Int](repeating: 0, count: 26)
    for b in s.utf8 { c[Int(b) - 97] += 1 }
    return c
}
```

<p class="dsa-note">Many groups means many comparisons.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Key = sorted letters" time="O(n · k log k)" space="O(n · k)" >}}
<p><b>Idea.</b> anagrams have identical sorted letters, so the sorted string is a canonical key.</p>

<ol><li>Key = <code>String(s.sorted())</code>.</li><li><code>Dictionary(grouping:by:)</code>.</li></ol>

```swift
func groupAnagrams(_ strs: [String]) -> [[String]] {
    Array(Dictionary(grouping: strs) { String($0.sorted()) }
        .values)
}
```

<p class="dsa-note">Short and very common.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Key = 26 letter counts" time="O(n · k)" space="O(n · k)" >}}
<p><b>Idea.</b> use the letter counts themselves as the key. A <code>[Int]</code> is Hashable in Swift, so no sorting is needed.</p>

<ol><li>Key = counts of a…z.</li><li>Append to <code>groups[key, default: []]</code>.</li></ol>

```swift
func groupAnagrams(_ strs: [String]) -> [[String]] {
    var groups: [[Int]: [String]] = [:]
    for s in strs {
        var key = [Int](repeating: 0, count: 26)
        for b in s.utf8 { key[Int(b) - 97] += 1 }
        groups[key, default: []].append(s)
    }
    return Array(groups.values)
}
```

<p class="dsa-note">Linear in the total length.</p><p class="dsa-why"><b>Which key?</b> Sorting costs k log k per string but makes a compact key; counting is O(k) but every key is 26 integers to hash. For short strings they're close; for long strings counting wins.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>String</th><th>Key (sorted)</th><th>Group</th></tr></thead><tbody><tr><td>eat</td><td>aet</td><td>1</td></tr><tr><td>tea</td><td>aet</td><td>1</td></tr><tr><td>tan</td><td>ant</td><td>2</td></tr><tr><td>ate</td><td>aet</td><td>1</td></tr><tr><td>nat</td><td>ant</td><td>2</td></tr><tr class="hit"><td>bat</td><td>abt</td><td>3 → 3 groups ✓</td></tr></tbody></table></div>

<p class="dsa-note">Strings with the same key land in the same group.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Compare with groups</td><td>O(n² · k)</td><td>O(n · k)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sorted key</td><td>O(n · k log k)</td><td>O(n · k)</td><td>Short and common</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Count key</td><td>O(n · k)</td><td>O(n · k)</td><td>Default for long strings</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Group items that are equivalent" → compute a <b>canonical key</b> for each and group by it.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty strings group together · one string → one group · keys must capture counts, not just the set of letters ("aab" vs "abb").</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/valid-anagram/">#242 Valid Anagram</a> · <a href="/notes/dsa/hashing-and-frequency-counting/group-shifted-strings/">#249 Group Shifted Strings</a> · <a href="/notes/dsa/sliding-window/find-all-anagrams-in-a-string/">#438 Find All Anagrams in a String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Key = sorted letters (or 26 counts as [Int]); group with Dictionary(grouping:by:). O(n · k log k) or O(n · k).</p></div></div>
