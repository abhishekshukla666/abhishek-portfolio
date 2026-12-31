---
{
 "title": "Partition Labels",
 "lc": 763,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Last occurrence",
  "Merge intervals"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Greedy selection",
 "weight": 10,
 "technique": "A part can't end before the last copy of any letter in it",
 "description": "Split s into as many parts as possible so that each letter appears in at most one part. Return the part sizes.",
 "problem": [
  "Split s into as many parts as possible so that each letter appears in at most one part. Return the part sizes.",
  "Each letter occupies the span from its first to its last occurrence. Overlapping spans must share a part, so the parts are exactly the merged spans. Equivalently: extend the current part to the furthest last-occurrence seen; cut when you reach it."
 ],
 "constraints": [
  "1 ≤ s.length ≤ 500; lowercase letters."
 ],
 "example": "\"ababcbacadefegde\n hijhklij\" → [9, 7, 8]\n\"eccbbbbdec\" → [10]",
 "exampleNote": "Parts: \"ababcbaca\", \"defegde\", \"hijhklij\".",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Number of Events That Can Be Attended",
  "url": "/notes/dsa/intervals/maximum-number-of-events-that-can-be-attended/"
 },
 "next": {
  "title": "Two Best Non-Overlapping Events",
  "url": "/notes/dsa/intervals/two-best-non-overlapping-events/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Letter spans, then merge them" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> build [first, last] for each letter, sort by first, merge overlapping spans; each merged span is one part.</p>

<ol><li>first[c], last[c] for each letter.</li><li>Sort spans by first (at most 26).</li><li>Merge; emit end − start + 1 per block.</li></ol>

```swift
func partitionLabels(_ s: String) -> [Int] {
    var first = [Int](repeating: -1, count: 26), last = first
    for (i, ch) in s.utf8.enumerated() {
        let c = Int(ch) - 97
        if first[c] < 0 { first[c] = i }
        last[c] = i
    }
    let spans = (0..<26).filter { first[$0] >= 0 }
        .map { (first[$0], last[$0]) }.sorted { $0.0 < $1.0 }
    var out: [Int] = []
    var start = spans[0].0, end = spans[0].1
    for (f, l) in spans.dropFirst() {
        if f > end { out.append(end - start + 1); start = f }
        end = max(end, l)
    }
    out.append(end - start + 1)
    return out
}
```

<p class="dsa-note">Shows the link to Merge Intervals; at most 26 spans.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Last index + one greedy pass" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> record each letter's last index. Walk s keeping end = furthest last index of letters seen in this part; when i reaches end, cut.</p>

<ol><li>last[c] = final index of c.</li><li>end = max(end, last[s[i]]).</li><li>i == end → append size; start = i + 1.</li></ol>

```swift
func partitionLabels(_ s: String) -> [Int] {
    let c = Array(s.utf8).map { Int($0) - 97 }
    var last = [Int](repeating: 0, count: 26)
    for (i, x) in c.enumerated() { last[x] = i }
    var out: [Int] = [], start = 0, end = 0
    for (i, x) in c.enumerated() {
        end = max(end, last[x])  // the part must reach here
        if i == end { out.append(end - start + 1); start = i + 1 }
    }
    return out
}
```

<p class="dsa-note">No sorting; the walk itself does the merging.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"ababcbacadefegdehijhklij" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Letter</th><th>end</th><th>Cut?</th></tr></thead><tbody><tr><td>0</td><td>a</td><td>8</td><td></td></tr><tr><td>1 … 7</td><td>b c …</td><td>8</td><td></td></tr><tr><td>8</td><td>a</td><td>8</td><td>size 9</td></tr><tr><td>9 … 14</td><td>d e f g</td><td>15</td><td></td></tr><tr><td>15</td><td>e</td><td>15</td><td>size 7</td></tr><tr class="hit"><td>16 … 23</td><td>h i j k l</td><td>23</td><td>size 8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Merge letter spans</td><td>O(n)</td><td>O(1)</td><td>Shows the interval view</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Last index greedy</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Group elements so each value stays in one group → spans [first, last] per value, <b>merge</b> them (or extend to the furthest last index).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One letter repeated → one part · all distinct → all 1s · a letter at both ends → one part.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a> · <a href="/notes/dsa/stacks/max-chunks-to-make-sorted/">#769 Max Chunks To Make Sorted</a> · #2405 Optimal Partition of String</p></div><div class="tk hue-green"><span class="num">In one line</span><p>last[c]; end = max(end, last[s[i]]); i == end → cut.</p></div></div>
