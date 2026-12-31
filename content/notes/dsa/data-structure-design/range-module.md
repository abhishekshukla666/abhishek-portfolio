---
{
 "title": "Range Module",
 "lc": 715,
 "difficulty": "Hard",
 "tags": [
  "Sorted intervals",
  "Binary search"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Complex system design",
 "weight": 16,
 "technique": "Keep disjoint half-open intervals sorted; find the affected block",
 "description": "Track half-open ranges [left, right) of numbers. addRange adds a range, removeRange removes one, and queryRange(left, right) asks whether every number in [",
 "problem": [
  "Track half-open ranges [left, right) of numbers. addRange adds a range, removeRange removes one, and queryRange(left, right) asks whether every number in [left, right) is tracked.",
  "The tracked set is a sorted list of disjoint intervals. Every operation touches one contiguous block of that list, which binary search can find. In other languages a TreeMap does this in O(log n); Swift has no sorted map, so the block is replaced in the array."
 ],
 "constraints": [
  "1 ≤ left &lt; right ≤ 10⁹; up to 10⁴ calls."
 ],
 "example": "addRange(10, 20)\nremoveRange(14, 16)\nqueryRange(10, 14) → true\nqueryRange(13, 15) → false\nqueryRange(16, 17) → true",
 "exampleNote": "Tracked after the remove: [10, 14) and [16, 20).",
 "approachCount": 2,
 "best": {
  "time": "query O(log n), add/remove O(log n + shift)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Design a Food Rating System",
  "url": "/notes/dsa/data-structure-design/design-a-food-rating-system/"
 },
 "next": {
  "title": "Design Search Autocomplete System",
  "url": "/notes/dsa/data-structure-design/design-search-autocomplete-system/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sorted interval list, linear passes" time="O(n) per call" space="O(n)" >}}
<p><b>Idea.</b> add is Insert Interval (touching ranges merge); remove keeps the left and right leftovers of each overlapping interval; query looks for one interval containing [left, right).</p>

<ol><li>add: copy before, fold overlapping/touching into cur, copy after.</li><li>remove: untouched → keep; else keep [lo, left) and [right, hi) if non-empty.</li><li>query: any lo ≤ left and right ≤ hi.</li></ol>

```swift
class RangeModule {
    private var r: [[Int]] = []  // sorted, disjoint, not touching
    func addRange(_ left: Int, _ right: Int) {
        var out: [[Int]] = [], cur = [left, right], placed = false
        for iv in r {
            if iv[1] < cur[0] { out.append(iv) }  // before
            else if iv[0] > cur[1] {                // after
                if !placed { out.append(cur); placed = true }
                out.append(iv)
            } else {                                // merge
                cur = [min(cur[0], iv[0]), max(cur[1], iv[1])]
            }
        }
        if !placed { out.append(cur) }
        r = out
    }
    func queryRange(_ left: Int, _ right: Int) -> Bool {
        r.contains { $0[0] <= left && right <= $0[1] }
    }
    func removeRange(_ left: Int, _ right: Int) {
        var out: [[Int]] = []
        for iv in r {
            if iv[1] <= left || iv[0] >= right { out.append(iv); continue }
            if iv[0] < left { out.append([iv[0], left]) }    // left part
            if iv[1] > right { out.append([right, iv[1]]) }  // right part
        }
        r = out
    }
}
```

<p class="dsa-note">Clear, and fast enough at 10⁴ calls.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search the affected block + replaceSubrange" time="query O(log n), add/remove O(log n + shift)" space="O(n)" >}}
<p><b>Idea.</b> intervals that touch [left, right] are r[i..&lt;j] with i = first hi ≥ left and j = first lo &gt; right; replace them with one merged interval. For remove, use hi &gt; left and lo &lt; right and keep the two leftover pieces.</p>

<ol><li>add: i, j; merged = [min(left, r[i].lo), max(right, r[j − 1].hi)]; replace i..&lt;j.</li><li>query: last interval with lo ≤ left must have hi ≥ right.</li><li>remove: i = first hi ≥ left + 1, j = first lo ≥ right; replace with leftovers.</li></ol>

```swift
class RangeModule {
    private var r: [(lo: Int, hi: Int)] = []  // sorted, disjoint
    private func firstEnding(atLeast x: Int) -> Int {
        var lo = 0, hi = r.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if r[mid].hi < x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
    private func firstStarting(after x: Int) -> Int {
        var lo = 0, hi = r.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if r[mid].lo <= x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
    func addRange(_ left: Int, _ right: Int) {
        let i = firstEnding(atLeast: left)
        let j = firstStarting(after: right)  // r[i..<j] touch it
        var lo = left, hi = right
        if i < j { lo = min(lo, r[i].lo); hi = max(hi, r[j - 1].hi) }
        r.replaceSubrange(i..<j, with: [(lo: lo, hi: hi)])
    }
    func queryRange(_ left: Int, _ right: Int) -> Bool {
        let i = firstStarting(after: left) - 1  // lo <= left
        return i >= 0 && r[i].hi >= right
    }
    func removeRange(_ left: Int, _ right: Int) {
        let i = firstEnding(atLeast: left + 1)  // hi > left
        let j = firstStarting(after: right - 1)  // lo < right
        guard i < j else { return }
        var pieces: [(lo: Int, hi: Int)] = []
        if r[i].lo < left { pieces.append((r[i].lo, left)) }
        if r[j - 1].hi > right { pieces.append((right, r[j - 1].hi)) }
        r.replaceSubrange(i..<j, with: pieces)
    }
}
```

<p class="dsa-note">The shift inside replaceSubrange is a fast memmove; a TreeMap would make it O(log n).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>i, j</th><th>r after</th><th>Returns</th></tr></thead><tbody><tr><td>add(10, 20)</td><td>0, 0</td><td>[10, 20)</td><td></td></tr><tr><td>remove(14, 16)</td><td>0, 1</td><td>[10, 14) [16, 20)</td><td></td></tr><tr><td>query(10, 14)</td><td>i = 0</td><td></td><td>14 ≥ 14 → true</td></tr><tr><td>query(13, 15)</td><td>i = 0</td><td></td><td>14 &lt; 15 → false</td></tr><tr class="hit"><td>query(16, 17)</td><td>i = 1</td><td></td><td>20 ≥ 17 → true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Linear passes</td><td>O(n) per call</td><td>O(n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Binary search + replace</td><td>O(log n) query</td><td>O(n)</td><td>Default in Swift</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Add/remove/query ranges over a huge number line → <b>sorted disjoint intervals</b>; find the affected block by binary search.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Touching ranges merge on add · remove splits one interval in two · query across a gap.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/insert-interval/">#57 Insert Interval</a> · #352 Data Stream as Disjoint Intervals · <a href="/notes/dsa/binary-tree/my-calendar-i/">#729 My Calendar I</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>add: replace r[first hi ≥ left ..&lt; first lo &gt; right] with the merge; query: last lo ≤ left covers right?</p></div></div>
