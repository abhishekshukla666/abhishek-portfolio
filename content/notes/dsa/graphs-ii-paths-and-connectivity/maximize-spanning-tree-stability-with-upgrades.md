---
{
 "title": "Maximize Spanning Tree Stability with Upgrades",
 "lc": 3600,
 "difficulty": "Hard",
 "tags": [
  "Maximum spanning tree",
  "Binary search",
  "Union-find"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Minimum spanning tree",
 "weight": 35,
 "technique": "Must edges are fixed; upgrade the weakest optional edges",
 "description": "edges[i] = [u, v, strength, must]. A spanning tree must contain every must edge. You may double the strength of up to k optional edges (each at most once).",
 "problem": [
  "edges[i] = [u, v, strength, must]. A spanning tree must contain every must edge. You may double the strength of up to k optional edges (each at most once). Stability = the smallest strength in the tree. Return the maximum stability, or −1 if no valid spanning tree exists.",
  "Must edges are forced (a cycle among them → −1). For the rest, a maximum spanning tree maximises every edge's rank at once, so take it and double its k weakest optional edges. Alternatively, binary-search the stability: a threshold works if free edges plus at most k upgraded ones connect everything."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; up to 10⁵ edges; 1 ≤ strength ≤ 10⁵; 0 ≤ k ≤ n."
 ],
 "example": "n = 3, [[0,1,2,1],[1,2,3,0]], k = 1 → 2\nn = 3, [[0,1,4,0],[1,2,3,0],[0,2,1,0]]\nk = 2 → 6\nall must edges in a cycle → -1",
 "exampleNote": "Second: use 4 and 3, double both → 8 and 6.",
 "approachCount": 2,
 "best": {
  "time": "O(E log E)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Binary search on stability + union-find check" time="O(E α · log S)" space="O(n)" >}}
<p><b>Idea.</b> ok(t): every must edge has strength ≥ t; add optional edges with strength ≥ t for free; then those with 2 · strength ≥ t, spending one upgrade per merge. Connected within k upgrades → feasible.</p>

<ol><li>Pre-check: must edges acyclic; whole graph connected.</li><li>ok(t) as described.</li><li>Largest t with ok(t), searching 0 … 2 · max strength.</li></ol>

```swift
func maxStability(_ n: Int, _ edges: [[Int]], _ k: Int) -> Int {
    var all = DSU(n)
    for e in edges where e[3] == 1 && !all.union(e[0], e[1]) {
        return -1  // the must edges form a cycle
    }
    for e in edges { all.union(e[0], e[1]) }
    if all.count > 1 { return -1 }  // can't connect at all
    func ok(_ t: Int) -> Bool {
        var dsu = DSU(n), left = k
        for e in edges where e[3] == 1 {
            if e[2] < t { return false }
            dsu.union(e[0], e[1])
        }
        for e in edges where e[3] == 0 && e[2] >= t { dsu.union(e[0], e[1]) }
        for e in edges where e[3] == 0 && e[2] < t && 2 * e[2] >= t {
            if left > 0 && dsu.union(e[0], e[1]) { left -= 1 }
        }
        return dsu.count == 1
    }
    var lo = 0, hi = 2 * edges.map { $0[2] }.max()!
    while lo < hi {
        let mid = (lo + hi + 1) / 2
        if ok(mid) { lo = mid } else { hi = mid - 1 }
    }
    return lo
}
```

<p class="dsa-note">Free edges first means upgrades are only spent where needed.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Maximum spanning tree, then upgrade the weakest k" time="O(E log E)" space="O(n)" >}}
<p><b>Idea.</b> after the forced must edges, add optional edges from strongest to weakest (Kruskal for a maximum tree). Sort the optional edges used, double the k weakest; the answer is the minimum of the must edges and the upgraded optional edges.</p>

<ol><li>Union must edges (cycle → −1); mustMin = their minimum.</li><li>Optional edges by strength desc; keep those that merge.</li><li>Not connected → −1; double the k smallest kept; return the overall minimum.</li></ol>

```swift
func maxStability(_ n: Int, _ edges: [[Int]], _ k: Int) -> Int {
    var dsu = DSU(n), mustMin = Int.max, used: [Int] = []
    for e in edges where e[3] == 1 {
        if !dsu.union(e[0], e[1]) { return -1 }  // cycle of musts
        mustMin = min(mustMin, e[2])
    }
    let optional = edges.filter { $0[3] == 0 }.sorted { $0[2] > $1[2] }
    for e in optional where dsu.union(e[0], e[1]) {
        used.append(e[2])  // strongest first: max spanning tree
    }
    if dsu.count > 1 { return -1 }
    used.sort()  // weakest first
    for i in 0..<min(k, used.count) { used[i] *= 2 }
    return min(mustMin, used.min() ?? .max)
}
```

<p class="dsa-note">A maximum spanning tree is best at every rank, so no other tree can beat it after upgrades.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 3, [[0,1,4,0],[1,2,3,0],[0,2,1,0]], k = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Edges kept</th><th>Strengths</th></tr></thead><tbody><tr><td>max spanning tree</td><td>0–1 (4), 1–2 (3)</td><td>4, 3</td></tr><tr><td>0–2 (1)</td><td>already joined</td><td></td></tr><tr class="hit"><td>double the 2 weakest</td><td></td><td>8, 6 → min 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Binary search + DSU</td><td>O(E α log S)</td><td>O(n)</td><td>Threshold view</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Max spanning tree</td><td>O(E log E)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Maximise the <b>weakest edge</b> of a spanning tree → maximum spanning tree (or binary search the threshold with union-find).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Must edges forming a cycle → −1 · disconnected graph → −1 · k larger than the optional edges used.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/min-cost-to-connect-all-points/">#1584 Min Cost to Connect All Points</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/path-with-minimum-effort/">#1631 Path With Minimum Effort</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/">#1489 Critical and Pseudo-Critical Edges</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>force musts; Kruskal max on optionals; double the k weakest; min of all.</p></div></div>
