---
{
 "title": "Longest Path With Different Adjacent Characters",
 "lc": 2246,
 "difficulty": "Hard",
 "tags": [
  "Tree DP",
  "Post-order"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Graph DFS",
 "weight": 12,
 "technique": "At each node, join its two longest valid child chains",
 "description": "A tree of n nodes is given by parent[] (root 0) and node i has character s[i]. Return the number of nodes on the longest path in which no two adjacent node",
 "problem": [
  "A tree of n nodes is given by parent[] (root 0) and node i has character s[i]. Return the number of nodes on the longest path in which no two adjacent nodes share a character.",
  "Like the diameter of a tree: every path has a highest node where it bends. At that node, the best path uses the two longest downward chains through children whose character differs from it. Compute those chains bottom-up."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; s is lowercase."
 ],
 "example": "parent = [-1, 0, 0, 1, 1, 2]\ns = \"abacbe\" → 3\nparent = [-1, 0, 0, 0]\ns = \"aabc\" → 3",
 "exampleNote": "First: 0 → 1 → 3 (a, b, c).",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Time Needed to Inform All Employees",
  "url": "/notes/dsa/graphs-i-traversal/time-needed-to-inform-all-employees/"
 },
 "next": {
  "title": "Rotting Oranges",
  "url": "/notes/dsa/graphs-i-traversal/rotting-oranges/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Longest valid path from every start" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> build the undirected tree; from each node, DFS along edges whose endpoints differ in character and track the longest path length.</p>

<ol><li>adj from parent[].</li><li>Stack (node, from, length) from each start.</li><li>Step only to v ≠ from with s[v] ≠ s[u].</li></ol>

```swift
func longestPath(_ parent: [Int], _ s: String) -> Int {
    let ch = Array(s.utf8), n = parent.count
    var adj = [[Int]](repeating: [], count: n)
    for i in 1..<n { adj[i].append(parent[i]); adj[parent[i]].append(i) }
    var best = 1
    for start in 0..<n {
        var stack = [(start, -1, 1)]  // (node, came from, length)
        while let t = stack.popLast() {
            let (u, from, len) = t
            best = max(best, len)
            for v in adj[u] where v != from && ch[v] != ch[u] {
                stack.append((v, u, len + 1))
            }
        }
    }
    return best
}
```

<p class="dsa-note">Every path is found twice, once from each end.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bottom-up: two longest child chains" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> down[u] = longest valid chain starting at u and going down. Process nodes children-first (reverse BFS order). Keep the top two down[v] among children with a different character: the path bending at u has 1 + top1 + top2 nodes.</p>

<ol><li>BFS order from 0; process it in reverse.</li><li>Top two down[v] over children with ch[v] ≠ ch[u].</li><li>down[u] = 1 + top1; best = max(best, 1 + top1 + top2).</li></ol>

```swift
func longestPath(_ parent: [Int], _ s: String) -> Int {
    let ch = Array(s.utf8), n = parent.count
    var kids = [[Int]](repeating: [], count: n)
    for i in 1..<n { kids[parent[i]].append(i) }
    var order = [0], i = 0  // BFS order: parents first
    while i < order.count { order += kids[order[i]]; i += 1 }
    var down = [Int](repeating: 1, count: n), best = 1
    for u in order.reversed() {  // children before parents
        var top1 = 0, top2 = 0
        for v in kids[u] where ch[v] != ch[u] {
            if down[v] > top1 { top2 = top1; top1 = down[v] }
            else if down[v] > top2 { top2 = down[v] }
        }
        down[u] = 1 + top1
        best = max(best, 1 + top1 + top2)  // path bends at u
    }
    return best
}
```

<p class="dsa-note">Reverse BFS order replaces recursion, which could be 10⁵ deep.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">parent [−1, 0, 0, 1, 1, 2], s = "abacbe" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>u (char)</th><th>Usable children (down)</th><th>down[u]</th><th>Through u</th></tr></thead><tbody><tr><td>3 c, 4 b, 5 e</td><td>leaves</td><td>1</td><td>1</td></tr><tr><td>2 a</td><td>5 (1)</td><td>2</td><td>2</td></tr><tr><td>1 b</td><td>3 (1); 4 is b too</td><td>2</td><td>2</td></tr><tr class="hit"><td>0 a</td><td>1 (2); 2 is a too</td><td>3</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Search from each node</td><td>O(n²)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Top-two chains</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest path in a tree with a rule on edges → <b>tree diameter DP</b>: best two child chains at each node.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 1 · all characters equal → 1 · a star with distinct leaves → 3.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/diameter-of-binary-tree/">#543 Diameter of Binary Tree</a> · <a href="/notes/dsa/binary-tree/binary-tree-maximum-path-sum/">#124 Binary Tree Maximum Path Sum</a> · #1245 Tree Diameter</p></div><div class="tk hue-green"><span class="num">In one line</span><p>down[u] = 1 + best child chain (different char); answer = max 1 + top1 + top2.</p></div></div>
