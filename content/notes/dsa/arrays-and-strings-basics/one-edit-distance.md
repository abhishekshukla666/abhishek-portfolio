---
{
 "title": "One Edit Distance",
 "lc": 161,
 "difficulty": "Medium",
 "tags": [
  "Two pointers",
  "Exactly one"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Simulation and string building",
 "weight": 19,
 "technique": "First mismatch, then compare",
 "description": "Return true if s and t are exactly one edit apart: insert one character, delete one, or replace one.",
 "problem": [
  "Return <code>true</code> if <code>s</code> and <code>t</code> are <b>exactly one</b> edit apart: insert one character, delete one, or replace one.",
  "Like comparing two drafts of a sentence: line them up, find the first difference, and check that everything after it lines up again."
 ],
 "constraints": [
  "0 ≤ |s|, |t| ≤ 10⁴; letters, digits and symbols.",
  "LeetCode Premium. Equal strings are zero edits apart → false."
 ],
 "example": "Input:  s = \"ab\", t = \"acb\"  → true (insert c)\nInput:  s = \"cab\", t = \"ad\"  → false\nInput:  s = \"1203\", t = \"1213\" → true (replace)",
 "exampleNote": "Lengths may differ by at most one.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n) bytes"
 },
 "prev": {
  "title": "Count and Say",
  "url": "/notes/dsa/arrays-and-strings-basics/count-and-say/"
 },
 "next": {
  "title": "Add Bold Tag in String",
  "url": "/notes/dsa/arrays-and-strings-basics/add-bold-tag-in-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Full edit distance" time="O(m·n)" space="O(n)" >}}
<p><b>Idea.</b> compute the edit distance with the classic DP (two rows), and check it equals 1.</p>

<ol><li><code>cur[j + 1]</code> = diagonal if equal, else 1 + min of the three neighbours.</li><li>Answer: distance == 1.</li></ol>

```swift
func isOneEditDistance(_ s: String, _ t: String) -> Bool {
    let a = Array(s), b = Array(t)
    var prev = Array(0...b.count)
    for i in 0..<a.count {
        var cur = [i + 1] + [Int](repeating: 0, count: b.count)
        for j in 0..<b.count {
            cur[j + 1] = a[i] == b[j]
                ? prev[j]
                : 1 + min(prev[j], prev[j + 1], cur[j])
        }
        prev = cur
    }
    return prev[b.count] == 1
}
```

<p class="dsa-note">Solves a much bigger problem than asked.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Two pointers with an edit counter" time="O(n)" space="O(n) bytes" >}}
<p><b>Idea.</b> walk both strings together. On a mismatch, count an edit and step past it the way the lengths dictate: skip in the longer string, or in both if they're the same length.</p>

<ol><li>Match → advance both.</li><li>Mismatch → edits += 1; more than 1 → false.</li><li>Add leftover characters as edits; answer edits == 1.</li></ol>

```swift
func isOneEditDistance(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8), b = Array(t.utf8)
    guard abs(a.count - b.count) <= 1 else { return false }
    var i = 0, j = 0, edits = 0
    while i < a.count && j < b.count {
        if a[i] == b[j] { i += 1; j += 1; continue }
        edits += 1
        if edits > 1 { return false }
        if a.count > b.count { i += 1 }       // delete from s
        else if a.count < b.count { j += 1 }  // insert into s
        else { i += 1; j += 1 }               // replace
    }
    edits += (a.count - i) + (b.count - j)    // leftover tail
    return edits == 1
}
```

<p class="dsa-note">Handles the end-of-string case through the leftovers.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="First mismatch, compare the rest" time="O(n)" space="O(n) bytes" >}}
<p><b>Idea.</b> make <code>a</code> the shorter string. At the first mismatch, the rest must line up: same lengths → compare after i in both; otherwise compare <code>a[i...]</code> with <code>b[(i + 1)...]</code>. No mismatch → b must have exactly one extra character at the end.</p>

<ol><li>Swap so a is shorter; length gap ≤ 1.</li><li>First i with <code>a[i] != b[i]</code> → compare the tails.</li><li>No mismatch → <code>a.count + 1 == b.count</code>.</li></ol>

```swift
func isOneEditDistance(_ s: String, _ t: String) -> Bool {
    var a = Array(s.utf8), b = Array(t.utf8)
    if a.count > b.count { swap(&a, &b) }  // a is shorter
    guard b.count - a.count <= 1 else { return false }
    for i in a.indices where a[i] != b[i] {
        if a.count == b.count {  // replace
            return a[(i + 1)...].elementsEqual(b[(i + 1)...])
        }
        return a[i...].elementsEqual(b[(i + 1)...])  // insert
    }
    return a.count + 1 == b.count  // extra char at the end
}
```

<p class="dsa-note">Slices are views, so the tail comparison copies nothing.</p><p class="dsa-why"><b>Why is equal → false?</b> "Exactly one" edit: identical strings are zero edits apart, and the final line returns false for them because the lengths are equal.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"ab"</code>, t = <code>"acb"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>a[i]</th><th>b[i]</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td class=mono>a</td><td class=mono>a</td><td class=mono>match</td></tr><tr class="hit"><td>1</td><td class=mono>b</td><td class=mono>c</td><td class=mono>mismatch, lengths differ → compare a[1...] "b" with b[2...] "b" → equal → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">The extra 'c' in t is the one insertion.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Edit distance DP</td><td>O(m·n)</td><td>O(n)</td><td>General tool, too much here</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Two pointers + counter</td><td>O(n)</td><td>O(n) bytes</td><td>Easy to extend to k edits</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>First mismatch + tails</td><td>O(n)</td><td>O(n) bytes</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Exactly / at most one edit" → line the strings up, find the <b>first mismatch</b>, and require the rest to match.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal strings → false · length gap ≥ 2 → false · the difference is the last character ("ab" vs "abc") · empty vs one character → true.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/edit-distance/">#72 Edit Distance</a> · #583 Delete Operation for Two Strings · #1790 Check if One String Swap Can Make Strings Equal</p></div><div class="tk hue-green"><span class="num">In one line</span><p>a = shorter. First mismatch i: same length → tails after i equal; else a[i…] == b[i + 1…]. No mismatch → b is one longer. O(n).</p></div></div>
