---
{
 "title": "Car Fleet",
 "lc": 853,
 "difficulty": "Medium",
 "tags": [
  "Sorting",
  "Stack",
  "Arrival times"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 27,
 "technique": "Sort by position, compare arrival times",
 "description": "Cars drive toward target at fixed speeds; a car can't pass the car ahead, so a faster car that catches up joins it as one fleet (at the slower speed). Retu",
 "problem": [
  "Cars drive toward target at fixed speeds; a car can't pass the car ahead, so a faster car that catches up joins it as one fleet (at the slower speed). Return how many fleets arrive.",
  "Go from the car nearest the target backwards. A car whose solo arrival time is ≤ the fleet ahead of it catches up and merges; a slower one starts a new fleet."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; positions distinct and &lt; target.",
  "Catching up exactly at the target still counts as one fleet."
 ],
 "example": "target 12\npos   [10, 8, 0, 5, 3]\nspeed [ 2, 4, 1, 1, 3]\n→ 3",
 "exampleNote": "Times: 1, 1, 12, 7, 3. Cars at 10 and 8 meet; 5 and 3 meet; 0 is alone.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n) for the sort"
 },
 "prev": {
  "title": "Buildings With an Ocean View",
  "url": "/notes/dsa/stacks/buildings-with-an-ocean-view/"
 },
 "next": {
  "title": "Remove K Digits",
  "url": "/notes/dsa/stacks/remove-k-digits/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort, then a stack of fleet times" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> process cars from closest to farthest. Push a car's arrival time only if it's later than the fleet ahead (top); otherwise it joins that fleet.</p>

<ol><li>Sort by position, descending.</li><li>t = (target − p) / s.</li><li>t ≤ top → merge (skip); else push.</li><li>Answer = stack.count.</li></ol>

```swift
func carFleet(_ target: Int, _ position: [Int],
              _ speed: [Int]) -> Int {
    let cars = zip(position, speed).sorted { $0.0 > $1.0 }
    var stack: [Double] = []  // arrival time of each fleet
    for (p, s) in cars {
        let t = Double(target - p) / Double(s)
        if let last = stack.last, t <= last { continue }  // joins
        stack.append(t)
    }
    return stack.count
}
```

<p class="dsa-note">Shows the fleets explicitly.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort, then track the slowest time ahead" time="O(n log n)" space="O(n) for the sort" >}}
<p><b>Idea.</b> only the top of that stack is ever read, so keep just the latest fleet's arrival time.</p>

<ol><li>Same order.</li><li>t &gt; slowest → new fleet; slowest = t.</li></ol>

```swift
func carFleet(_ target: Int, _ position: [Int],
              _ speed: [Int]) -> Int {
    let cars = zip(position, speed).sorted { $0.0 > $1.0 }
    var fleets = 0, slowest = 0.0  // latest arrival ahead
    for (p, s) in cars {
        let t = Double(target - p) / Double(s)
        if t > slowest { fleets += 1; slowest = t }
    }
    return fleets
}
```

<p class="dsa-note">The sort dominates either way.</p><p class="dsa-why"><b>Exact compare:</b> to avoid floating point, compare (target − p₁) · s₂ with (target − p₂) · s₁ instead of dividing.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Car (pos)</th><th>Time</th><th>Action</th><th>Fleets</th></tr></thead><tbody><tr><td>10</td><td>1</td><td>new</td><td>1</td></tr><tr><td>8</td><td>1</td><td>≤ 1 → joins</td><td>1</td></tr><tr><td>5</td><td>7</td><td>new</td><td>1 7</td></tr><tr><td>3</td><td>3</td><td>≤ 7 → joins</td><td>1 7</td></tr><tr class="hit"><td>0</td><td>12</td><td>new</td><td>1 7 12 → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Stack of times</td><td>O(n log n)</td><td>O(n)</td><td>Visual</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Slowest time</td><td>O(n log n)</td><td>O(n) sort</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Things that merge when the one behind is faster → <b>sort by position</b> and compare <b>arrival times</b> from the front.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One car · all merge · equal arrival times · catching up exactly at target.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1776 Car Fleet II · #2211 Count Collisions on a Road</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort by position desc; t = (target − p) / s; new fleet when t &gt; slowest.</p></div></div>
