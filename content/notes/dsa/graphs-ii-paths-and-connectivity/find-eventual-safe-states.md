---
{
 "title": "Find Eventual Safe States",
 "lc": 802,
 "difficulty": "Medium",
 "tags": [
  "Cycle detection",
  "Reverse topological sort"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Topological sort",
 "weight": 5,
 "technique": "Safe = can't reach a cycle",
 "description": "A node is safe if every path from it ends at a terminal node (no outgoing edges). Return all safe nodes in ascending order.",
 "problem": [
  "A node is safe if every path from it ends at a terminal node (no outgoing edges). Return all safe nodes in ascending order.",
  "A node is unsafe exactly when it can reach a cycle. DFS with three states finds that directly. Or flip the edges and run Kahn from the terminal nodes: a node becomes safe once all of its outgoing edges lead to safe nodes."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; up to 4 · 10⁴ edges; self-loops possible."
 ],
 "example": "[[1, 2], [2, 3], [5], [0], [5], [], []]\n→ [2, 4, 5, 6]",
 "exampleNote": "0 → 1 → 3 → 0 is a cycle, so 0, 1, 3 are unsafe.",
 "approachCount": 2,
 "best": {
  "time": "O(V + E)",
  "space": "O(V + E)"
 },
 "prev": {
  "title": "Course Schedule IV",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-iv/"
 },
 "next": {
  "title": "Minimum Height Trees",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-height-trees/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS with three states" time="O(V + E)" space="O(V)" >}}
<p><b>Idea.</b> state 1 means "on the current path"; reaching such a node means a cycle, so everything on the path is unsafe. A node whose neighbours all finish as safe is safe (state 2). Unsafe nodes keep state 1.</p>

<ol><li>safe(u): state set → return state == 2.</li><li>Mark 1; any neighbour unsafe → false (stays 1).</li><li>All safe → mark 2.</li></ol>

```swift
func eventualSafeNodes(_ graph: [[Int]]) -> [Int] {
    var state = [Int](repeating: 0, count: graph.count)
    func safe(_ u: Int) -> Bool {
        if state[u] != 0 { return state[u] == 2 }
        state[u] = 1  // on the path (stays 1 if unsafe)
        for v in graph[u] where !safe(v) { return false }
        state[u] = 2
        return true
    }
    return graph.indices.filter(safe)
}
```

<p class="dsa-note">Leaving unsafe nodes at state 1 caches the bad answer too.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Kahn on the reversed graph" time="O(V + E)" space="O(V + E)" >}}
<p><b>Idea.</b> out[u] = how many edges leave u. Terminal nodes (out 0) are safe; for every safe v, each u pointing to v loses one unsafe-looking edge. When out[u] reaches 0, u is safe.</p>

<ol><li>rev[v].append(u) for each u → v; out[u] = graph[u].count.</li><li>Queue nodes with out 0.</li><li>Pop v → safe; out[u] −= 1 for u in rev[v]; 0 → queue.</li></ol>

```swift
func eventualSafeNodes(_ graph: [[Int]]) -> [Int] {
    let n = graph.count
    var rev = [[Int]](repeating: [], count: n)
    var out = graph.map(\.count)  // edges not yet known safe
    for u in 0..<n { for v in graph[u] { rev[v].append(u) } }
    var q = (0..<n).filter { out[$0] == 0 }, head = 0  // terminals
    var safe = [Bool](repeating: false, count: n)
    while head < q.count {
        let v = q[head]; head += 1
        safe[v] = true
        for u in rev[v] {
            out[u] -= 1
            if out[u] == 0 { q.append(u) }
        }
    }
    return (0..<n).filter { safe[$0] }
}
```

<p class="dsa-note">No recursion; cycle nodes never reach 0.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (safe)</th><th>Predecessors updated</th><th>Queue adds</th></tr></thead><tbody><tr><td>5, 6</td><td>2 (out 0), 4 (out 0)</td><td>2, 4</td></tr><tr><td>2</td><td>0 (out 1), 1 (out 1)</td><td></td></tr><tr><td>4</td><td></td><td></td></tr><tr class="hit"><td>end</td><td>0, 1, 3 never reach 0</td><td>safe = 2, 4, 5, 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Three-state DFS</td><td>O(V + E)</td><td>O(V)</td><td>Shortest code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Reverse Kahn</td><td>O(V + E)</td><td>O(V + E)</td><td>No recursion</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Nodes that can't reach a cycle" → three-state DFS, or <b>Kahn backwards from sinks</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Self-loop → unsafe · all terminals → all safe · node pointing into a cycle.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#207 Course Schedule · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-ii/">#210 Course Schedule II</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/find-all-possible-recipes-from-given-supplies/">#2115 Find All Possible Recipes</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>reverse edges; queue sinks; out[u] −= 1 per safe successor; out 0 → safe.</p></div></div>
