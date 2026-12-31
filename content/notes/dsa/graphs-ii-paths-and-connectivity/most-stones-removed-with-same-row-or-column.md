---
{
 "title": "Most Stones Removed with Same Row or Column",
 "lc": 947,
 "difficulty": "Medium",
 "tags": [
  "Union-find",
  "Components"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Union find",
 "weight": 14,
 "technique": "Answer = stones − components",
 "description": "Stones sit on integer grid points. A stone can be removed if another remaining stone shares its row or column. Return the maximum number of stones you can ",
 "problem": [
  "Stones sit on integer grid points. A stone can be removed if another remaining stone shares its row or column. Return the maximum number of stones you can remove.",
  "Stones sharing a row or column form components. Within a component you can always remove stones one by one until a single stone remains (remove leaves of a spanning tree first). So the answer is the number of stones minus the number of components."
 ],
 "constraints": [
  "1 ≤ stones ≤ 1000; 0 ≤ coordinates ≤ 10⁴; no two stones in the same spot."
 ],
 "example": "[[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]]\n→ 5\n[[0,0],[0,2],[1,1],[2,0],[2,2]] → 3",
 "exampleNote": "First: one component of 6 stones.",
 "approachCount": 2,
 "best": {
  "time": "O(n α)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Accounts Merge",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/accounts-merge/"
 },
 "next": {
  "title": "Evaluate Division",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/evaluate-division/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS over stones" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> two stones are linked if they share a row or column; count components by DFS.</p>

<ol><li>For each unseen stone: components += 1; DFS.</li><li>Neighbours: any stone with the same x or y.</li><li>n − components.</li></ol>

```swift
func removeStones(_ stones: [[Int]]) -> Int {
    let n = stones.count
    var seen = [Bool](repeating: false, count: n), comps = 0
    for s in 0..<n where !seen[s] {
        comps += 1
        var stack = [s]
        seen[s] = true
        while let u = stack.popLast() {
            for v in 0..<n where !seen[v]
            && (stones[v][0] == stones[u][0] || stones[v][1] == stones[u][1]) {
                seen[v] = true; stack.append(v)
            }
        }
    }
    return n - comps
}
```

<p class="dsa-note">Every DFS step scans all stones.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Union-find on rows and columns" time="O(n α)" space="O(n)" >}}
<p><b>Idea.</b> treat each row and each column as a node; a stone unions its row with its column. Components of stones match components of these nodes that have stones.</p>

<ol><li>Row x → node x; column y → node y + 10001.</li><li>union(x, y + 10001) per stone.</li><li>n − (distinct roots among used nodes).</li></ol>

```swift
func removeStones(_ stones: [[Int]]) -> Int {
    var dsu = DSU(20_002)  // rows 0…10⁴, columns 10001…20001
    for s in stones { dsu.union(s[0], s[1] + 10_001) }
    var roots = Set<Int>()
    for s in stones { roots.insert(dsu.find(s[0])) }
    return stones.count - roots.count
}
```

<p class="dsa-note">Offsets keep row and column ids from colliding.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[0,0],[0,2],[1,1],[2,0],[2,2]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Stone</th><th>Union row – column</th><th>Component</th></tr></thead><tbody><tr><td>(0, 0), (0, 2), (2, 0), (2, 2)</td><td>r0–c0, r0–c2, r2–c0, r2–c2</td><td>one: r0 r2 c0 c2</td></tr><tr><td>(1, 1)</td><td>r1–c1</td><td>second</td></tr><tr class="hit"><td>answer</td><td>5 − 2</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS over stones</td><td>O(n²)</td><td>O(n)</td><td>Direct model</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Union rows/columns</td><td>O(n α)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Remove while sharing something" → it reduces to <b>items − components</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single stone → 0 · all in one row → n − 1 · no shared rows or columns → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/number-of-provinces/">#547 Number of Provinces</a> · <a href="/notes/dsa/graphs-i-traversal/number-of-islands/">#200 Number of Islands</a> · #1319 Number of Operations to Make Network Connected</p></div><div class="tk hue-green"><span class="num">In one line</span><p>union(row, col + 10001) per stone; answer = n − distinct roots.</p></div></div>
