---
{
 "title": "Sum of Distances in Tree",
 "lc": 834,
 "difficulty": "Hard",
 "tags": [
  "Tree DP",
  "Rerooting"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Tree DP",
 "weight": 5,
 "technique": "Reroot: moving to a child shifts size nodes closer",
 "description": "For a tree with n nodes, return for every node the sum of its distances to all other nodes.",
 "problem": [
  "For a tree with n nodes, return for every node the sum of its distances to all other nodes.",
  "Compute the answer for one root with subtree sizes. Moving the root from u to its child v makes the size[v] nodes in v's subtree one step closer and the other n − size[v] nodes one step farther. So ans[v] = ans[u] − size[v] + (n − size[v])."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 · 10⁴; edges form a tree."
 ],
 "example": "n = 6, edges = [[0,1], [0,2], [2,3], [2,4], [2,5]] → [8, 12, 6, 10, 10, 10]",
 "exampleNote": "From 2: 1 + 2 + 1 + 1 + 1 = 6.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Binary Tree Cameras",
  "url": "/notes/dsa/advanced-dp/binary-tree-cameras/"
 },
 "next": {
  "title": "Partition to K Equal Sum Subsets",
  "url": "/notes/dsa/advanced-dp/partition-to-k-equal-sum-subsets/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS from every node" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> for each source, BFS gives every distance; add them up.</p>

<ol><li>For each src: BFS, sum dist.</li><li>Collect the sums.</li></ol>

```swift
func sumOfDistancesInTree(_ n: Int, _ edges: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    return (0..<n).map { src in
        var dist = [Int](repeating: -1, count: n)
        var queue = [src], head = 0, total = 0
        dist[src] = 0
        while head < queue.count {
            let u = queue[head]; head += 1
            total += dist[u]
            for v in adj[u] where dist[v] == -1 {
                dist[v] = dist[u] + 1; queue.append(v)
            }
        }
        return total
    }
}
```

<p class="dsa-note">9 · 10⁸ steps at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two passes: subtree sizes, then reroot" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> pass 1 (from leaves up) gives subtree sizes and the root's answer = sum of depths. Pass 2 (from the root down) applies the shift formula to each child.</p>

<ol><li>BFS from 0: parent, depth, and an order where parents come first.</li><li>Reverse order: size[parent] += size[u].</li><li>ans[0] = Σ depth; in order: ans[u] = ans[parent] − size[u] + (n − size[u]).</li></ol>

```swift
func sumOfDistancesInTree(_ n: Int, _ edges: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    var parent = [Int](repeating: -1, count: n)
    var depth = [Int](repeating: 0, count: n), order = [0], i = 0
    while i < order.count {             // BFS: parents first
        let u = order[i]; i += 1
        for v in adj[u] where v != parent[u] {
            parent[v] = u; depth[v] = depth[u] + 1; order.append(v)
        }
    }
    var size = [Int](repeating: 1, count: n)
    for u in order.reversed() where u != 0 { size[parent[u]] += size[u] }
    var ans = [Int](repeating: 0, count: n)
    ans[0] = depth.reduce(0, +)
    for u in order where u != 0 {       // move the root down
        ans[u] = ans[parent[u]] - size[u] + (n - size[u])
    }
    return ans
}
```

<p class="dsa-note">Iterative BFS order avoids deep recursion on a long chain.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 6, root 0 · sizes: 1 → 1, 2 → 4 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>Parent</th><th>Formula</th><th>ans</th></tr></thead><tbody><tr><td>0</td><td>—</td><td>depths 1+1+2+2+2</td><td>8</td></tr><tr><td>1</td><td>0</td><td>8 − 1 + 5</td><td>12</td></tr><tr><td>2</td><td>0</td><td>8 − 4 + 2</td><td>6</td></tr><tr class="hit"><td>3</td><td>2</td><td>6 − 1 + 5</td><td>10 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS from each node</td><td>O(n²)</td><td>O(n)</td><td>Small trees</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Reroot</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>The same quantity for every node as root</b> → compute it for one root, then derive each child's value from its parent's.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → [0] · a path graph is the deepest case for recursion · use sizes from the fixed root.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/minimum-height-trees/">#310 Minimum Height Trees</a> · #2581 Count Number of Possible Root Nodes · #2858 Minimum Edge Reversals So Every Node Is Reachable</p></div><div class="tk hue-green"><span class="num">In one line</span><p>size by post-order; ans[0] = Σ depth; ans[child] = ans[parent] − size[child] + n − size[child].</p></div></div>
