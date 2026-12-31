---
{
 "title": "My Calendar I",
 "lc": 729,
 "difficulty": "Medium",
 "tags": [
  "Ordered set",
  "Binary search"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Ordered set applications",
 "weight": 65,
 "technique": "Only the neighbours in sorted order can clash",
 "description": "book(start, end) adds [start, end) if it doesn't overlap any existing booking; return whether it was added.",
 "problem": [
  "book(start, end) adds [start, end) if it doesn't overlap any existing booking; return whether it was added.",
  "Keep bookings sorted by start. A new interval can only clash with the booking just before it or just after it."
 ],
 "constraints": [
  "0 ≤ start &lt; end ≤ 10⁹; up to 1000 calls.",
  "Swift has no TreeMap: use a sorted array + binary search."
 ],
 "example": "book(10, 20) → true\nbook(15, 25) → false\nbook(20, 30) → true",
 "exampleNote": "[20, 30) touches [10, 20) but doesn't overlap.",
 "approachCount": 2,
 "best": {
  "time": "O(log n) search + O(n) insert",
  "space": "O(n)"
 },
 "prev": {
  "title": "Largest BST Subtree",
  "url": "/notes/dsa/binary-tree/largest-bst-subtree/"
 },
 "next": {
  "title": "My Calendar II",
  "url": "/notes/dsa/binary-tree/my-calendar-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every booking" time="O(n) per book" space="O(n)" >}}
<p><b>Idea.</b> two half-open intervals overlap iff start &lt; e and s &lt; end.</p>

<ol><li>Any overlap → false.</li><li>Else append.</li></ol>

```swift
class MyCalendar {
    private var booked: [(Int, Int)] = []
    func book(_ start: Int, _ end: Int) -> Bool {
        for (s, e) in booked where start < e && s < end {
            return false  // overlaps [s, e)
        }
        booked.append((start, end))
        return true
    }
}
```

<p class="dsa-note">Fine at 1000 calls.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sorted array + binary search" time="O(log n) search + O(n) insert" space="O(n)" >}}
<p><b>Idea.</b> find the first booking whose start ≥ start. It must start at or after end; the booking before it must end at or before start.</p>

<ol><li>lo = lower bound of start.</li><li>starts[lo] &lt; end → false.</li><li>ends[lo − 1] &gt; start → false.</li><li>Insert at lo.</li></ol>

```swift
class MyCalendar {
    private var starts: [Int] = [], ends: [Int] = []  // sorted
    func book(_ start: Int, _ end: Int) -> Bool {
        var lo = 0, hi = starts.count  // first start >= start
        while lo < hi {
            let mid = (lo + hi) / 2
            if starts[mid] < start { lo = mid + 1 } else { hi = mid }
        }
        if lo < starts.count && starts[lo] < end { return false }
        if lo > 0 && ends[lo - 1] > start { return false }
        starts.insert(start, at: lo)
        ends.insert(end, at: lo)
        return true
    }
}
```

<p class="dsa-note">A balanced BST (TreeMap) would make the insert O(log n) too.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>lo</th><th>Neighbours</th><th>Result</th></tr></thead><tbody><tr><td>(10, 20)</td><td>0</td><td>none</td><td>true</td></tr><tr><td>(15, 25)</td><td>1</td><td>before ends 20 &gt; 15</td><td>false</td></tr><tr class="hit"><td>(20, 30)</td><td>1</td><td>before ends 20 ≤ 20</td><td>true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan all</td><td>O(n) / call</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sorted + binary search</td><td>O(log n) + insert</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Insert intervals without overlap → keep them <b>sorted</b>; check only the <b>neighbours</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Touching intervals (allowed) · inside another · before everything.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/my-calendar-ii/">#731 My Calendar II</a> · #732 My Calendar III · <a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = first start ≥ start; clash if starts[lo] &lt; end or ends[lo − 1] &gt; start.</p></div></div>
