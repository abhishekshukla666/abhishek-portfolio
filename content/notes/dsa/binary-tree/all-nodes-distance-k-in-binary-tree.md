---
{
 "title": "All Nodes Distance K in Binary Tree",
 "lc": 863,
 "difficulty": "Medium",
 "tags": [
  "Graph BFS",
  "Parent map",
  "DFS"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Paths, views and LCA",
 "weight": 35,
 "technique": "Treat the tree as an undirected graph",
 "description": "Return the values of all nodes exactly k edges away from target.",
 "problem": [
  "Return the values of all nodes exactly k edges away from target.",
  "Distance can go up through parents as well as down. Add parent links and it's a plain BFS of k steps from target."
 ],
 "constraints": [
  "1 ≤ n ≤ 500; values distinct; 0 ≤ k ≤ 1000."
 ],
 "example": "[3,5,1,6,2,0,8,null,null,7,4]\ntarget = 5, k = 2\n→ [7, 4, 1]",
 "exampleNote": "1 is reached by going up to 3 and down again.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Lowest Common Ancestor of a Binary Tree",
  "url": "/notes/dsa/binary-tree/lowest-common-ancestor-of-a-binary-tree/"
 },
 "next": {
  "title": "Step-By-Step Directions From a Binary Tree Node to Another",
  "url": "/notes/dsa/binary-tree/step-by-step-directions-from-a-binary-tree-node-to-another/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Parent map + BFS from target" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> record each node's parent; BFS k levels from target over left, right and parent, never revisiting.</p>

<ol><li>Fill parent.</li><li>level = [target]; k rounds of neighbours not yet seen.</li><li>Return the last level's values.</li></ol>

```swift
func distanceK(_ root: TreeNode?, _ target: TreeNode?,
               _ k: Int) -> [Int] {
    var parent: [ObjectIdentifier: TreeNode] = [:]
    func link(_ n: TreeNode?) {
        guard let n = n else { return }
        for c in [n.left, n.right].compactMap({ $0 }) {
            parent[ObjectIdentifier(c)] = n; link(c)
        }
    }
    link(root)
    var level = [target!], seen: Set = [ObjectIdentifier(target!)]
    for _ in 0..<k {
        var next: [TreeNode] = []
        for n in level {
            let around = [n.left, n.right, parent[ObjectIdentifier(n)]]
            for m in around.compactMap({ $0 })
            where seen.insert(ObjectIdentifier(m)).inserted {
                next.append(m)
            }
        }
        level = next
    }
    return level.map { $0.val }
}
```

<p class="dsa-note">The standard way to reason about "distance" in a tree.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="DFS returning the distance to target" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> dfs(node) returns how far target is below node (−1 if not there). At target, collect nodes k below. At an ancestor at distance d, that ancestor itself is at d, and nodes in its other subtree at k − d − 1 below that child.</p>

<ol><li>collect(n, d) adds nodes d levels below n.</li><li>Target → collect(target, k); return 0.</li><li>Found on the left at l: l + 1 == k → add self; else collect(right, k − l − 2).</li></ol>

```swift
func distanceK(_ root: TreeNode?, _ target: TreeNode?,
               _ k: Int) -> [Int] {
    var result: [Int] = []
    func collect(_ n: TreeNode?, _ d: Int) {  // d levels below n
        guard let n = n, d >= 0 else { return }
        if d == 0 { result.append(n.val); return }
        collect(n.left, d - 1); collect(n.right, d - 1)
    }
    func dfs(_ n: TreeNode?) -> Int {  // edges to target, or -1
        guard let n = n else { return -1 }
        if n === target { collect(n, k); return 0 }
        for (here, other) in [(n.left, n.right), (n.right, n.left)] {
            let d = dfs(here)
            guard d >= 0 else { continue }
            if d + 1 == k { result.append(n.val) }
            else { collect(other, k - d - 2) }
            return d + 1
        }
        return -1
    }
    _ = dfs(root)
    return result
}
```

<p class="dsa-note">No parent map: distances come back up the recursion.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">target 5, k = 2 · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Round</th><th>Level</th></tr></thead><tbody><tr><td>0</td><td>5</td></tr><tr><td>1</td><td>6, 2, 3</td></tr><tr class="hit"><td>2</td><td>7, 4, 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Parent map + BFS</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Distance DFS</td><td>O(n)</td><td>O(h)</td><td>No extra map</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Distances that may go <b>up</b> the tree → add parent links and BFS.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 (target only) · k larger than the tree · target is the root.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#2385 Amount of Time for Binary Tree to Be Infected · <a href="/notes/dsa/binary-tree/lowest-common-ancestor-of-a-binary-tree/">#236 Lowest Common Ancestor</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>parent map; BFS k rounds from target over left, right, parent with a seen set.</p></div></div>
