---
{
 "title": "Evaluate Division",
 "lc": 399,
 "difficulty": "Medium",
 "tags": [
  "Weighted graph",
  "DFS",
  "Weighted union-find"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Union find",
 "weight": 15,
 "technique": "a / b = 2 is an edge a → b with weight 2 (and b → a with ½)",
 "description": "equations[i] = [a, b] with values[i] means a / b = values[i]. Answer each query x / y, or −1.0 if it can't be determined.",
 "problem": [
  "equations[i] = [a, b] with values[i] means a / b = values[i]. Answer each query x / y, or −1.0 if it can't be determined.",
  "Variables are nodes and each equation gives two weighted edges. x / y is the product of weights along any path from x to y. Answer with a DFS per query, or keep a weighted union-find where each node stores its ratio to its root."
 ],
 "constraints": [
  "1 ≤ equations ≤ 20; values &gt; 0; up to 20 queries; no contradictions."
 ],
 "example": "a / b = 2, b / c = 3\na / c → 6.0 · b / a → 0.5\na / e → -1.0 · a / a → 1.0\nx / x → -1.0",
 "exampleNote": "x is unknown, so even x / x is −1.",
 "approachCount": 2,
 "best": {
  "time": "O((E + Q) α)",
  "space": "O(V)"
 },
 "prev": {
  "title": "Most Stones Removed with Same Row or Column",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/most-stones-removed-with-same-row-or-column/"
 },
 "next": {
  "title": "Number of Islands II",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/number-of-islands-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS per query multiplying weights" time="O(Q · (V + E))" space="O(V + E)" >}}
<p><b>Idea.</b> search from x carrying the product so far; arriving at y gives the answer.</p>

<ol><li>adj[a] += (b, v); adj[b] += (a, 1 / v).</li><li>Unknown variable → −1.</li><li>Stack of (node, product) until y.</li></ol>

```swift
func calcEquation(_ equations: [[String]], _ values: [Double],
                  _ queries: [[String]]) -> [Double] {
    var adj: [String: [(String, Double)]] = [:]
    for (e, v) in zip(equations, values) {
        adj[e[0], default: []].append((e[1], v))
        adj[e[1], default: []].append((e[0], 1 / v))
    }
    return queries.map { q in
        guard adj[q[0]] != nil, adj[q[1]] != nil else { return -1 }
        var seen: Set = [q[0]], stack = [(q[0], 1.0)]
        while let (u, p) = stack.popLast().map({ ($0.0, $0.1) }) {
            if u == q[1] { return p }
            for (v, w) in adj[u]! where seen.insert(v).inserted {
                stack.append((v, p * w))
            }
        }
        return -1
    }
}
```

<p class="dsa-note">Tiny inputs, so a search per query is fine.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Weighted union-find" time="O((E + Q) α)" space="O(V)" >}}
<p><b>Idea.</b> weight[x] = x / parent[x]. find compresses paths and multiplies weights so weight[x] becomes x / root. Joining a / b = v sets weight[rootA] = v · weight[b] / weight[a]. A query is weight[x] / weight[y] when they share a root.</p>

<ol><li>New variable: parent itself, weight 1.</li><li>union: rootA → rootB with weight v · w[b] / w[a].</li><li>Same root → w[x] / w[y]; else −1.</li></ol>

```swift
func calcEquation(_ equations: [[String]], _ values: [Double],
                  _ queries: [[String]]) -> [Double] {
    var parent: [String: String] = [:], w: [String: Double] = [:]
    func find(_ x: String) -> String {  // w[x] becomes x / root
        let p = parent[x]!
        if p == x { return x }
        let root = find(p)
        w[x]! *= w[p]!; parent[x] = root
        return root
    }
    for (e, v) in zip(equations, values) {
        for z in e where parent[z] == nil { parent[z] = z; w[z] = 1 }
        let ra = find(e[0]), rb = find(e[1])
        if ra != rb {
            parent[ra] = rb
            w[ra] = v * w[e[1]]! / w[e[0]]!  // keeps a / b = v
        }
    }
    return queries.map { q in
        guard parent[q[0]] != nil, parent[q[1]] != nil,
              find(q[0]) == find(q[1]) else { return -1 }
        return w[q[0]]! / w[q[1]]!
    }
}
```

<p class="dsa-note">Path compression must update weights in the same pass.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">a / b = 2, b / c = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>parent</th><th>w (ratio to parent)</th></tr></thead><tbody><tr><td>a / b = 2</td><td>a → b</td><td>w[a] = 2</td></tr><tr><td>b / c = 3</td><td>b → c</td><td>w[b] = 3</td></tr><tr class="hit"><td>query a / c</td><td>find(a): a → c</td><td>w[a] = 2 · 3 = 6 → 6 / 1 = 6.0 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS per query</td><td>O(Q · (V + E))</td><td>O(V + E)</td><td>Default for tiny input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Weighted union-find</td><td>O((E + Q) α)</td><td>O(V)</td><td>Many queries</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Ratios / conversions between quantities → <b>weighted graph</b>; product of weights along a path.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Unknown variable → −1 · x / x of a known variable → 1 · disconnected variables → −1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#2307 Check for Contradictions in Equations · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-iv/">#1462 Course Schedule IV</a> · #990 Satisfiability of Equality Equations</p></div><div class="tk hue-green"><span class="num">In one line</span><p>edges a → b (v), b → a (1/v); query = product along a path; or w[x] = x / root in a DSU.</p></div></div>
