---
{
 "title": "Path with Maximum Probability",
 "lc": 1514,
 "difficulty": "Medium",
 "tags": [
  "Dijkstra (max)",
  "Bellman-Ford"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Shortest path (weighted)",
 "weight": 20,
 "technique": "Multiply probabilities; take the most likely first",
 "description": "An undirected graph's edge i succeeds with probability succProb[i]. Return the highest probability of a path from start to end, or 0.",
 "problem": [
  "An undirected graph's edge i succeeds with probability succProb[i]. Return the highest probability of a path from start to end, or 0.",
  "A path's probability is the product of its edges. Each factor is ≤ 1, so extending a path never makes it more likely. That's the property Dijkstra needs, with max instead of min: always expand the most probable node next."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁴; up to 2 · 10⁴ edges; 0 ≤ p ≤ 1."
 ],
 "example": "n = 3, edges [[0,1],[1,2],[0,2]]\nsuccProb [0.5, 0.5, 0.2]\nstart 0, end 2 → 0.25",
 "exampleNote": "0 → 1 → 2 is 0.25, better than the direct 0.2.",
 "approachCount": 2,
 "best": {
  "time": "O(E log V)",
  "space": "O(V + E)"
 },
 "prev": {
  "title": "Cheapest Flights Within K Stops",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/cheapest-flights-within-k-stops/"
 },
 "next": {
  "title": "Path With Minimum Effort",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/path-with-minimum-effort/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Bellman-Ford with products" time="O(V · E)" space="O(V)" >}}
<p><b>Idea.</b> repeat: for every edge in both directions, prob[v] = max(prob[v], prob[u] · p). Stop when a round changes nothing.</p>

<ol><li>prob[start] = 1.</li><li>Relax both directions of every edge.</li><li>Up to n − 1 rounds, or until stable.</li></ol>

```swift
func maxProbability(_ n: Int, _ edges: [[Int]], _ succProb: [Double],
                    _ start: Int, _ end: Int) -> Double {
    var prob = [Double](repeating: 0, count: n)
    prob[start] = 1
    for _ in 1..<n {
        var changed = false
        for (e, p) in zip(edges, succProb) {
            let a = e[0], b = e[1]
            if prob[a] * p > prob[b] { prob[b] = prob[a] * p; changed = true }
            if prob[b] * p > prob[a] { prob[a] = prob[b] * p; changed = true }
        }
        if !changed { break }
    }
    return prob[end]
}
```

<p class="dsa-note">Early exit usually ends it quickly.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dijkstra with a max-heap" time="O(E log V)" space="O(V + E)" >}}
<p><b>Idea.</b> pop the highest probability; when end is popped, its value is the best possible.</p>

<ol><li>Max-heap of (prob, node); prob[start] = 1.</li><li>Pop; end → return; stale → skip.</li><li>Push neighbours whose probability improves.</li></ol>

```swift
func maxProbability(_ n: Int, _ edges: [[Int]], _ succProb: [Double],
                    _ start: Int, _ end: Int) -> Double {
    var adj = [[(Int, Double)]](repeating: [], count: n)
    for (e, p) in zip(edges, succProb) {
        adj[e[0]].append((e[1], p)); adj[e[1]].append((e[0], p))
    }
    var prob = [Double](repeating: 0, count: n)
    var h = Heap<(Double, Int)> { $0.0 > $1.0 }  // most likely first
    prob[start] = 1; h.push((1, start))
    while let t = h.pop() {
        let (p, u) = t
        if u == end { return p }
        if p < prob[u] { continue }  // stale
        for (v, w) in adj[u] where p * w > prob[v] {
            prob[v] = p * w; h.push((p * w, v))
        }
    }
    return 0
}
```

<p class="dsa-note">Works because multiplying by p ≤ 1 never increases a value.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (p, u)</th><th>Updates</th><th>prob (0 1 2)</th></tr></thead><tbody><tr><td>(1, 0)</td><td>1 ← 0.5, 2 ← 0.2</td><td>1 0.5 0.2</td></tr><tr><td>(0.5, 1)</td><td>2 ← 0.25</td><td>1 0.5 0.25</td></tr><tr class="hit"><td>(0.25, 2)</td><td>end</td><td>0.25 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Bellman-Ford</td><td>O(V · E)</td><td>O(V)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Max-heap Dijkstra</td><td>O(E log V)</td><td>O(V + E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Best path where combining edges can only make it <b>worse</b> (product of ≤ 1, max of costs) → Dijkstra still works.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No path → 0 · probability 1 edges · start directly linked to end.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/network-delay-time/">#743 Network Delay Time</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-minimum-effort/">#1631 Path With Minimum Effort</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-maximum-minimum-value/">#1102 Path With Maximum Minimum Value</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>max-heap of probability; relax p · w > prob[v].</p></div></div>
