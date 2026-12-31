---
{
 "title": "Shortest Path Visiting All Nodes",
 "lc": 847,
 "difficulty": "Hard",
 "tags": [
  "Bitmask",
  "BFS",
  "Graph"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Bitmask DP",
 "weight": 12,
 "technique": "BFS over (node, visited mask)",
 "description": "Return the length of the shortest walk that visits every node of a connected undirected graph. You may start and end anywhere and reuse nodes and edges.",
 "problem": [
  "Return the length of the shortest walk that visits every node of a connected undirected graph. You may start and end anywhere and reuse nodes and edges.",
  "Where you are and which nodes you have seen is all that matters, so the state is (node, mask). Every edge costs 1, so a BFS from all n start states at once finds the first state whose mask has every bit set."
 ],
 "constraints": [
  "1 ≤ n ≤ 12; the graph is connected."
 ],
 "example": "[[1, 2, 3], [0], [0], [0]] → 4\n[[1], [0, 2, 4], [1, 3, 4], [2], [1, 2]] → 4",
 "exampleNote": "First: 1 → 0 → 2 → 0 → 3.",
 "approachCount": 2,
 "best": {
  "time": "O(2ⁿ · n²)",
  "space": "O(2ⁿ · n)"
 },
 "prev": {
  "title": "Painting a Grid With Three Different Colors",
  "url": "/notes/dsa/advanced-dp/painting-a-grid-with-three-different-colors/"
 },
 "next": {
  "title": "Count Numbers with Unique Digits",
  "url": "/notes/dsa/advanced-dp/count-numbers-with-unique-digits/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="All-pairs distances + try every order" time="O(n³ + n! · n)" space="O(n²)" >}}
<p><b>Idea.</b> the best walk visits the nodes in some order, moving along shortest paths between them. Compute all distances, then try every order with pruning.</p>

<ol><li>Floyd–Warshall distances.</li><li>Backtrack over orders; cost adds d[previous][next].</li><li>Prune once cost ≥ best.</li></ol>

```swift
func shortestPathLength(_ graph: [[Int]]) -> Int {
    let n = graph.count
    let row = [Int](repeating: n * n, count: n)
    var d = [[Int]](repeating: row, count: n)
    for u in 0..<n {
        d[u][u] = 0
        for v in graph[u] { d[u][v] = 1 }
    }
    for k in 0..<n {
        for i in 0..<n {
            for j in 0..<n { d[i][j] = min(d[i][j], d[i][k] + d[k][j]) }
        }
    }
    var best = Int.max, order: [Int] = []
    var used = [Bool](repeating: false, count: n)
    func tour(_ cost: Int) {
        if cost >= best { return }
        if order.count == n { best = cost; return }
        for v in 0..<n where !used[v] {
            let step = order.last.map { d[$0][v] } ?? 0
            used[v] = true; order.append(v)
            tour(cost + step)
            order.removeLast(); used[v] = false
        }
    }
    tour(0)
    return best
}
```

<p class="dsa-note">12! orders without pruning: only for small n. Held-Karp DP over (mask, last) fixes it.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Multi-source BFS over (node, mask)" time="O(2ⁿ · n²)" space="O(2ⁿ · n)" >}}
<p><b>Idea.</b> start from every (v, {v}) at distance 0. Each move goes to a neighbour and adds it to the mask. The first full mask popped gives the answer.</p>

<ol><li>Queue all (v, 1 &lt;&lt; v); mark seen.</li><li>Process level by level; full mask → return steps.</li><li>Push unseen (neighbour, mask | bit).</li></ol>

```swift
func shortestPathLength(_ graph: [[Int]]) -> Int {
    let n = graph.count, all = (1 << n) - 1
    let row = [Bool](repeating: false, count: 1 << n)
    var seen = [[Bool]](repeating: row, count: n)
    var queue: [(Int, Int)] = []        // (node, visited mask)
    for v in 0..<n { queue.append((v, 1 << v)); seen[v][1 << v] = true }
    var head = 0, steps = 0
    while head < queue.count {
        let levelEnd = queue.count
        while head < levelEnd {
            let (u, mask) = queue[head]; head += 1
            if mask == all { return steps }
            for v in graph[u] {
                let m = mask | (1 << v)
                if !seen[v][m] { seen[v][m] = true; queue.append((v, m)) }
            }
        }
        steps += 1
    }
    return 0
}
```

<p class="dsa-note">2¹² · 12 = 49 152 states.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">star: 0 joined to 1, 2, 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Steps</th><th>Some states reached</th><th>Full?</th></tr></thead><tbody><tr><td>0</td><td class=mono>(1, {1}), (2, {2}), (3, {3}), (0, {0})</td><td class=mono>no</td></tr><tr><td>1</td><td class=mono>(0, {0,1})</td><td class=mono>no</td></tr><tr><td>2</td><td class=mono>(2, {0,1,2})</td><td class=mono>no</td></tr><tr><td>3</td><td class=mono>(0, {0,1,2})</td><td class=mono>no</td></tr><tr class="hit"><td>4</td><td class=mono>(3, {0,1,2,3})</td><td class=mono>yes → 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Floyd + orders</td><td>O(n!·n)</td><td>O(n²)</td><td>Very small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS (node, mask)</td><td>O(2ⁿ·n²)</td><td>O(2ⁿ·n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest walk that must <b>visit every node</b> of a small graph → state (node, visited mask); BFS if edges cost 1.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 0 · revisiting nodes is allowed (the mask handles it) · start anywhere: seed every node.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#943 Find the Shortest Superstring · #1494 Parallel Courses II · #864 Shortest Path to Get All Keys</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Seed (v, {v}) for all v; BFS by levels; push (nbr, mask | bit) once; first full mask → steps.</p></div></div>
