---
{
 "title": "Group Shifted Strings",
 "lc": 249,
 "difficulty": "Medium",
 "tags": [
  "Group by key",
  "Normalise"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Canonical keys and bijection",
 "weight": 20,
 "technique": "Shift so it starts with 'a'",
 "description": "Shifting a string moves every letter forward by the same amount (z wraps to a). Group the strings that can be shifted into each other.",
 "problem": [
  "Shifting a string moves every letter forward by the same amount (z wraps to a). Group the strings that can be shifted into each other.",
  "Like a melody played in different keys: the notes change, but the gaps between them stay the same."
 ],
 "constraints": [
  "1 ≤ n ≤ 200; 1 ≤ |s| ≤ 50; lowercase.",
  "LeetCode Premium."
 ],
 "example": "Input:  [\"abc\",\"bcd\",\"acef\",\"xyz\",\n         \"az\",\"ba\",\"a\",\"z\"]\nOutput: [[\"acef\"], [\"a\",\"z\"],\n         [\"abc\",\"bcd\",\"xyz\"], [\"az\",\"ba\"]]",
 "exampleNote": "\"az\" and \"ba\" both have a gap of 25 (mod 26).",
 "approachCount": 3,
 "best": {
  "time": "O(n · k)",
  "space": "O(n · k)"
 },
 "prev": {
  "title": "Group Anagrams",
  "url": "/notes/dsa/hashing-and-frequency-counting/group-anagrams/"
 },
 "next": {
  "title": "Encode and Decode TinyURL",
  "url": "/notes/dsa/hashing-and-frequency-counting/encode-and-decode-tinyurl/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare with each existing group" time="O(n² · k)" space="O(n · k)" >}}
<p><b>Idea.</b> two strings are shifts of each other if they have the same length and every letter differs by the same amount mod 26.</p>

<ol><li>For each string, test against each group's first member.</li><li>Match → append; else start a group.</li></ol>

```swift
func groupStrings(_ strings: [String]) -> [[String]] {
    var groups: [[String]] = []
    for s in strings {
        if let g = groups.firstIndex(where: { isShift($0[0], s) }) {
            groups[g].append(s)
        } else {
            groups.append([s])
        }
    }
    return groups
}

private func isShift(_ a: String, _ b: String) -> Bool {
    let x = Array(a.utf8), y = Array(b.utf8)
    guard x.count == y.count else { return false }
    let d = (Int(y[0]) - Int(x[0]) + 26) % 26
    return zip(x, y).allSatisfy {
        (Int($1) - Int($0) + 26) % 26 == d
    }
}
```

<p class="dsa-note">Quadratic in the number of strings.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Key = string shifted to start at 'a'" time="O(n · k)" space="O(n · k)" >}}
<p><b>Idea.</b> shift every string so its first letter becomes 'a'. All strings in one group produce the same normalised string.</p>

<ol><li>Offset = first letter − 'a'.</li><li>Shift every letter back by the offset (mod 26).</li><li>Group by the result.</li></ol>

```swift
func groupStrings(_ strings: [String]) -> [[String]] {
    Array(Dictionary(grouping: strings) { s -> String in
        let a = Array(s.utf8), shift = Int(a[0]) - 97
        let key = a.map { UInt8((Int($0) - 97 - shift + 26) % 26 + 97) }
        return String(decoding: key, as: UTF8.self)
    }.values)
}
```

<p class="dsa-note">Readable keys: "bcd" → "abc".</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Key = gaps between neighbours" time="O(n · k)" space="O(n · k)" >}}
<p><b>Idea.</b> use the list of gaps between consecutive letters (mod 26) as the key; shifting doesn't change gaps. A <code>[Int]</code> is Hashable.</p>

<ol><li>Key = <code>(a[i] - a[i - 1] + 26) % 26</code> for each i.</li><li>Group by the key.</li></ol>

```swift
func groupStrings(_ strings: [String]) -> [[String]] {
    var groups: [[Int]: [String]] = [:]
    for s in strings {
        let a = Array(s.utf8)
        let key = a.indices.dropFirst().map {
            (Int(a[$0]) - Int(a[$0 - 1]) + 26) % 26
        }
        groups[key, default: []].append(s)
    }
    return Array(groups.values)
}
```

<p class="dsa-note">No string building; length is implied by the gap count.</p><p class="dsa-why"><b>Why + 26 before % 26?</b> In Swift, <code>%</code> keeps the sign of the left side: (−1) % 26 is −1, not 25. Adding 26 first keeps the result in 0…25.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">approach 2 keys for the example</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>String</th><th>Shift</th><th>Normalised key</th></tr></thead><tbody><tr><td>abc</td><td class=mono>0</td><td class=mono>abc</td></tr><tr><td>bcd</td><td class=mono>1</td><td class=mono>abc</td></tr><tr><td>xyz</td><td class=mono>23</td><td class=mono>abc</td></tr><tr><td>az</td><td class=mono>0</td><td class=mono>az</td></tr><tr><td>ba</td><td class=mono>1</td><td class=mono>az</td></tr><tr><td>a, z</td><td class=mono>0, 25</td><td class=mono>a</td></tr><tr class="hit"><td>acef</td><td class=mono>0</td><td class=mono>acef → 4 groups ✓</td></tr></tbody></table></div>

<p class="dsa-note">Single letters always group together.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Compare with groups</td><td>O(n² · k)</td><td>O(n · k)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Normalised string key</td><td>O(n · k)</td><td>O(n · k)</td><td>Readable keys</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Gap list key</td><td>O(n · k)</td><td>O(n · k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Same up to a shift / transformation" → map each item to a <b>canonical form</b> the transformation doesn't change.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Wrap-around ("az" and "ba") · single-letter strings · different lengths never match · Swift's negative <code>%</code>.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/group-anagrams/">#49 Group Anagrams</a> · <a href="/notes/dsa/hashing-and-frequency-counting/isomorphic-strings/">#205 Isomorphic Strings</a> · #1153 String Transforms Into Another String</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Key = gaps between neighbours mod 26 (or shift to start at 'a'); group by key. O(n · k).</p></div></div>
