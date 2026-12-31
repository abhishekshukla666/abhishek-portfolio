---
{
 "title": "My Calendar II",
 "lc": 731,
 "difficulty": "Medium",
 "tags": [
  "Sweep line",
  "Intervals"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Ordered set applications",
 "weight": 66,
 "technique": "Refuse if anything would be booked three times",
 "description": "book(start, end) adds [start, end) unless it would create a triple booking (some time covered by three events). Double bookings are fine.",
 "problem": [
  "book(start, end) adds [start, end) unless it would create a triple booking (some time covered by three events). Double bookings are fine.",
  "Keep the double-booked parts separately: a new event is refused if it overlaps any of them. Or sweep over all boundaries counting how many events are active."
 ],
 "constraints": [
  "0 ≤ start &lt; end ≤ 10⁹; up to 1000 calls."
 ],
 "example": "book(10,20) → true\nbook(50,60) → true\nbook(10,40) → true\nbook(5,15)  → false\nbook(5,10)  → true\nbook(25,55) → true",
 "exampleNote": "[5, 15) would triple-book [10, 15).",
 "approachCount": 2,
 "best": {
  "time": "O(n) per book",
  "space": "O(n)"
 },
 "prev": {
  "title": "My Calendar I",
  "url": "/notes/dsa/binary-tree/my-calendar-i/"
 },
 "next": {
  "title": "Stock Price Fluctuation",
  "url": "/notes/dsa/binary-tree/stock-price-fluctuation/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sweep line over boundary counts" time="O(n log n) per book" space="O(n)" >}}
<p><b>Idea.</b> +1 at each start, −1 at each end. Add the new event, sweep the boundaries in order, and if the running count ever reaches 3, undo and refuse.</p>

<ol><li>delta[start] += 1; delta[end] −= 1.</li><li>Sweep sorted keys; active ≥ 3 → undo, false.</li></ol>

```swift
class MyCalendarTwo {
    private var delta: [Int: Int] = [:]
    func book(_ start: Int, _ end: Int) -> Bool {
        delta[start, default: 0] += 1
        delta[end, default: 0] -= 1
        var active = 0
        for key in delta.keys.sorted() {
            active += delta[key]!
            if active >= 3 {  // undo and refuse
                delta[start]! -= 1; delta[end]! += 1
                return false
            }
        }
        return true
    }
}
```

<p class="dsa-note">Generalises to "at most k overlaps" (and to #732).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bookings + double-booked overlaps" time="O(n) per book" space="O(n)" >}}
<p><b>Idea.</b> overlaps holds every region booked twice. The new event may not touch any of them; otherwise record its overlaps with existing bookings as new double regions.</p>

<ol><li>Overlaps an overlap → false.</li><li>For each booking it overlaps: add the intersection to overlaps.</li><li>Add the booking.</li></ol>

```swift
class MyCalendarTwo {
    private var booked: [(Int, Int)] = []
    private var overlaps: [(Int, Int)] = []  // booked twice
    func book(_ start: Int, _ end: Int) -> Bool {
        for (s, e) in overlaps where start < e && s < end {
            return false  // would be a triple booking
        }
        for (s, e) in booked where start < e && s < end {
            overlaps.append((max(s, start), min(e, end)))
        }
        booked.append((start, end))
        return true
    }
}
```

<p class="dsa-note">Linear per call, no sorting.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Hits an overlap?</th><th>New overlaps</th><th>Result</th></tr></thead><tbody><tr><td>(10, 20), (50, 60)</td><td>no</td><td></td><td>true, true</td></tr><tr><td>(10, 40)</td><td>no</td><td>[10, 20)</td><td>true</td></tr><tr><td>(5, 15)</td><td>[10, 20)</td><td></td><td>false</td></tr><tr class="hit"><td>(5, 10)</td><td>no</td><td></td><td>true</td></tr><tr><td>(25, 55)</td><td>no</td><td>[25, 40), [50, 55)</td><td>true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sweep line</td><td>O(n log n)</td><td>O(n)</td><td>Any k</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Overlap list</td><td>O(n)</td><td>O(n)</td><td>Default for k = 2</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Limit how many intervals may overlap → <b>sweep line</b> counts, or track the overlaps themselves.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Touching endpoints · same interval three times · nested intervals.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/my-calendar-i/">#729 My Calendar I</a> · #732 My Calendar III · <a href="/notes/dsa/intervals/meeting-rooms-ii/">#253 Meeting Rooms II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Refuse if it hits a double region; else add its intersections with bookings as double regions.</p></div></div>
