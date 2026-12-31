---
{
 "title": "Minimum Number of Refueling Stops",
 "lc": 871,
 "difficulty": "Hard",
 "tags": [
  "Greedy",
  "Heap",
  "DP"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Hard greedy",
 "weight": 15,
 "technique": "Refuel late: from the biggest station already passed",
 "description": "A car starts with startFuel and drives to target; one litre per mile. Stations [position, fuel] are sorted by position. Return the fewest stops, or −1.",
 "problem": [
  "A car starts with <code>startFuel</code> and drives to <code>target</code>; one litre per mile. Stations <code>[position, fuel]</code> are sorted by position. Return the fewest stops, or −1.",
  "You don't need to decide at a station whether to stop. Drive as far as the fuel allows, remembering every station passed. When you can't reach further, pretend you stopped at the passed station with the most fuel. Each such choice adds the most range for one stop."
 ],
 "constraints": [
  "1 ≤ target, startFuel ≤ 10⁹; 0 ≤ stations.length ≤ 500.",
  "Positions increase and are below target. Uses <code>Heap&lt;T&gt;</code> from chapter 19."
 ],
 "example": "target = 100, startFuel = 10\nstations = [[10,60], [20,30], [30,30], [60,40]] → 2",
 "exampleNote": "Stop at 10 (reach 70), then at 60 (reach 110).",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Candy",
  "url": "/notes/dsa/greedy/candy/"
 },
 "next": {
  "title": "Set Intersection Size At Least Two",
  "url": "/notes/dsa/greedy/set-intersection-size-at-least-two/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DP: farthest reach with k stops" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> far[k] = farthest distance reachable using k stops among the stations seen so far. Station i can extend any k whose reach gets there.</p>

<ol><li>far[0] = startFuel.</li><li>For each station, for k from i down to 0: if far[k] ≥ position, far[k + 1] = max(far[k + 1], far[k] + fuel).</li><li>Answer: smallest k with far[k] ≥ target.</li></ol>

```swift
func minRefuelStops(_ target: Int, _ startFuel: Int,
                    _ stations: [[Int]]) -> Int {
    var far = [Int](repeating: 0, count: stations.count + 1)
    far[0] = startFuel              // far[k]: reach with k stops
    for (i, st) in stations.enumerated() {
        for k in stride(from: i, through: 0, by: -1)
        where far[k] >= st[0] {
            far[k + 1] = max(far[k + 1], far[k] + st[1])
        }
    }
    return far.firstIndex { $0 >= target } ?? -1
}
```

<p class="dsa-note">k goes downwards so a station is used once (0/1 knapsack shape).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Max-heap of stations passed" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> push the fuel of every station within reach. When the target is still out of reach, take the largest fuel from the heap: that is the stop. An empty heap means stuck.</p>

<ol><li>reach = startFuel.</li><li>While reach &lt; target: push all stations with position ≤ reach.</li><li>Pop the largest (none → −1); reach += it; stops += 1.</li></ol>

```swift
func minRefuelStops(_ target: Int, _ startFuel: Int,
                    _ stations: [[Int]]) -> Int {
    var h = Heap<Int> { $0 > $1 }   // fuel of passed stations
    var reach = startFuel, stops = 0, i = 0
    while reach < target {
        while i < stations.count && stations[i][0] <= reach {
            h.push(stations[i][1]); i += 1
        }
        guard let fuel = h.pop() else { return -1 }  // stuck
        reach += fuel
        stops += 1
    }
    return stops
}
```

<p class="dsa-note">Order of stops doesn't matter, only which ones; the car could have stopped there.</p><p class="dsa-why"><b>Why the largest?</b> Any set of k stops that works can swap a smaller passed station for the largest one and still reach at least as far.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">target 100, start 10, stations (10,60) (20,30) (30,30) (60,40) · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>reach</th><th>Pushed</th><th>Pop</th><th>stops</th></tr></thead><tbody><tr><td>10</td><td>60</td><td>60</td><td>1 → reach 70</td></tr><tr><td>70</td><td>30, 30, 40</td><td>40</td><td>2 → reach 110</td></tr><tr class="hit"><td>110 ≥ 100</td><td>—</td><td>—</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DP over stops</td><td>O(n²)</td><td>O(n)</td><td>Few stations</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Max-heap</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fewest <b>refills</b> along a line → keep options passed in a max-heap and only spend one when forced.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>startFuel ≥ target → 0 · no stations and too little fuel → −1 · reaching a station with exactly 0 fuel still counts.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/furthest-building-you-can-reach/">#1642 Furthest Building You Can Reach</a> · #630 Course Schedule III · <a href="/notes/dsa/heaps-and-priority-queues/ipo/">#502 IPO</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Push fuel of stations within reach; while short of target, pop the largest (empty → −1) and count a stop.</p></div></div>
