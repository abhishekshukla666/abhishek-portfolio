---
{
 "title": "Car Pooling",
 "lc": 1094,
 "difficulty": "Medium",
 "tags": [
  "Difference array",
  "Capacity check"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Difference array",
 "weight": 11,
 "technique": "Board +p, drop −p, running load",
 "description": "A car drives east only, with capacity seats. Each trip [p, from, to] picks up p passengers at from and drops them at to. Can all trips be served?",
 "problem": [
  "A car drives east only, with <code>capacity</code> seats. Each trip [p, from, to] picks up p passengers at <code>from</code> and drops them at <code>to</code>. Can all trips be served?",
  "Like a bus conductor's tally: add passengers at each pickup stop, subtract at each drop-off, and make sure the tally never exceeds the seats."
 ],
 "constraints": [
  "1 ≤ trips ≤ 1000; 0 ≤ from &lt; to ≤ 1000.",
  "Passengers leave at <code>to</code> before new ones board there."
 ],
 "example": "trips = [[2, 1, 5], [3, 3, 7]]\ncapacity = 4 → false\ncapacity = 5 → true",
 "exampleNote": "Between stops 3 and 5, 2 + 3 = 5 people are on board.",
 "approachCount": 3,
 "best": {
  "time": "O(q + L)",
  "space": "O(L)"
 },
 "prev": {
  "title": "Range Addition",
  "url": "/notes/dsa/prefix-sum/range-addition/"
 },
 "next": {
  "title": "Increment Submatrices by One",
  "url": "/notes/dsa/prefix-sum/increment-submatrices-by-one/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Fill each trip's stretch" time="O(q · L)" space="O(L)" >}}
<p><b>Idea.</b> add each trip's passengers to every location from from to to − 1, then check the maximum.</p>

<ol><li>load[from..&lt;to] += p for each trip.</li><li>All loads ≤ capacity?</li></ol>

```swift
func carPooling(_ trips: [[Int]], _ capacity: Int) -> Bool {
    var load = [Int](repeating: 0, count: 1001)
    for t in trips {
        for stop in t[1]..<t[2] { load[stop] += t[0] }
    }
    return load.allSatisfy { $0 <= capacity }
}
```

<p class="dsa-note">Up to 10⁶ steps: fine here, but it's the slow way.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort events and sweep" time="O(q log q)" space="O(q)" >}}
<p><b>Idea.</b> events (from, +p) and (to, −p), sorted by location with drop-offs first on ties; the running load must stay within capacity.</p>

<ol><li>Build and sort events.</li><li>Running load &gt; capacity → false.</li></ol>

```swift
func carPooling(_ trips: [[Int]], _ capacity: Int) -> Bool {
    let events = (trips.map { ($0[1], $0[0]) }
                  + trips.map { ($0[2], -$0[0]) })
        .sorted { $0 < $1 }  // same stop: drop-offs (−) first
    var load = 0
    for (_, change) in events {
        load += change
        if load > capacity { return false }
    }
    return true
}
```

<p class="dsa-note">Works when locations are huge.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Difference array over the stops" time="O(q + L)" space="O(L)" >}}
<p><b>Idea.</b> stops are 0…1000: +p at from, −p at to, then one running sum.</p>

<ol><li>diff[from] += p; diff[to] −= p.</li><li>Running load; &gt; capacity → false.</li></ol>

```swift
func carPooling(_ trips: [[Int]], _ capacity: Int) -> Bool {
    var diff = [Int](repeating: 0, count: 1001)
    for t in trips {
        diff[t[1]] += t[0]  // board
        diff[t[2]] -= t[0]  // leave
    }
    var load = 0
    for change in diff {
        load += change
        if load > capacity { return false }
    }
    return true
}
```

<p class="dsa-note">No sorting.</p><p class="dsa-why"><b>Why do drop-offs go first?</b> Passengers leave at <code>to</code> before others board there. In the difference array that's automatic: both changes land in the same slot and are summed together.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">trips = [[2, 1, 5], [3, 3, 7]], capacity = 4 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Stop</th><th>diff</th><th>Load</th><th>≤ 4?</th></tr></thead><tbody><tr><td>1</td><td>+2</td><td>2</td><td>yes</td></tr><tr class="hit"><td>3</td><td>+3</td><td>5</td><td>no → false ✓</td></tr></tbody></table></div>

<p class="dsa-note">With capacity 5 the load goes 2, 5, 3 (stop 5), 0 (stop 7): true.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Fill each stretch</td><td>O(q · L)</td><td>O(L)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sorted events</td><td>O(q log q)</td><td>O(q)</td><td>Large coordinates</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Difference array</td><td>O(q + L)</td><td>O(L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Intervals adding load on a line, "ever over capacity?" → difference array (small range) or sorted events (large).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Drop-off and pickup at the same stop · one trip over capacity · from = 0 or to = 1000.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/maximum-population-year/">#1854 Maximum Population Year</a> · <a href="/notes/dsa/intervals/meeting-rooms-ii/">#253 Meeting Rooms II</a> · #732 My Calendar III</p></div><div class="tk hue-green"><span class="num">In one line</span><p>diff[from] += p, diff[to] −= p; running load must stay ≤ capacity. O(q + L).</p></div></div>
