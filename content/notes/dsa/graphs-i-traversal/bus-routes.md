---
{
 "title": "Bus Routes",
 "lc": 815,
 "difficulty": "Hard",
 "tags": [
  "BFS",
  "Bipartite modelling"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 22,
 "technique": "Count buses, not stops: expand whole routes",
 "description": "routes[i] lists the stops bus i loops through. Starting at stop source, return the fewest buses you must take to reach target, or −1.",
 "problem": [
  "routes[i] lists the stops bus i loops through. Starting at stop source, return the fewest buses you must take to reach target, or −1.",
  "The cost is per bus, not per stop. BFS where one level = one more bus: from the current stops, board every not-yet-ridden route through them and reach all its stops. Each route is expanded only once."
 ],
 "constraints": [
  "1 ≤ routes ≤ 500; total stops listed ≤ 10⁵; stop ids &lt; 10⁶."
 ],
 "example": "routes = [[1, 2, 7], [3, 6, 7]]\nsource = 1, target = 6 → 2\n[[7,12],[4,5,15],[6],[15,19],[9,12,13]]\n15 → 12 → -1",
 "exampleNote": "First: bus 0 to stop 7, then bus 1 to stop 6.",
 "approachCount": 2,
 "best": {
  "time": "O(Σ route lengths)",
  "space": "O(Σ route lengths)"
 },
 "prev": {
  "title": "Word Ladder",
  "url": "/notes/dsa/graphs-i-traversal/word-ladder/"
 },
 "next": {
  "title": "Shortest Path in a Grid with Obstacles Elimination",
  "url": "/notes/dsa/graphs-i-traversal/shortest-path-in-a-grid-with-obstacles-elimination/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS over routes linked by shared stops" time="O(R² · S)" space="O(R · S)" >}}
<p><b>Idea.</b> routes are nodes; two routes are linked if they share a stop. Start from every route through source; the answer is the BFS depth of the first route containing target.</p>

<ol><li>Sets of stops per route.</li><li>Queue routes containing source at distance 1.</li><li>Pop i; contains target → dist; link to unseen j that intersects i.</li></ol>

```swift
func numBusesToDestination(_ routes: [[Int]], _ source: Int,
                           _ target: Int) -> Int {
    if source == target { return 0 }
    let stops = routes.map { Set($0) }
    var dist = [Int](repeating: 0, count: routes.count)
    var q: [Int] = [], head = 0
    for i in routes.indices where stops[i].contains(source) {
        q.append(i); dist[i] = 1
    }
    while head < q.count {
        let i = q[head]; head += 1
        if stops[i].contains(target) { return dist[i] }
        for j in routes.indices
        where dist[j] == 0 && !stops[i].isDisjoint(with: stops[j]) {
            dist[j] = dist[i] + 1; q.append(j)  // transfer
        }
    }
    return -1
}
```

<p class="dsa-note">Checking every pair of routes is the cost.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS over stops, each route ridden once" time="O(Σ route lengths)" space="O(Σ route lengths)" >}}
<p><b>Idea.</b> map stop → routes through it. Each BFS level boards every unridden route from the current stops and adds all their stops. Marking routes ridden means no route is scanned twice.</p>

<ol><li>routesAt[stop] from the input.</li><li>Level: buses += 1; for each stop, each unridden route: mark, scan its stops.</li><li>A scanned stop == target → buses.</li></ol>

```swift
func numBusesToDestination(_ routes: [[Int]], _ source: Int,
                           _ target: Int) -> Int {
    if source == target { return 0 }
    var routesAt: [Int: [Int]] = [:]  // stop → routes through it
    for (i, route) in routes.enumerated() {
        for s in route { routesAt[s, default: []].append(i) }
    }
    var rode = [Bool](repeating: false, count: routes.count)
    var seen: Set = [source], q = [source], head = 0, buses = 0
    while head < q.count {
        buses += 1  // board one more bus
        for _ in head..<q.count {
            let stop = q[head]; head += 1
            for i in routesAt[stop, default: []] where !rode[i] {
                rode[i] = true
                for s in routes[i] {
                    if s == target { return buses }
                    if seen.insert(s).inserted { q.append(s) }
                }
            }
        }
    }
    return -1
}
```

<p class="dsa-note">Linear in the input size.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">routes [[1, 2, 7], [3, 6, 7]], 1 → 6 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>buses</th><th>From stops</th><th>Routes boarded</th><th>New stops</th></tr></thead><tbody><tr><td>1</td><td>1</td><td>0</td><td>2, 7</td></tr><tr class="hit"><td>2</td><td>2, 7</td><td>1 (via 7)</td><td>3, then 6 = target → 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Route graph</td><td>O(R² · S)</td><td>O(R · S)</td><td>Few routes</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stops + ridden routes</td><td>O(Σ lengths)</td><td>O(Σ lengths)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Cost counts <b>groups</b> (buses, lines, colours) rather than single steps → BFS where one level expands a whole group, each group once.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>source == target → 0 · source on no route → −1 · target on the first bus.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/word-ladder/">#127 Word Ladder</a> · #1345 Jump Game IV · #2092 Find All People With Secret</p></div><div class="tk hue-green"><span class="num">In one line</span><p>stop → routes; level = bus; expand each unridden route's stops once.</p></div></div>
