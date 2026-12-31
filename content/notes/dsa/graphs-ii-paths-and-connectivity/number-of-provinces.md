---
{
 "title": "Number of Provinces",
 "lc": 547,
 "difficulty": "Medium",
 "tags": [
  "Union-find",
  "DFS",
  "Connected components"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Union find",
 "weight": 9,
 "technique": "Count components; union-find counts merges",
 "description": "isConnected is an n × n adjacency matrix of cities. A province is a group of directly or indirectly connected cities. Return the number of provinces.",
 "problem": [
  "isConnected is an n × n adjacency matrix of cities. A province is a group of directly or indirectly connected cities. Return the number of provinces.",
  "Count connected components. DFS from each unvisited city works. Union-find does it by merging: start with n separate sets and lower the count every time two different sets join. This is also where the DSU struct reused below is defined."
 ],
 "constraints": [
  "1 ≤ n ≤ 200; isConnected[i][i] = 1; symmetric."
 ],
 "example": "[[1, 1, 0],\n [1, 1, 0],\n [0, 0, 1]] → 2\n[[1, 0, 0], [0, 1, 0], [0, 0, 1]] → 3",
 "exampleNote": "Cities 0 and 1 form one province, 2 another.",
 "approachCount": 2,
 "best": {
  "time": "O(n² α(n))",
  "space": "O(n)"
 },
 "prev": {
  "title": "Sort Items by Groups Respecting Dependencies",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/sort-items-by-groups-respecting-dependencies/"
 },
 "next": {
  "title": "Number of Connected Components in an Undirected Graph",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/number-of-connected-components-in-an-undirected-graph/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS over the matrix" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> each unvisited city starts a new province; mark everything reachable from it.</p>

<ol><li>For each unvisited city: count += 1; DFS.</li><li>DFS scans the city's row for connections.</li></ol>

```swift
func findCircleNum(_ isConnected: [[Int]]) -> Int {
    let n = isConnected.count
    var seen = [Bool](repeating: false, count: n), count = 0
    func dfs(_ u: Int) {
        seen[u] = true
        for v in 0..<n where isConnected[u][v] == 1 && !seen[v] { dfs(v) }
    }
    for u in 0..<n where !seen[u] {
        count += 1; dfs(u)
    }
    return count
}
```

<p class="dsa-note">The matrix makes every DFS step O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Union-find (the DSU used in this sub-topic)" time="O(n² α(n))" space="O(n)" >}}
<p><b>Idea.</b> union every connected pair; DSU.count drops by one on each real merge, so it ends at the number of provinces.</p>

<ol><li>DSU(n).</li><li>union(i, j) for every 1 above the diagonal.</li><li>Return count.</li></ol>

```swift
func findCircleNum(_ isConnected: [[Int]]) -> Int {
    let n = isConnected.count
    var dsu = DSU(n)
    for i in 0..<n {
        for j in i + 1..<n where isConnected[i][j] == 1 {
            dsu.union(i, j)
        }
    }
    return dsu.count
}

struct DSU {  // union-find with path halving + union by size
    private var parent: [Int], size: [Int]
    private(set) var count: Int  // number of separate sets
    init(_ n: Int) {
        parent = Array(0..<n)
        size = [Int](repeating: 1, count: n)
        count = n
    }
    mutating func find(_ x: Int) -> Int {
        var x = x
        while parent[x] != x {
            parent[x] = parent[parent[x]]  // halve the path
            x = parent[x]
        }
        return x
    }
    @discardableResult
    mutating func union(_ a: Int, _ b: Int) -> Bool {
        var a = find(a), b = find(b)
        if a == b { return false }  // already joined
        if size[a] < size[b] { (a, b) = (b, a) }
        parent[b] = a; size[a] += size[b]; count -= 1
        return true
    }
    mutating func setSize(_ x: Int) -> Int { size[find(x)] }
}
```

<p class="dsa-note">α is the inverse Ackermann function, effectively a small constant.</p><p class="dsa-why"><b>Two optimisations:</b> path halving points nodes at their grandparents during find, and union by size hangs the smaller tree under the larger. Together they make each operation nearly O(1). <code>i + 1..&lt;n</code> is safe even when i = n − 1 because an empty range is allowed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 1, 0], [1, 1, 0], [0, 0, 1]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pair</th><th>Union?</th><th>count</th></tr></thead><tbody><tr><td>start</td><td></td><td>3</td></tr><tr><td>(0, 1)</td><td>merge</td><td>2</td></tr><tr class="hit"><td>(0, 2), (1, 2)</td><td>not connected</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS</td><td>O(n²)</td><td>O(n)</td><td>Matrix input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Union-find</td><td>O(n² α)</td><td>O(n)</td><td>Default; reusable</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count groups / "are these connected?" with merges → <b>union-find</b>, count = sets remaining.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All isolated → n · all connected → 1 · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/number-of-connected-components-in-an-undirected-graph/">#323 Number of Connected Components</a> · <a href="/notes/dsa/graphs-i-traversal/number-of-islands/">#200 Number of Islands</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/accounts-merge/">#721 Accounts Merge</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>DSU(n); union connected pairs; answer dsu.count.</p></div></div>
