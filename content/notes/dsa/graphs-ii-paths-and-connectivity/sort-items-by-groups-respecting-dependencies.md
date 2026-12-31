---
{
 "title": "Sort Items by Groups Respecting Dependencies",
 "lc": 1203,
 "difficulty": "Hard",
 "tags": [
  "Two-level topological sort"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Topological sort",
 "weight": 8,
 "technique": "Sort the groups, sort the items, then lay items out group by group",
 "description": "n items each belong to one of m groups or none (−1). beforeItems[i] lists items that must come before i. Return an order where items of the same group are ",
 "problem": [
  "n items each belong to one of m groups or none (−1). beforeItems[i] lists items that must come before i. Return an order where items of the same group are next to each other and all dependencies hold, or [] if impossible.",
  "Give every ungrouped item a group of its own. A dependency inside a group orders items; a dependency across groups also orders the groups. Topologically sort both graphs, then output the groups in order with each group's items in item order."
 ],
 "constraints": [
  "1 ≤ m ≤ n ≤ 3 · 10⁴; beforeItems[i] has no duplicates."
 ],
 "example": "n = 8, m = 2\ngroup = [-1,-1,1,0,0,1,0,-1]\nbefore = [[],[6],[5],[6],[3,6],[],[],[]]\n→ [6,3,4,5,2,0,7,1] (one valid answer)",
 "exampleNote": "Group 0 = {3, 4, 6} stays together, so does group 1 = {2, 5}.",
 "approachCount": 1,
 "best": {
  "time": "O(n + m + E)",
  "space": "O(n + m + E)"
 },
 "prev": {
  "title": "Alien Dictionary",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/alien-dictionary/"
 },
 "next": {
  "title": "Number of Provinces",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/number-of-provinces/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Optimal" hue="green" title="Topologically sort groups and items" time="O(n + m + E)" space="O(n + m + E)" >}}
<p><b>Idea.</b> every edge b → i goes into the item graph; if b and i are in different groups it also adds group[b] → group[i]. Sorting items once gives a valid order inside each group; bucketing them by group in that order and following the group order puts the blocks together.</p>

<ol><li>group −1 → a fresh group id.</li><li>Item edges always; group edges when groups differ.</li><li>topo(items), topo(groups); either fails → [].</li><li>Bucket items by group in item order; concatenate in group order.</li></ol>

```swift
func sortItems(_ n: Int, _ m: Int, _ group: [Int],
               _ beforeItems: [[Int]]) -> [Int] {
    var group = group, m = m
    for i in 0..<n where group[i] == -1 { group[i] = m; m += 1 }
    var itemAdj = [[Int]](repeating: [], count: n)
    var itemIn = [Int](repeating: 0, count: n)
    var groupAdj = [[Int]](repeating: [], count: m)
    var groupIn = [Int](repeating: 0, count: m)
    for i in 0..<n {
        for b in beforeItems[i] {
            itemAdj[b].append(i); itemIn[i] += 1
            if group[b] != group[i] {  // also orders the groups
                groupAdj[group[b]].append(group[i])
                groupIn[group[i]] += 1
            }
        }
    }
    guard let items = topo(itemAdj, itemIn),
          let groups = topo(groupAdj, groupIn) else { return [] }
    var byGroup = [[Int]](repeating: [], count: m)
    for i in items { byGroup[group[i]].append(i) }  // keeps order
    return groups.flatMap { byGroup[$0] }
}

func topo(_ adj: [[Int]], _ indeg: [Int]) -> [Int]? {  // Kahn
    var indeg = indeg, q = adj.indices.filter { indeg[$0] == 0 }
    var head = 0
    while head < q.count {
        let u = q[head]; head += 1
        for v in adj[u] {
            indeg[v] -= 1
            if indeg[v] == 0 { q.append(v) }
        }
    }
    return q.count == adj.count ? q : nil  // nil → a cycle
}
```

<p class="dsa-note">One Kahn helper serves both graphs.</p><p class="dsa-why"><b>Why not one graph?</b> A single topological order of the items respects every dependency but can interleave two groups. Sorting the groups separately is what keeps each group contiguous.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 1 (items 0, 1, 7 get groups 2, 3, 4)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Graph</th><th>Edges</th><th>Topological order</th></tr></thead><tbody><tr><td>items</td><td class=mono>6 → 1, 5 → 2, 6 → 3, 3 → 4, 6 → 4</td><td class=mono>0 5 6 7 2 1 3 4</td></tr><tr><td>groups</td><td class=mono>0 → 3 (6 → 1)</td><td class=mono>0 1 2 4 3</td></tr><tr class="hit"><td>output</td><td class=mono>group 0: 6 3 4 · 1: 5 2 · 2: 0 · 4: 7 · 3: 1</td><td class=mono>6 3 4 5 2 0 7 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two-level topo sort</td><td>O(n + m + E)</td><td>O(n + m + E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Order with dependencies <b>and</b> grouping/contiguity constraints → topological sort at two levels (groups, then items).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All items ungrouped · a cycle among groups but not items · empty dependency lists.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-ii/">#210 Course Schedule II</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/alien-dictionary/">#269 Alien Dictionary</a> · #2392 Build a Matrix With Conditions</p></div><div class="tk hue-green"><span class="num">In one line</span><p>fresh group per −1; item edges + cross-group edges; topo both; bucket items by group, emit in group order.</p></div></div>
