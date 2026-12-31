---
{
 "title": "Graph Valid Tree",
 "lc": 261,
 "difficulty": "Medium",
 "tags": [
  "Union-find",
  "DFS",
  "Premium"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Union find",
 "weight": 11,
 "technique": "A tree has n − 1 edges and no cycle",
 "description": "Given n nodes and an undirected edge list, return true if the edges form a valid tree.",
 "problem": [
  "Given n nodes and an undirected edge list, return true if the edges form a valid tree.",
  "A tree on n nodes has exactly n − 1 edges and is connected; with that edge count, connected and acyclic are equivalent. So check the count, then either connectivity (DFS) or that no edge closes a cycle (union-find)."
 ],
 "constraints": [
  "1 ≤ n ≤ 2000; up to 5000 edges; no self-loops or repeats.",
  "LeetCode Premium problem."
 ],
 "example": "n = 5, [[0,1],[0,2],[0,3],[1,4]] → true\nn = 5, [[0,1],[1,2],[2,3],[1,3],[1,4]]\n→ false",
 "exampleNote": "The second has 5 edges and the cycle 1 – 2 – 3.",
 "approachCount": 2,
 "best": {
  "time": "O(E α(V))",
  "space": "O(V)"
 },
 "prev": {
  "title": "Number of Connected Components in an Undirected Graph",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/number-of-connected-components-in-an-undirected-graph/"
 },
 "next": {
  "title": "Redundant Connection",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/redundant-connection/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Edge count + DFS connectivity" time="O(V + E)" space="O(V + E)" >}}
<p><b>Idea.</b> with exactly n − 1 edges, the graph is a tree iff it's connected: DFS from 0 must reach every node.</p>

<ol><li>edges.count != n − 1 → false.</li><li>DFS from 0; count visited.</li><li>visited == n.</li></ol>

```swift
func validTree(_ n: Int, _ edges: [[Int]]) -> Bool {
    guard edges.count == n - 1 else { return false }
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    var seen: Set = [0], stack = [0]
    while let u = stack.popLast() {
        for v in adj[u] where seen.insert(v).inserted { stack.append(v) }
    }
    return seen.count == n
}
```

<p class="dsa-note">The count check rules out cycles for us.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Edge count + union-find cycle check" time="O(E α(V))" space="O(V)" >}}
<p><b>Idea.</b> with n − 1 edges, it's a tree iff no edge joins two nodes that are already connected.</p>

<ol><li>edges.count != n − 1 → false.</li><li>union each edge; a failed union = cycle → false.</li><li>Otherwise true.</li></ol>

```swift
func validTree(_ n: Int, _ edges: [[Int]]) -> Bool {
    guard edges.count == n - 1 else { return false }
    var dsu = DSU(n)
    return edges.allSatisfy { dsu.union($0[0], $0[1]) }  // no cycle
}
```

<p class="dsa-note">n − 1 edges and no cycle forces connectivity.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the second example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Check</th><th>Result</th></tr></thead><tbody><tr class="hit"><td>edges = 5, n − 1 = 4</td><td>false right away ✓</td></tr><tr><td>(if counted: (1, 3) after 1–2–3)</td><td>already joined → cycle</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count + DFS</td><td>O(V + E)</td><td>O(V + E)</td><td>Connectivity view</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Count + union-find</td><td>O(E α)</td><td>O(V)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Is it a tree?" → <b>n − 1 edges</b> plus connected (DFS) or acyclic (union-find).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 with no edges → true · n − 1 edges but disconnected · extra edge.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/redundant-connection/">#684 Redundant Connection</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/number-of-connected-components-in-an-undirected-graph/">#323 Number of Connected Components</a> · #1361 Validate Binary Tree Nodes</p></div><div class="tk hue-green"><span class="num">In one line</span><p>edges == n − 1 && every union succeeds.</p></div></div>
