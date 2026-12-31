---
{
 "title": "Number of Ways to Arrive at Destination",
 "lc": 1976,
 "difficulty": "Medium",
 "tags": [
  "Dijkstra",
  "DP on shortest paths"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Tree DP",
 "weight": 3,
 "technique": "Count paths while running Dijkstra",
 "description": "n intersections with undirected weighted roads. Return how many different shortest paths lead from 0 to n − 1, modulo 10⁹ + 7.",
 "problem": [
  "n intersections with undirected weighted roads. Return how many different shortest paths lead from 0 to n − 1, modulo 10⁹ + 7.",
  "Shortest-path edges (where dist[u] + w == dist[v]) form a DAG ordered by distance. The number of shortest ways to v is the sum over those incoming edges. Dijkstra settles nodes in exactly that order, so the counts can be added as it runs."
 ],
 "constraints": [
  "1 ≤ n ≤ 200; 1 ≤ time ≤ 10⁹; connected. Uses <code>Heap&lt;T&gt;</code> from chapter 19."
 ],
 "example": "n = 7, roads = [[0,6,7], [0,1,2], [1,2,3], [1,3,3], [6,3,3], [3,5,1], [6,5,1], [2,5,1], [0,4,5], [4,6,2]]\n→ 4",
 "exampleNote": "Four routes of length 7 reach 6.",
 "approachCount": 2,
 "best": {
  "time": "O(E log V)",
  "space": "O(V + E)"
 },
 "prev": {
  "title": "Unique Binary Search Trees II",
  "url": "/notes/dsa/advanced-dp/unique-binary-search-trees-ii/"
 },
 "next": {
  "title": "Binary Tree Cameras",
  "url": "/notes/dsa/advanced-dp/binary-tree-cameras/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dense Dijkstra, then DP in distance order" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> first find all shortest distances with the O(n²) array version of Dijkstra. Then visit nodes by distance and push each node's count along its shortest-path edges.</p>

<ol><li>Adjacency matrix; dist by repeated minimum selection.</li><li>ways[0] = 1.</li><li>Nodes sorted by dist: for edges with dist[u] + w == dist[v], ways[v] += ways[u].</li></ol>

```swift
func countPaths(_ n: Int, _ roads: [[Int]]) -> Int {
    let mod = 1_000_000_007
    let row = [Int](repeating: -1, count: n)
    var w = [[Int]](repeating: row, count: n)
    for r in roads { w[r[0]][r[1]] = r[2]; w[r[1]][r[0]] = r[2] }
    var dist = [Int](repeating: Int.max, count: n)
    var done = [Bool](repeating: false, count: n)
    dist[0] = 0
    for _ in 0..<n {                    // O(n^2) Dijkstra
        var u = -1
        for v in 0..<n where !done[v] && (u == -1 || dist[v] < dist[u]) {
            u = v
        }
        done[u] = true
        for v in 0..<n where w[u][v] >= 0 {
            dist[v] = min(dist[v], dist[u] + w[u][v])
        }
    }
    var ways = [Int](repeating: 0, count: n)
    ways[0] = 1
    for u in (0..<n).sorted(by: { dist[$0] < dist[$1] }) {
        for v in 0..<n where w[u][v] >= 0 && dist[u] + w[u][v] == dist[v] {
            ways[v] = (ways[v] + ways[u]) % mod
        }
    }
    return ways[n - 1]
}
```

<p class="dsa-note">With n ≤ 200 the matrix version is perfectly fine.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Heap Dijkstra that counts as it goes" time="O(E log V)" space="O(V + E)" >}}
<p><b>Idea.</b> a strictly shorter route to v replaces its count; an equally short one adds to it. Each node's count is final when it is popped.</p>

<ol><li>dist[0] = 0, ways[0] = 1.</li><li>Pop (d, u); skip if stale.</li><li>d + w &lt; dist[v] → dist[v] = d + w, ways[v] = ways[u], push. Equal → ways[v] += ways[u].</li></ol>

```swift
func countPaths(_ n: Int, _ roads: [[Int]]) -> Int {
    let mod = 1_000_000_007
    var adj = [[(Int, Int)]](repeating: [], count: n)
    for r in roads {
        adj[r[0]].append((r[1], r[2])); adj[r[1]].append((r[0], r[2]))
    }
    var dist = [Int](repeating: Int.max, count: n)
    var ways = [Int](repeating: 0, count: n)
    dist[0] = 0; ways[0] = 1
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }   // (dist, node)
    h.push((0, 0))
    while let t = h.pop() {
        let (d, u) = t
        if d > dist[u] { continue }         // stale entry
        for (v, w) in adj[u] {
            if d + w < dist[v] {
                dist[v] = d + w; ways[v] = ways[u]
                h.push((d + w, v))
            } else if d + w == dist[v] {
                ways[v] = (ways[v] + ways[u]) % mod
            }
        }
    }
    return ways[n - 1]
}
```

<p class="dsa-note">Positive weights guarantee every predecessor is popped first.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>dist, ways</th><th>Relaxes</th></tr></thead><tbody><tr><td>0</td><td class=mono>0, 1</td><td class=mono>6 → 7 (1 way), 1 → 2, 4 → 5</td></tr><tr><td>1</td><td class=mono>2, 1</td><td class=mono>2 → 5, 3 → 5</td></tr><tr><td>2</td><td class=mono>5, 1</td><td class=mono>5 → 6 (1 way)</td></tr><tr><td>3</td><td class=mono>5, 1</td><td class=mono>5: tie → 2 ways</td></tr><tr><td>4</td><td class=mono>5, 1</td><td class=mono>6: tie → 2 ways</td></tr><tr><td>5</td><td class=mono>6, 2</td><td class=mono>6: tie → 2 + 2 = 4 ways</td></tr><tr class="hit"><td>6</td><td class=mono>7, 4</td><td class=mono>answer 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Dense Dijkstra + DP</td><td>O(n²)</td><td>O(n²)</td><td>Small dense graphs</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Counting Dijkstra</td><td>O(E log V)</td><td>O(V+E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Count</b> shortest paths (or best paths) → DP over the shortest-path DAG, in Dijkstra order.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 1 · large weights: distances need 64-bit Int · reset the count on a strictly better distance.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/network-delay-time/">#743 Network Delay Time</a> · #1786 Number of Restricted Paths From First to Last Node · #2045 Second Minimum Time to Reach Destination</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Dijkstra; shorter → copy ways[u]; equal → add ways[u]; answer ways[n − 1].</p></div></div>
