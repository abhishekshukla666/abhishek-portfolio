---
{
 "title": "Minimum Cost to Convert String I",
 "lc": 2976,
 "difficulty": "Medium",
 "tags": [
  "All-pairs shortest path",
  "Floyd–Warshall"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 25,
 "technique": "26 letters → precompute every conversion cost",
 "description": "You may change letter original[i] into changed[i] for cost[i], any number of times. Return the minimum total cost to turn source into target (same length),",
 "problem": [
  "You may change letter original[i] into changed[i] for cost[i], any number of times. Return the minimum total cost to turn source into target (same length), or −1.",
  "Each position is independent: the cost of turning letter a into b is the shortest path from a to b in a 26-node graph. With only 26 nodes, Floyd–Warshall computes all of them in 26³ steps."
 ],
 "constraints": [
  "1 ≤ source.length ≤ 10⁵; up to 2000 rules; cost ≤ 10⁶; original[i] ≠ changed[i]."
 ],
 "example": "source = \"abcd\", target = \"acbe\"\noriginal = [a, b, c, c, e, d]\nchanged  = [b, c, b, e, b, e]\ncost     = [2, 5, 5, 1, 2, 20] → 28",
 "exampleNote": "b → c 5, c → e → b 3, d → e 20.",
 "approachCount": 2,
 "best": {
  "time": "O(26³ + L)",
  "space": "O(26²)"
 },
 "prev": {
  "title": "Find Minimum Time to Reach Last Room I",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/find-minimum-time-to-reach-last-room-i/"
 },
 "next": {
  "title": "Minimum Cost Path with Edge Reversals",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/minimum-cost-path-with-edge-reversals/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dijkstra from each needed letter" time="O(26 · E log 26 + L)" space="O(26² + E)" >}}
<p><b>Idea.</b> for each distinct source letter, run Dijkstra once over the letter graph and cache the distances.</p>

<ol><li>adj from the rules.</li><li>Cache dijkstra(adj, letter) per source letter.</li><li>Sum distances; any unreachable → −1.</li></ol>

```swift
func minimumCost(_ source: String, _ target: String,
                 _ original: [Character], _ changed: [Character],
                 _ cost: [Int]) -> Int {
    func id(_ c: Character) -> Int { Int(c.asciiValue! - 97) }
    var adj = [[(Int, Int)]](repeating: [], count: 26)
    for i in cost.indices { adj[id(original[i])].append((id(changed[i]), cost[i])) }
    var cache: [Int: [Int]] = [:], total = 0
    for (a, b) in zip(source, target) {
        let from = id(a)
        if cache[from] == nil { cache[from] = dijkstra(adj, from) }
        let d = cache[from]![id(b)]
        if d == .max { return -1 }
        total += d
    }
    return total
}
```

<p class="dsa-note">Uses this topic's dijkstra helper.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Floyd–Warshall on 26 letters" time="O(26³ + L)" space="O(26²)" >}}
<p><b>Idea.</b> d[i][j] starts as the cheapest direct rule (0 on the diagonal). For each middle letter k, d[i][j] = min(d[i][j], d[i][k] + d[k][j]).</p>

<ol><li>d[x][x] = 0; d[a][b] = min rule cost.</li><li>Triple loop over k, i, j.</li><li>Sum d[source][target]; ∞ → −1.</li></ol>

```swift
func minimumCost(_ source: String, _ target: String,
                 _ original: [Character], _ changed: [Character],
                 _ cost: [Int]) -> Int {
    let inf = Int.max / 2  // safe to add two of these
    var d = [[Int]](repeating: [Int](repeating: inf, count: 26),
                    count: 26)
    for i in 0..<26 { d[i][i] = 0 }
    for i in cost.indices {
        let a = Int(original[i].asciiValue! - 97)
        let b = Int(changed[i].asciiValue! - 97)
        d[a][b] = min(d[a][b], cost[i])
    }
    for k in 0..<26 {
        for i in 0..<26 {
            for j in 0..<26 { d[i][j] = min(d[i][j], d[i][k] + d[k][j]) }
        }
    }
    var total = 0
    for (a, b) in zip(source.utf8, target.utf8) {
        let c = d[Int(a) - 97][Int(b) - 97]
        if c >= inf { return -1 }
        total += c
    }
    return total
}
```

<p class="dsa-note">Guard ∞ before adding to avoid overflow.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Position</th><th>a → b</th><th>Shortest</th><th>Running total</th></tr></thead><tbody><tr><td>0</td><td>a → a</td><td>0</td><td>0</td></tr><tr><td>1</td><td>b → c</td><td>5</td><td>5</td></tr><tr><td>2</td><td>c → b</td><td>c → e → b = 1 + 2 = 3</td><td>8</td></tr><tr class="hit"><td>3</td><td>d → e</td><td>20</td><td>28 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Dijkstra per letter</td><td>O(26 · E log 26)</td><td>O(26² + E)</td><td>Reuses the helper</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Floyd–Warshall</td><td>O(26³ + L)</td><td>O(26²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Many shortest-path queries on a <b>tiny</b> graph → Floyd–Warshall once, then O(1) lookups.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Same letter → 0 · a letter with no rule out of it · duplicate rules (keep the cheapest).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#2977 Minimum Cost to Convert String II · #1334 Find the City With the Smallest Number of Neighbors · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/evaluate-division/">#399 Evaluate Division</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>26 × 26 Floyd–Warshall; sum d[s[i]][t[i]].</p></div></div>
