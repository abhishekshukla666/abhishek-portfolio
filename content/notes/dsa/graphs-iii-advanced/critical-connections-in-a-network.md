---
{
 "title": "Critical Connections in a Network",
 "lc": 1192,
 "difficulty": "Hard",
 "tags": [
  "Bridges",
  "Tarjan",
  "DFS"
 ],
 "chapter": "Graphs III: Advanced",
 "chapterNum": "25",
 "chapterSlug": "graphs-iii-advanced",
 "hue": "amber",
 "subtopic": "Bridges and strongly connected components",
 "weight": 4,
 "technique": "Low-link: can the subtree climb above its parent?",
 "description": "n servers form a connected network of undirected connections. A connection is critical if removing it disconnects some servers. Return all critical connect",
 "problem": [
  "n servers form a connected network of undirected <code>connections</code>. A connection is critical if removing it disconnects some servers. Return all critical connections.",
  "These are bridges. In a DFS tree, edge (u, v) is a bridge exactly when nothing in v's subtree has a back edge to u or above. Number nodes in DFS order (disc) and compute low[v], the smallest disc reachable from v's subtree with one back edge. Bridge ⇔ low[v] &gt; disc[u]."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; n − 1 ≤ connections ≤ 10⁵; no repeated connections."
 ],
 "example": "n = 4, connections = [[0,1], [1,2], [2,0], [1,3]] → [[1,3]]\nn = 2, connections = [[0,1]] → [[0,1]]",
 "exampleNote": "0, 1, 2 form a cycle; only the edge to 3 has no alternative.",
 "approachCount": 2,
 "best": {
  "time": "O(V + E)",
  "space": "O(V + E)"
 },
 "prev": {
  "title": "Valid Arrangement of Pairs",
  "url": "/notes/dsa/graphs-iii-advanced/valid-arrangement-of-pairs/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Remove each edge, test connectivity" time="O(E · (V + E))" space="O(V + E)" >}}
<p><b>Idea.</b> an edge is critical if the graph without it is disconnected. Try each edge with a DFS.</p>

<ol><li>For each edge: build the graph without it.</li><li>DFS from 0; fewer than n reached → critical.</li></ol>

```swift
func criticalConnections(_ n: Int,
                         _ connections: [[Int]]) -> [[Int]] {
    var out: [[Int]] = []
    for skip in connections.indices {
        var adj = [[Int]](repeating: [], count: n)
        for (i, e) in connections.enumerated() where i != skip {
            adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
        }
        var seen = [Bool](repeating: false, count: n)
        var stack = [0], count = 1
        seen[0] = true
        while let u = stack.popLast() {
            for v in adj[u] where !seen[v] {
                seen[v] = true; count += 1; stack.append(v)
            }
        }
        if count < n { out.append(connections[skip]) }
    }
    return out
}
```

<p class="dsa-note">10¹⁰ work at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Tarjan's bridge algorithm" time="O(V + E)" space="O(V + E)" >}}
<p><b>Idea.</b> one DFS. low[u] starts at disc[u] and takes the minimum of children's low values and the disc of nodes reached by back edges. A child whose low is still greater than disc[u] can't get back without edge (u, v).</p>

<ol><li>disc = low = visit time.</li><li>Tree edge: dfs(v), low[u] = min(low[u], low[v]); low[v] &gt; disc[u] → bridge.</li><li>Back edge (not to the parent): low[u] = min(low[u], disc[v]).</li></ol>

```swift
func criticalConnections(_ n: Int,
                         _ connections: [[Int]]) -> [[Int]] {
    var adj = [[Int]](repeating: [], count: n)
    for e in connections {
        adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
    }
    var disc = [Int](repeating: -1, count: n), low = disc
    var time = 0, out: [[Int]] = []
    func dfs(_ u: Int, _ parent: Int) {
        disc[u] = time; low[u] = time; time += 1
        for v in adj[u] where v != parent {
            if disc[v] == -1 {          // tree edge
                dfs(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u] { out.append([u, v]) }
            } else {                    // back edge
                low[u] = min(low[u], disc[v])
            }
        }
    }
    dfs(0, -1)
    return out
}
```

<p class="dsa-note">Skipping the parent by vertex is safe because there are no parallel edges. For very deep graphs an iterative DFS avoids stack overflow.</p><p class="dsa-why"><b>Why &gt; and not ≥?</b> low[v] == disc[u] means v's subtree reaches u itself by another edge: a cycle through u, so (u, v) isn't needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">edges 0-1, 1-2, 2-0, 1-3 · DFS 0 → 1 → 2, then 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>disc</th><th>low</th><th>Edge check</th></tr></thead><tbody><tr><td>0</td><td>0</td><td>0</td><td>—</td></tr><tr><td>1</td><td>1</td><td>0</td><td>—</td></tr><tr><td>2</td><td>2</td><td>0 (back edge to 0)</td><td>low[2] = 0 ≤ disc[1]: not a bridge</td></tr><tr class="hit"><td>3</td><td>3</td><td>3</td><td>low[3] = 3 &gt; disc[1] = 1 → [1,3] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Remove and test</td><td>O(E·(V+E))</td><td>O(V+E)</td><td>Tiny graphs</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Tarjan low-link</td><td>O(V+E)</td><td>O(V+E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Edges (or nodes) whose removal <b>disconnects</b> the graph → bridges / articulation points with disc and low.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>A tree → every edge is a bridge · a single cycle → none · output order is free.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1568 Minimum Number of Days to Disconnect Island · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/number-of-provinces/">#547 Number of Provinces</a> · #2360 Longest Cycle in a Graph</p></div><div class="tk hue-green"><span class="num">In one line</span><p>disc = low = time; child: low[u] = min(low[u], low[v]), bridge if low[v] &gt; disc[u]; back edge: low[u] = min(low[u], disc[v]).</p></div></div>
