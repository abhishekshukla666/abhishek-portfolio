---
{
 "title": "Course Schedule IV",
 "lc": 1462,
 "difficulty": "Medium",
 "tags": [
  "Transitive closure",
  "Floyd–Warshall",
  "Topological sort"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Topological sort",
 "weight": 4,
 "technique": "Precompute who is an (indirect) prerequisite of whom",
 "description": "prerequisites[i] = [a, b] means a must come before b. For each query [u, v], answer whether u is a prerequisite of v, directly or through a chain.",
 "problem": [
  "prerequisites[i] = [a, b] means a must come before b. For each query [u, v], answer whether u is a prerequisite of v, directly or through a chain.",
  "\"u reaches v in the DAG\". With many queries it pays to precompute the full reachability table (transitive closure): Floyd–Warshall in n³, or by passing ancestor sets down a topological order."
 ],
 "constraints": [
  "2 ≤ n ≤ 100; up to 10⁴ queries; the graph has no cycles."
 ],
 "example": "n = 3, prereqs [[1, 2], [1, 0], [2, 0]]\nqueries [[1, 0], [1, 2]] → [true, true]\nn = 2, [[1, 0]], [[0, 1], [1, 0]]\n→ [false, true]",
 "exampleNote": "1 → 2 → 0, so 1 is also a prerequisite of 0.",
 "approachCount": 3,
 "best": {
  "time": "O(n · E)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Find All Possible Recipes from Given Supplies",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/find-all-possible-recipes-from-given-supplies/"
 },
 "next": {
  "title": "Find Eventual Safe States",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/find-eventual-safe-states/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS for every query" time="O(Q · (V + E))" space="O(V + E)" >}}
<p><b>Idea.</b> for each query, search from u and see whether v is reached.</p>

<ol><li>Build u → v adjacency.</li><li>Per query: stack DFS from u.</li><li>Reached v → true.</li></ol>

```swift
func checkIfPrerequisite(_ n: Int, _ prerequisites: [[Int]],
                         _ queries: [[Int]]) -> [Bool] {
    var adj = [[Int]](repeating: [], count: n)
    for p in prerequisites { adj[p[0]].append(p[1]) }
    return queries.map { q in
        var seen: Set = [q[0]], stack = [q[0]]
        while let x = stack.popLast() {
            if x == q[1] { return true }
            for y in adj[x] where seen.insert(y).inserted { stack.append(y) }
        }
        return false
    }
}
```

<p class="dsa-note">Repeats work across queries.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Floyd–Warshall reachability" time="O(n³ + Q)" space="O(n²)" >}}
<p><b>Idea.</b> reach[i][j] becomes true if i reaches k and k reaches j, for every middle course k.</p>

<ol><li>reach[a][b] = true per edge.</li><li>For k, i (if reach[i][k]), j: reach[i][j] ||= reach[k][j].</li><li>Answer queries by lookup.</li></ol>

```swift
func checkIfPrerequisite(_ n: Int, _ prerequisites: [[Int]],
                         _ queries: [[Int]]) -> [Bool] {
    var reach = [[Bool]](repeating: [Bool](repeating: false, count: n),
                         count: n)
    for p in prerequisites { reach[p[0]][p[1]] = true }
    for k in 0..<n {
        for i in 0..<n where reach[i][k] {
            for j in 0..<n where reach[k][j] { reach[i][j] = true }
        }
    }
    return queries.map { reach[$0[0]][$0[1]] }
}
```

<p class="dsa-note">n ≤ 100 makes 10⁶ steps; queries are O(1).</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Ancestor sets along a topological order" time="O(n · E)" space="O(n²)" >}}
<p><b>Idea.</b> process courses in Kahn order; when an edge u → v is used, v inherits all of u's ancestors plus u itself.</p>

<ol><li>Kahn order.</li><li>On u → v: anc[v] ∪= anc[u] ∪ {u}.</li><li>Query: u ∈ anc[v].</li></ol>

```swift
func checkIfPrerequisite(_ n: Int, _ prerequisites: [[Int]],
                         _ queries: [[Int]]) -> [Bool] {
    var adj = [[Int]](repeating: [], count: n)
    var indeg = [Int](repeating: 0, count: n)
    for p in prerequisites { adj[p[0]].append(p[1]); indeg[p[1]] += 1 }
    var anc = [Set<Int>](repeating: [], count: n)
    var q = (0..<n).filter { indeg[$0] == 0 }, head = 0
    while head < q.count {
        let u = q[head]; head += 1
        for v in adj[u] {
            anc[v].formUnion(anc[u]); anc[v].insert(u)  // inherit
            indeg[v] -= 1
            if indeg[v] == 0 { q.append(v) }
        }
    }
    return queries.map { anc[$0[1]].contains($0[0]) }
}
```

<p class="dsa-note">Bitsets would make the unions fast for big n.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 3, [[1, 2], [1, 0], [2, 0]] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>Edge</th><th>anc after</th></tr></thead><tbody><tr><td>1</td><td>1 → 2, 1 → 0</td><td>anc[2] = {1}, anc[0] = {1}</td></tr><tr><td>2</td><td>2 → 0</td><td>anc[0] = {1, 2}</td></tr><tr class="hit"><td>queries</td><td>1 ∈ anc[0]? 1 ∈ anc[2]?</td><td>true, true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS per query</td><td>O(Q · (V + E))</td><td>O(V + E)</td><td>Few queries</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Floyd–Warshall</td><td>O(n³)</td><td>O(n²)</td><td>Default for n ≤ 100</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Ancestor sets</td><td>O(n · E)</td><td>O(n²)</td><td>Sparse DAGs</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Many "does u reach v?" queries on a small graph → precompute the <b>transitive closure</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No prerequisites → all false · long chains · repeated queries.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-ii/">#210 Course Schedule II</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/evaluate-division/">#399 Evaluate Division</a> · #1617 Count Subtrees With Max Distance Between Cities</p></div><div class="tk hue-green"><span class="num">In one line</span><p>reach[i][j] |= reach[i][k] && reach[k][j]; or pass ancestor sets in topo order.</p></div></div>
