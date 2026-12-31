---
{
 "title": "Clone Graph",
 "lc": 133,
 "difficulty": "Medium",
 "tags": [
  "Graph DFS",
  "BFS",
  "Hash map"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Graph DFS",
 "weight": 8,
 "technique": "Map original node → copy; create before recursing",
 "description": "Given a node of a connected undirected graph, return a deep copy of the graph. Each Node has val and a list of neighbors.",
 "problem": [
  "Given a node of a connected undirected graph, return a deep copy of the graph. Each Node has val and a list of neighbors.",
  "The graph has cycles, so a naive recursive copy would loop forever. Keep a dictionary from each original node to its copy and register the copy <b>before</b> visiting neighbours; when a cycle leads back, the existing copy is reused."
 ],
 "constraints": [
  "0 ≤ nodes ≤ 100; values are unique 1 … 100; no repeated edges or self-loops."
 ],
 "example": "adjList = [[2, 4], [1, 3],\n           [2, 4], [1, 3]]\n→ the same structure, new nodes",
 "exampleNote": "Node 1 links to 2 and 4, and so on.",
 "approachCount": 2,
 "best": {
  "time": "O(V + E)",
  "space": "O(V)"
 },
 "prev": {
  "title": "Making A Large Island",
  "url": "/notes/dsa/graphs-i-traversal/making-a-large-island/"
 },
 "next": {
  "title": "All Paths From Source to Target",
  "url": "/notes/dsa/graphs-i-traversal/all-paths-from-source-to-target/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS with a copies map" time="O(V + E)" space="O(V)" >}}
<p><b>Idea.</b> clone(n): return the existing copy if there is one; otherwise create it, store it, then fill its neighbours by cloning each.</p>

<ol><li>copies[ObjectIdentifier(n)] hit → return it.</li><li>Create, store, then copy neighbours recursively.</li></ol>

```swift
func cloneGraph(_ node: Node?) -> Node? {
    var copies: [ObjectIdentifier: Node] = [:]
    func clone(_ n: Node) -> Node {
        if let c = copies[ObjectIdentifier(n)] { return c }
        let c = Node(n.val)
        copies[ObjectIdentifier(n)] = c  // register before recursing
        c.neighbors = n.neighbors.compactMap { $0 }.map(clone)
        return c
    }
    return node.map(clone)
}
```

<p class="dsa-note">Storing before recursing is what breaks cycles.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS with a copies map" time="O(V + E)" space="O(V)" >}}
<p><b>Idea.</b> copy the start node and queue it. For each popped node, create copies for unseen neighbours (queueing them) and link the copy to each neighbour's copy.</p>

<ol><li>copies[start] = Node(start.val); queue start.</li><li>Pop n; for each neighbour: create + queue if new; append its copy to copies[n].neighbors.</li></ol>

```swift
func cloneGraph(_ node: Node?) -> Node? {
    guard let start = node else { return nil }
    var copies = [ObjectIdentifier(start): Node(start.val)]
    var q = [start], head = 0
    while head < q.count {
        let n = q[head]; head += 1
        let copy = copies[ObjectIdentifier(n)]!
        for case let nb? in n.neighbors {
            let id = ObjectIdentifier(nb)
            if copies[id] == nil {  // first time we see nb
                copies[id] = Node(nb.val); q.append(nb)
            }
            copy.neighbors.append(copies[id]!)
        }
    }
    return copies[ObjectIdentifier(start)]
}
```

<p class="dsa-note">No recursion; same map trick.</p><p class="dsa-why"><b>Swift note:</b> <code>ObjectIdentifier</code> keys a dictionary by object identity, so the solution doesn't depend on values being unique. Here values are unique, so <code>[Int: Node]</code> would also work.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>New copies</th><th>Links added to its copy</th></tr></thead><tbody><tr><td>1</td><td>2, 4</td><td>2′, 4′</td></tr><tr><td>2</td><td>3</td><td>1′, 3′</td></tr><tr><td>4</td><td></td><td>1′, 3′</td></tr><tr class="hit"><td>3</td><td></td><td>2′, 4′ ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS + map</td><td>O(V + E)</td><td>O(V)</td><td>Shortest code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS + map</td><td>O(V + E)</td><td>O(V)</td><td>No recursion</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Deep-copy anything with <b>cycles or shared nodes</b> → old → new map, created before following edges.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>nil input → nil · single node with no neighbours · two nodes pointing at each other.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/copy-list-with-random-pointer/">#138 Copy List with Random Pointer</a> · #1490 Clone N-ary Tree · #1485 Clone Binary Tree With Random Pointer</p></div><div class="tk hue-green"><span class="num">In one line</span><p>map[old] = new before visiting neighbours; reuse map hits.</p></div></div>
