---
{
 "title": "Minimum Weighted Subgraph With the Required Paths",
 "lc": 2203,
 "difficulty": "Hard",
 "tags": [
  "Dijkstra ×3",
  "Reverse graph"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 28,
 "technique": "The two paths merge at some node x and share x → dest",
 "description": "In a weighted directed graph, choose edges of minimum total weight so that both src1 and src2 can reach dest. Return that weight, or −1.",
 "problem": [
  "In a weighted directed graph, choose edges of minimum total weight so that both src1 and src2 can reach dest. Return that weight, or −1.",
  "In the best subgraph, the paths from src1 and src2 meet at some node x and then share one path to dest. So the cost is d(src1, x) + d(src2, x) + d(x, dest). Compute the first two with Dijkstra, and d(x, dest) for every x with one Dijkstra from dest on the reversed graph."
 ],
 "constraints": [
  "3 ≤ n ≤ 10⁵; up to 10⁵ edges; weights ≤ 10⁵."
 ],
 "example": "n = 6, src1 = 0, src2 = 1, dest = 5\nedges = [[0,2,2],[0,5,6],[1,0,3],\n [1,4,5],[2,1,1],[2,3,3],[2,3,4],\n [3,4,2],[4,5,1]] → 9",
 "exampleNote": "Meet at x = 2? No: best is 0 → 2 → 3 → 4 → 5 with 1 → 4 (sum 9).",
 "approachCount": 2,
 "best": {
  "time": "O(E log n)",
  "space": "O(n + E)"
 },
 "prev": {
  "title": "Swim in Rising Water",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/swim-in-rising-water/"
 },
 "next": {
  "title": "Minimum Obstacle Removal to Reach Corner",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-obstacle-removal-to-reach-corner/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dijkstra from every meeting node" time="O(n · E log n)" space="O(n + E)" >}}
<p><b>Idea.</b> try each x: d(src1, x) and d(src2, x) from two Dijkstras, plus a fresh Dijkstra from x for d(x, dest).</p>

<ol><li>a = dijkstra(src1), b = dijkstra(src2).</li><li>For each x: c = dijkstra(x)[dest].</li><li>Minimise a[x] + b[x] + c.</li></ol>

```swift
func minimumWeight(_ n: Int, _ edges: [[Int]], _ src1: Int,
                   _ src2: Int, _ dest: Int) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n)
    for e in edges { adj[e[0]].append((e[1], e[2])) }
    let a = dijkstra(adj, src1), b = dijkstra(adj, src2)
    var best = Int.max
    for x in 0..<n where a[x] != .max && b[x] != .max {
        let c = dijkstra(adj, x)[dest]  // x → dest, recomputed
        if c != .max { best = min(best, a[x] + b[x] + c) }
    }
    return best == .max ? -1 : best
}
```

<p class="dsa-note">n Dijkstras is far too many at n = 10⁵.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Three Dijkstras (one on the reversed graph)" time="O(E log n)" space="O(n + E)" >}}
<p><b>Idea.</b> distances to dest from every node are distances from dest on the graph with every edge flipped. Then scan x once.</p>

<ol><li>radj[v].append((u, w)) for each u → v.</li><li>a, b from src1, src2; c = dijkstra(radj, dest).</li><li>min over x of a + b + c, skipping unreachable.</li></ol>

```swift
func minimumWeight(_ n: Int, _ edges: [[Int]], _ src1: Int,
                   _ src2: Int, _ dest: Int) -> Int {
    var adj = [[(Int, Int)]](repeating: [], count: n)
    var radj = adj  // every edge flipped
    for e in edges {
        adj[e[0]].append((e[1], e[2])); radj[e[1]].append((e[0], e[2]))
    }
    let a = dijkstra(adj, src1), b = dijkstra(adj, src2)
    let c = dijkstra(radj, dest)  // c[x] = x → dest
    var best = Int.max
    for x in 0..<n where a[x] != .max && b[x] != .max && c[x] != .max {
        best = min(best, a[x] + b[x] + c[x])  // paths meet at x
    }
    return best == .max ? -1 : best
}
```

<p class="dsa-note">Check .max before adding to avoid overflow.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>src1 → x</th><th>src2 → x</th><th>x → dest</th><th>Sum</th></tr></thead><tbody><tr><td>0</td><td>0</td><td>3</td><td>6</td><td>9</td></tr><tr><td>2</td><td>2</td><td>3</td><td>7</td><td>12</td></tr><tr><td>4</td><td>7</td><td>5</td><td>1</td><td>13</td></tr><tr class="hit"><td>5</td><td>6</td><td>9</td><td>0</td><td>15 → best 9 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Dijkstra per meeting node</td><td>O(n · E log n)</td><td>O(n + E)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Three Dijkstras</td><td>O(E log n)</td><td>O(n + E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Several sources share a route to one target → paths <b>meet at some x</b>; distances to the target = Dijkstra on the <b>reversed graph</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>src1 or src2 can't reach dest → −1 · the meeting point is a source itself · parallel edges.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/network-delay-time/">#743 Network Delay Time</a> · <a href="/notes/dsa/advanced-dp/number-of-ways-to-arrive-at-destination/">#1976 Number of Ways to Arrive at Destination</a> · #2045 Second Minimum Time to Reach Destination</p></div><div class="tk hue-green"><span class="num">In one line</span><p>a = from src1, b = from src2, c = from dest on reversed; min a + b + c.</p></div></div>
