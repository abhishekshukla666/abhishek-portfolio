---
{
 "title": "Graphs III: Advanced",
 "layout": "dsa-chapter",
 "chapterNum": "25",
 "hue": "amber",
 "lead": "Two classic structural problems on graphs. An <b>Eulerian path</b> uses every edge exactly once; Hierholzer's algorithm finds it in linear time by adding nodes in post-order. A <b>bridge</b> is an edge whose removal disconnects the graph; Tarjan's low-link values find all of them in one DFS.",
 "subtopics": [
  {
   "name": "Eulerian paths",
   "id": "eulerian-paths",
   "count": 3
  },
  {
   "name": "Bridges and strongly connected components",
   "id": "bridges-and-strongly-connected-components",
   "count": 1
  }
 ],
 "count": 4,
 "description": "Two classic structural problems on graphs. An Eulerian path uses every edge exactly once; Hierholzer's algorithm finds it in linear time by adding nodes in",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Eulerian paths" id="eulerian-paths" ids="reconstruct-itinerary,cracking-the-safe,valid-arrangement-of-pairs" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>use every ticket, pair or combination exactly once in one chain.</p></div><div><span class="t-label">Core move</span><p>start at the node with out − in = 1 (or anywhere); follow unused edges and add a node only when it has none left; reverse.</p></div></div>

```swift {title="Template"}
var stack = [start], path: [Node] = []
while let top = stack.last {
    if let next = adj[top]?.popLast() {
        stack.append(next)       // use an edge
    } else {
        path.append(stack.removeLast())
    }
}
path.reverse()
```
{{< /pattern >}}

{{< pattern n="2" name="Bridges and strongly connected components" id="bridges-and-strongly-connected-components" ids="critical-connections-in-a-network" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>edges or nodes whose removal disconnects the graph; groups that can all reach each other.</p></div><div><span class="t-label">Core move</span><p>one DFS with discovery times and low-link values; compare low[child] with disc[parent].</p></div></div>

```swift {title="Template"}
func dfs(_ u: Int, _ parent: Int) {
    disc[u] = time; low[u] = time; time += 1
    for v in adj[u] where v != parent {
        if disc[v] == -1 {
            dfs(v, u)
            low[u] = min(low[u], low[v])
            if low[v] > disc[u] { bridges.append([u, v]) }
        } else {
            low[u] = min(low[u], disc[v])
        }
    }
}
```
{{< /pattern >}}
