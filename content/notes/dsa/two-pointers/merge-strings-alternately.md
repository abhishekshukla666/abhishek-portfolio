---
{
 "title": "Merge Strings Alternately",
 "lc": 1768,
 "difficulty": "Easy",
 "tags": [
  "Two sequences",
  "Leftover tail"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Two sequences (parallel pointers)",
 "weight": 19,
 "technique": "Alternate, then append the rest",
 "description": "Merge two strings by taking letters alternately, starting with word1. When one runs out, append the rest of the other.",
 "problem": [
  "Merge two strings by taking letters <b>alternately</b>, starting with word1. When one runs out, append the rest of the other.",
  "Like shuffling two decks by dropping one card from each in turn; the bigger deck's extra cards go on top at the end."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 100; lowercase letters."
 ],
 "example": "\"abc\",  \"pqr\"   → \"apbqcr\"\n\"ab\",   \"pqrs\"  → \"apbqrs\"\n\"abcd\", \"pq\"    → \"apbqcd\"",
 "exampleNote": "The longer word's tail is appended unchanged.",
 "approachCount": 2,
 "best": {
  "time": "O(m + n)",
  "space": "O(m + n)"
 },
 "prev": {
  "title": "Merge Sorted Array",
  "url": "/notes/dsa/two-pointers/merge-sorted-array/"
 },
 "next": {
  "title": "Is Subsequence",
  "url": "/notes/dsa/two-pointers/is-subsequence/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Direct" hue="blue" title="One index over both words" time="O(m + n)" space="O(m + n)" >}}
<p><b>Idea.</b> walk i from 0 while either word still has a letter at i; take word1[i] then word2[i] when they exist.</p>

<ol><li>Loop while <code>i &lt; a.count || i &lt; b.count</code>.</li><li>Append the letters that exist at i.</li></ol>

```swift
func mergeAlternately(_ word1: String,
                      _ word2: String) -> String {
    let a = Array(word1), b = Array(word2)
    var out = "", i = 0
    out.reserveCapacity(a.count + b.count)
    while i < a.count || i < b.count {
        if i < a.count { out.append(a[i]) }
        if i < b.count { out.append(b[i]) }
        i += 1
    }
    return out
}
```

<p class="dsa-note">No special case for the tail.</p>
{{< /approach >}}

{{< approach n="2" kind="Idiomatic" hue="blue" title="zip, then the leftover tail" time="O(m + n)" space="O(m + n)" >}}
<p><b>Idea.</b> <code>zip</code> pairs letters until the shorter word ends. Only one of the two <code>dropFirst</code> calls can leave anything.</p>

<ol><li>Append each zipped pair.</li><li>Append word1 after word2.count letters, and vice versa.</li></ol>

```swift
func mergeAlternately(_ word1: String,
                      _ word2: String) -> String {
    var out = ""
    for (x, y) in zip(word1, word2) {
        out.append(x)
        out.append(y)
    }
    out += word1.dropFirst(word2.count)  // one of these
    out += word2.dropFirst(word1.count)  // is empty
    return out
}
```

<p class="dsa-note">No index arithmetic at all.</p><p class="dsa-why"><b>Swift detail:</b> <code>String.count</code> is O(n) because it counts Characters, and <code>dropFirst(k)</code> walks k Characters. Both are fine here since each is used once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">word1 = <code>"ab"</code>, word2 = <code>"pqrs"</code> · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>a[i]</th><th>b[i]</th><th>out</th></tr></thead><tbody><tr><td>0</td><td class=mono>a</td><td class=mono>p</td><td class=mono>ap</td></tr><tr><td>1</td><td class=mono>b</td><td class=mono>q</td><td class=mono>apbq</td></tr><tr><td>2</td><td class=mono>—</td><td class=mono>r</td><td class=mono>apbqr</td></tr><tr class="hit"><td>3</td><td class=mono>—</td><td class=mono>s</td><td class=mono>apbqrs ✓</td></tr></tbody></table></div>

<p class="dsa-note">From i = 2 only word2 still has letters.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>One index</td><td>O(m + n)</td><td>O(m + n)</td><td>Any language</td></tr><tr class="hit"><td><span class="dsa-dot hue-blue"></span>zip + tail</td><td>O(m + n)</td><td>O(m + n)</td><td>Idiomatic Swift</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Interleave two sequences → one pointer per sequence (or zip), then <b>append the leftover tail</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal lengths (no tail) · one word of length 1 · very different lengths.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/merge-sorted-array/">#88 Merge Sorted Array</a> · #281 Zigzag Iterator · <a href="/notes/dsa/linked-list/merge-in-between-linked-lists/">#1669 Merge In Between Linked Lists</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>zip the two words, append each pair, then append word1.dropFirst(word2.count) and word2.dropFirst(word1.count). O(m + n).</p></div></div>
