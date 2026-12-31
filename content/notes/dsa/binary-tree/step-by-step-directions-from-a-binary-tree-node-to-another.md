---
{
 "title": "Step-By-Step Directions From a Binary Tree Node to Another",
 "lc": 2096,
 "difficulty": "Medium",
 "tags": [
  "LCA",
  "Root paths"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Paths, views and LCA",
 "weight": 36,
 "technique": "Strip the common prefix of the two root paths",
 "description": "Nodes have unique values 1…n. Return the shortest path from startValue to destValue as a string of 'L' (go left), 'R' (go right) and 'U' (go to parent).",
 "problem": [
  "Nodes have unique values 1…n. Return the shortest path from startValue to destValue as a string of 'L' (go left), 'R' (go right) and 'U' (go to parent).",
  "Write both root-to-node paths as L/R strings. Their common prefix leads to the LCA. From start, go up once for each remaining step of its path, then follow the rest of dest's path."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; start ≠ dest."
 ],
 "example": "[5,1,2,3,null,6,4]\nstart 3, dest 6 → \"UURL\"\n[2,1], start 2, dest 1 → \"L\"",
 "exampleNote": "3 → 1 → 5 (UU), then 5 → 2 → 6 (RL).",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "All Nodes Distance K in Binary Tree",
  "url": "/notes/dsa/binary-tree/all-nodes-distance-k-in-binary-tree/"
 },
 "next": {
  "title": "Boundary of Binary Tree",
  "url": "/notes/dsa/binary-tree/boundary-of-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS over the tree as a graph" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> build an undirected graph whose edges are labelled L, R or U, BFS from start, then rebuild the moves from dest back.</p>

<ol><li>Edges: parent → child (L/R), child → parent (U).</li><li>BFS from start storing (previous, move).</li><li>Walk back from dest; reverse.</li></ol>

```swift
func getDirections(_ root: TreeNode?, _ startValue: Int,
                   _ destValue: Int) -> String {
    var adj: [Int: [(Int, Character)]] = [:]  // (next, move)
    func build(_ n: TreeNode?) {
        guard let n = n else { return }
        for (c, move) in [(n.left, "L"), (n.right, "R")] as
            [(TreeNode?, Character)] {
            guard let c = c else { continue }
            adj[n.val, default: []].append((c.val, move))
            adj[c.val, default: []].append((n.val, "U"))
            build(c)
        }
    }
    build(root)
    var from: [Int: (Int, Character)] = [:]
    var q = [startValue], head = 0, seen: Set = [startValue]
    while head < q.count {
        let v = q[head]; head += 1
        if v == destValue { break }
        for (w, move) in adj[v, default: []]
        where seen.insert(w).inserted {
            from[w] = (v, move); q.append(w)
        }
    }
    var moves: [Character] = [], v = destValue
    while v != startValue {
        let (p, m) = from[v]!
        moves.append(m); v = p
    }
    return String(moves.reversed())
}
```

<p class="dsa-note">General, but stores the whole graph.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two root paths, drop the shared prefix" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> find the L/R path from the root to each node with backtracking. The shared prefix is the way to the LCA; replace start's remaining part with U's.</p>

<ol><li>path(root, value) → [Character].</li><li>i = length of the common prefix.</li><li>"U" × (s.count − i) + d[i...].</li></ol>

```swift
func getDirections(_ root: TreeNode?, _ startValue: Int,
                   _ destValue: Int) -> String {
    func path(_ n: TreeNode?, _ target: Int,
              _ p: inout [Character]) -> Bool {
        guard let n = n else { return false }
        if n.val == target { return true }
        p.append("L")
        if path(n.left, target, &p) { return true }
        p[p.count - 1] = "R"
        if path(n.right, target, &p) { return true }
        p.removeLast()
        return false
    }
    var s: [Character] = [], d: [Character] = []
    _ = path(root, startValue, &s)
    _ = path(root, destValue, &d)
    var i = 0  // common prefix = path to the LCA
    while i < s.count && i < d.count && s[i] == d[i] { i += 1 }
    return String(repeating: "U", count: s.count - i)
        + String(d[i...])
}
```

<p class="dsa-note">No graph; the LCA is implied by the prefix.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">start 3, dest 6 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Path</th><th>From the root</th></tr></thead><tbody><tr><td>to 3</td><td>L L</td></tr><tr><td>to 6</td><td>R L</td></tr><tr><td>Common prefix</td><td>none (i = 0)</td></tr><tr class="hit"><td>Answer</td><td>"UU" + "RL" = "UURL" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Graph BFS</td><td>O(n)</td><td>O(n)</td><td>General</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Root paths</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Path between two tree nodes → <b>root paths</b>, cut the common prefix (the LCA).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One node is an ancestor of the other · root is involved · siblings.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/lowest-common-ancestor-of-a-binary-tree/">#236 Lowest Common Ancestor</a> · <a href="/notes/dsa/binary-tree/all-nodes-distance-k-in-binary-tree/">#863 All Nodes Distance K</a> · <a href="/notes/dsa/binary-tree/binary-tree-paths/">#257 Binary Tree Paths</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>s, d = root paths; i = common prefix; "U" × (s.count − i) + d[i...].</p></div></div>
