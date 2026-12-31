---
{
 "title": "Reconstruct Itinerary",
 "lc": 332,
 "difficulty": "Hard",
 "tags": [
  "Eulerian path",
  "Hierholzer",
  "DFS"
 ],
 "chapter": "Graphs III: Advanced",
 "chapterNum": "25",
 "chapterSlug": "graphs-iii-advanced",
 "hue": "amber",
 "subtopic": "Eulerian paths",
 "weight": 1,
 "technique": "Hierholzer: finish cities in post-order",
 "description": "Use every ticket [from, to] exactly once, starting from \"JFK\". Of all valid itineraries, return the lexicographically smallest.",
 "problem": [
  "Use every ticket <code>[from, to]</code> exactly once, starting from \"JFK\". Of all valid itineraries, return the lexicographically smallest.",
  "Using every edge once is an Eulerian path. Hierholzer's algorithm walks unused edges and adds a city to the route only when it has no unused tickets left. The finished route, read backwards, uses every edge. Trying the smallest destination first makes it the smallest route."
 ],
 "constraints": [
  "1 ≤ tickets.length ≤ 300; city codes are three capital letters.",
  "At least one valid itinerary exists."
 ],
 "example": "[[MUC,LHR], [JFK,MUC], [SFO,SJC], [LHR,SFO]]\n→ [JFK, MUC, LHR, SFO, SJC]\n[[JFK,SFO], [JFK,ATL], [SFO,ATL], [ATL,JFK], [ATL,SFO]]\n→ [JFK, ATL, JFK, SFO, ATL, SFO]",
 "exampleNote": "Second: JFK → SFO first would be smaller but leaves tickets unused, so ATL comes first.",
 "approachCount": 2,
 "best": {
  "time": "O(E log E)",
  "space": "O(E)"
 },
 "prev": null,
 "next": {
  "title": "Cracking the Safe",
  "url": "/notes/dsa/graphs-iii-advanced/cracking-the-safe/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking in alphabetical order" time="exponential in the worst case" space="O(E)" >}}
<p><b>Idea.</b> from each city, try destinations from smallest; the first route that uses every ticket is the answer. Undo a choice when it gets stuck.</p>

<ol><li>Sort each city's destinations.</li><li>dfs(city): route full → true.</li><li>For each unused ticket in order: use it, recurse, undo on failure.</li></ol>

```swift
func findItinerary(_ tickets: [[String]]) -> [String] {
    var adj: [String: [String]] = [:]
    for t in tickets { adj[t[0], default: []].append(t[1]) }
    for k in adj.keys { adj[k]!.sort() }
    var used = adj.mapValues {
        [Bool](repeating: false, count: $0.count)
    }
    var route = ["JFK"]
    func dfs(_ at: String) -> Bool {
        if route.count == tickets.count + 1 { return true }
        guard let next = adj[at] else { return false }
        for i in next.indices where !used[at]![i] {
            used[at]![i] = true; route.append(next[i])
            if dfs(next[i]) { return true }
            used[at]![i] = false; route.removeLast()  // undo
        }
        return false
    }
    _ = dfs("JFK")
    return route
}
```

<p class="dsa-note">Dead ends can cause a lot of undoing.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Hierholzer with a stack" time="O(E log E)" space="O(E)" >}}
<p><b>Idea.</b> follow the smallest unused ticket from the city on top of the stack. When a city has none left, pop it onto the route. The route comes out reversed.</p>

<ol><li>Sort destinations descending so <code>popLast()</code> gives the smallest.</li><li>Top has a ticket → push its destination.</li><li>Top has none → move it to the route.</li><li>Return the route reversed.</li></ol>

```swift
func findItinerary(_ tickets: [[String]]) -> [String] {
    var adj: [String: [String]] = [:]
    for t in tickets { adj[t[0], default: []].append(t[1]) }
    for k in adj.keys { adj[k]!.sort(by: >) }  // smallest last
    var stack = ["JFK"], route: [String] = []
    while let top = stack.last {
        if let next = adj[top]?.popLast() {
            stack.append(next)              // use a ticket
        } else {
            route.append(stack.removeLast())  // city finished
        }
    }
    return route.reversed()
}
```

<p class="dsa-note">A dead-end branch is finished first and so lands at the end of the route, where it belongs.</p><p class="dsa-why"><b>Why post-order?</b> A city is added only when all its tickets are used, so any detour taken from it has already been placed after it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">second example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Stack</th><th>Action</th><th>Route (reversed)</th></tr></thead><tbody><tr><td>JFK</td><td class=mono>ticket to ATL</td><td class=mono>—</td></tr><tr><td>JFK ATL</td><td class=mono>ticket to JFK</td><td class=mono>—</td></tr><tr><td>JFK ATL JFK</td><td class=mono>ticket to SFO</td><td class=mono>—</td></tr><tr><td>… SFO</td><td class=mono>ticket to ATL</td><td class=mono>—</td></tr><tr><td>… SFO ATL</td><td class=mono>ticket to SFO</td><td class=mono>—</td></tr><tr><td>… ATL SFO</td><td class=mono>none: pop × 6</td><td class=mono>SFO ATL SFO JFK ATL JFK</td></tr><tr class="hit"><td>reversed</td><td class=mono>—</td><td class=mono>JFK ATL JFK SFO ATL SFO ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking</td><td>exponential</td><td>O(E)</td><td>Few tickets</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Hierholzer</td><td>O(E log E)</td><td>O(E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Use <b>every edge exactly once</b> in one route → Eulerian path; Hierholzer, adding nodes in post-order.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicate tickets → keep both in the list · a city reached but never left · the smallest choice can be a dead end (Hierholzer handles it).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-iii-advanced/cracking-the-safe/">#753 Cracking the Safe</a> · <a href="/notes/dsa/graphs-iii-advanced/valid-arrangement-of-pairs/">#2097 Valid Arrangement of Pairs</a> · #207 Course Schedule</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort destinations descending; while stack: popLast a ticket and push, else pop onto route; reverse.</p></div></div>
