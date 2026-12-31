---
{
 "title": "All Paths From Source to Target",
 "lc": 797,
 "difficulty": "Medium",
 "tags": [
  "Graph DFS",
  "Backtracking",
  "DAG"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Graph DFS",
 "weight": 9,
 "technique": "DFS with a path stack; no visited set needed in a DAG",
 "description": "graph is a directed acyclic graph of n nodes, given as adjacency lists. Return every path from node 0 to node n − 1.",
 "problem": [
  "graph is a directed acyclic graph of n nodes, given as adjacency lists. Return every path from node 0 to node n − 1.",
  "Because there are no cycles, a DFS can't loop, so it can explore freely without a visited set. Push a node onto the current path, recurse, pop it: classic backtracking. Every arrival at n − 1 records a copy of the path."
 ],
 "constraints": [
  "2 ≤ n ≤ 15; the number of paths can be exponential."
 ],
 "example": "[[1, 2], [3], [3], []]\n→ [[0, 1, 3], [0, 2, 3]]\n[[4, 3, 1], [3, 2, 4], [3], [4], []]\n→ 5 paths",
 "exampleNote": "Any order of paths is accepted.",
 "approachCount": 2,
 "best": {
  "time": "O(2ⁿ · n)",
  "space": "O(2ⁿ · n)"
 },
 "prev": {
  "title": "Clone Graph",
  "url": "/notes/dsa/graphs-i-traversal/clone-graph/"
 },
 "next": {
  "title": "Employee Importance",
  "url": "/notes/dsa/graphs-i-traversal/employee-importance/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking DFS" time="O(2ⁿ · n)" space="O(n) + output" >}}
<p><b>Idea.</b> keep one path array; extend it with each neighbour, recurse, remove it.</p>

<ol><li>u == target → append a copy.</li><li>Else for v in graph[u]: append v, dfs(v), removeLast.</li></ol>

```swift
func allPathsSourceTarget(_ graph: [[Int]]) -> [[Int]] {
    let target = graph.count - 1
    var out: [[Int]] = [], path = [0]
    func dfs(_ u: Int) {
        if u == target { out.append(path); return }
        for v in graph[u] {
            path.append(v); dfs(v); path.removeLast()
        }
    }
    dfs(0)
    return out
}
```

<p class="dsa-note">Output size dominates; nothing faster is possible in the worst case.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Memoised paths from each node" time="O(2ⁿ · n)" space="O(2ⁿ · n)" >}}
<p><b>Idea.</b> paths(u) = every path from u to the target. It's [[target]] at the target, otherwise u prepended to paths(v) for each child. Memoise so shared suffixes are built once.</p>

<ol><li>paths(target) = [[target]].</li><li>paths(u) = flatMap over v of [u] + p for p in paths(v).</li><li>Cache per node.</li></ol>

```swift
func allPathsSourceTarget(_ graph: [[Int]]) -> [[Int]] {
    var memo: [Int: [[Int]]] = [:]
    func paths(_ u: Int) -> [[Int]] {
        if u == graph.count - 1 { return [[u]] }
        if let m = memo[u] { return m }
        let res = graph[u].flatMap { v in paths(v).map { [u] + $0 } }
        memo[u] = res
        return res
    }
    return paths(0)
}
```

<p class="dsa-note">Helps when many routes share the same tails.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 2], [3], [3], []] · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>path</th><th>Action</th></tr></thead><tbody><tr><td>dfs(0)</td><td class=mono>0</td><td class=mono>try 1</td></tr><tr><td>dfs(1)</td><td class=mono>0 1</td><td class=mono>try 3</td></tr><tr><td>dfs(3)</td><td class=mono>0 1 3</td><td class=mono>record</td></tr><tr><td>back to 0</td><td class=mono>0</td><td class=mono>try 2</td></tr><tr class="hit"><td>dfs(2) → dfs(3)</td><td class=mono>0 2 3</td><td class=mono>record ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking</td><td>O(2ⁿ · n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Memoised suffixes</td><td>O(2ⁿ · n)</td><td>O(2ⁿ · n)</td><td>Shared tails</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Enumerate all paths</b> in a DAG → backtracking DFS with a path stack (no visited set).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Direct edge 0 → n − 1 · node with no outgoing edges (dead end) · many parallel routes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/permutations/">#46 Permutations</a> · #1971 Find if Path Exists in Graph · #112 Path Sum</p></div><div class="tk hue-green"><span class="num">In one line</span><p>path.append(v); dfs(v); path.removeLast(); record at the target.</p></div></div>
