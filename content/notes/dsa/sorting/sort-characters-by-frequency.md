---
{
 "title": "Sort Characters By Frequency",
 "lc": 451,
 "difficulty": "Medium",
 "tags": [
  "Counting",
  "Bucket sort"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Counting and bucketing",
 "weight": 10,
 "technique": "Bucket by count, read high to low",
 "description": "Rearrange s so characters appear in decreasing order of frequency, with equal characters kept together. Any order among ties is fine.",
 "problem": [
  "Rearrange <code>s</code> so characters appear in <b>decreasing order of frequency</b>, with equal characters kept together. Any order among ties is fine.",
  "Like sorting a box of buttons into piles by colour, then laying out the biggest pile first."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 × 10⁵; letters and digits.",
  "'A' and 'a' are different characters."
 ],
 "example": "\"tree\"   → \"eert\"  (or \"eetr\")\n\"cccaaa\" → \"cccaaa\" (or \"aaaccc\")\n\"Aabb\"   → \"bbAa\"  (or \"bbaA\")",
 "exampleNote": "\"cacaca\" is not allowed: equal characters must be together.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Find the Kth Largest Integer in the Array",
  "url": "/notes/dsa/sorting/find-the-kth-largest-integer-in-the-array/"
 },
 "next": {
  "title": "Maximum Gap",
  "url": "/notes/dsa/sorting/maximum-gap/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort every character by its count" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> count first, then sort the characters of s by (count descending, character). The tie-break on the character keeps equal characters next to each other.</p>

<ol><li>Count with a dictionary.</li><li>Sort s by frequency, then by character.</li><li>Join.</li></ol>

```swift
func frequencySort(_ s: String) -> String {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    return String(s.sorted {
        freq[$0]! != freq[$1]! ? freq[$0]! > freq[$1]!
                               : $0 < $1  // keep groups together
    })
}
```

<p class="dsa-note">Sorts all n characters even though there are few distinct ones.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort the distinct characters only" time="O(n + k log k)" space="O(n)" >}}
<p><b>Idea.</b> only the k distinct characters need ordering. Sort the (character, count) pairs by count and write each one count times.</p>

<ol><li>Count.</li><li>Sort the pairs by count, descending.</li><li>Append <code>String(repeating:count:)</code> for each.</li></ol>

```swift
func frequencySort(_ s: String) -> String {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    var out = ""
    for (ch, f) in freq.sorted(by: { $0.value > $1.value }) {
        out += String(repeating: ch, count: f)
    }
    return out
}
```

<p class="dsa-note">k ≤ 62 here, so the sort is tiny.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bucket sort by frequency" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> a count is between 1 and n, so use the count itself as an index: bucket[f] holds the characters seen exactly f times. Read buckets from n down to 1.</p>

<ol><li>Count.</li><li><code>buckets[f].append(ch)</code>.</li><li>From the highest bucket down, append each character f times.</li></ol>

```swift
func frequencySort(_ s: String) -> String {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    var buckets = [[Character]](repeating: [],
                                count: s.count + 1)
    for (ch, f) in freq { buckets[f].append(ch) }
    var out = ""
    for f in stride(from: s.count, through: 1, by: -1) {
        for ch in buckets[f] {
            out += String(repeating: ch, count: f)
        }
    }
    return out
}
```

<p class="dsa-note">No comparison sort at all.</p><p class="dsa-why"><b>Why buckets work:</b> frequencies are integers in 1…n, a bounded range, so they can be indices. That's counting sort applied to the counts, the same trick as Top K Frequent Elements.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"tree"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>State</th></tr></thead><tbody><tr><td>Count</td><td class=mono>t: 1, r: 1, e: 2</td></tr><tr><td>Buckets</td><td class=mono>[1]: t, r · [2]: e</td></tr><tr><td>Read f = 2</td><td class=mono>"ee"</td></tr><tr class="hit"><td>Read f = 1</td><td class=mono>"ee" + "t" + "r" = "eetr" ✓</td></tr></tbody></table></div>

<p class="dsa-note">t and r tie, so either order is accepted.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort all characters</td><td>O(n log n)</td><td>O(n)</td><td>Shortest code</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort distinct only</td><td>O(n + k log k)</td><td>O(n)</td><td>Practical default</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Buckets by count</td><td>O(n)</td><td>O(n)</td><td>Linear-time answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Order by <b>frequency</b> → counts are bounded by n, so bucket them by count instead of comparison-sorting.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Case matters (A ≠ a) · ties in any order · one distinct character · digits mixed with letters.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/top-k-frequent-elements/">#347 Top K Frequent Elements</a> · <a href="/notes/dsa/heaps-and-priority-queues/top-k-frequent-words/">#692 Top K Frequent Words</a> · #1636 Sort Array by Increasing Frequency</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Count; buckets[f] = characters with count f; walk f from n down to 1 and append each character f times. O(n).</p></div></div>
