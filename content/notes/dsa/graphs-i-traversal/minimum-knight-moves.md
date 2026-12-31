---
{
 "title": "Minimum Knight Moves",
 "lc": 1197,
 "difficulty": "Medium",
 "tags": [
  "BFS",
  "Symmetry",
  "Memoised DFS",
  "Premium"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 19,
 "technique": "Fold the target into one quadrant",
 "description": "On an infinite chessboard a knight starts at (0, 0). Return the minimum number of moves to reach (x, y).",
 "problem": [
  "On an infinite chessboard a knight starts at (0, 0). Return the minimum number of moves to reach (x, y).",
  "The board is symmetric, so (x, y) needs as many moves as (|x|, |y|). BFS in that quadrant, allowing a small margin below 0 because some shortest paths dip slightly past the axes. A memoised recursion that always steps back toward the origin is even smaller."
 ],
 "constraints": [
  "|x| + |y| ≤ 300.",
  "LeetCode Premium problem."
 ],
 "example": "(2, 1) → 1\n(5, 5) → 4",
 "exampleNote": "Near the origin, (1, 1) takes 2 moves and (1, 0) takes 3.",
 "approachCount": 2,
 "best": {
  "time": "O(|x| · |y|)",
  "space": "O(|x| · |y|)"
 },
 "prev": {
  "title": "Minimum Genetic Mutation",
  "url": "/notes/dsa/graphs-i-traversal/minimum-genetic-mutation/"
 },
 "next": {
  "title": "Snakes and Ladders",
  "url": "/notes/dsa/graphs-i-traversal/snakes-and-ladders/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS in one quadrant with a margin" time="O(|x| · |y|)" space="O(|x| · |y|)" >}}
<p><b>Idea.</b> search from (0, 0) toward (|x|, |y|) but keep positions within −2 … target + 2 on both axes; going further away can't help.</p>

<ol><li>tx = |x|, ty = |y|.</li><li>BFS levels over the 8 knight moves.</li><li>Skip positions below −2 or beyond the target + 2.</li></ol>

```swift
func minKnightMoves(_ x: Int, _ y: Int) -> Int {
    let tx = abs(x), ty = abs(y)  // symmetric in every quadrant
    let moves = [(1, 2), (2, 1), (2, -1), (1, -2),
                 (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
    var seen: Set = [0], q = [(0, 0)], head = 0, steps = 0
    while true {
        for _ in head..<q.count {
            let (a, b) = q[head]; head += 1
            if a == tx && b == ty { return steps }
            for (da, db) in moves {
                let na = a + da, nb = b + db
                guard na >= -2, nb >= -2, na <= tx + 2, nb <= ty + 2,
                      seen.insert(na * 1024 + nb).inserted
                else { continue }
                q.append((na, nb))
            }
        }
        steps += 1
    }
}
```

<p class="dsa-note">Encode a position as a·1024 + b for the visited set.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Memoised DFS toward the origin" time="O(|x| · |y|)" space="O(|x| · |y|)" >}}
<p><b>Idea.</b> from (x, y) in the first quadrant, the best first move back is (−1, −2) or (−2, −1), folded back with abs. Base cases: x + y = 0 → 0 and x + y = 2 (i.e. (1, 1), (2, 0), (0, 2)) → 2.</p>

<ol><li>dfs(0, 0) = 0; x + y == 2 → 2.</li><li>dfs(x, y) = 1 + min(dfs(|x − 1|, |y − 2|), dfs(|x − 2|, |y − 1|)).</li><li>Memoise by x · 1024 + y.</li></ol>

```swift
func minKnightMoves(_ x: Int, _ y: Int) -> Int {
    var memo: [Int: Int] = [:]
    func dfs(_ x: Int, _ y: Int) -> Int {
        if x + y == 0 { return 0 }
        if x + y == 2 { return 2 }  // (1, 1), (2, 0), (0, 2)
        if let v = memo[x * 1024 + y] { return v }
        let v = 1 + min(dfs(abs(x - 1), abs(y - 2)),
                        dfs(abs(x - 2), abs(y - 1)))
        memo[x * 1024 + y] = v
        return v
    }
    return dfs(abs(x), abs(y))
}
```

<p class="dsa-note">Visits only states on the way back, far fewer than BFS.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">(5, 5) · approach 2 (values bottom-up)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Children</th><th>Value</th></tr></thead><tbody><tr><td>dfs(2, 1)</td><td>(1, 1) → 2, (0, 0) → 0</td><td>1</td></tr><tr><td>dfs(3, 1)</td><td>(2, 1) → 1, (1, 0) → 3</td><td>2</td></tr><tr><td>dfs(4, 3)</td><td>(3, 1) → 2, (2, 2) → 4</td><td>3</td></tr><tr class="hit"><td>dfs(5, 5)</td><td>(4, 3) → 3, (3, 4) → 3</td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Quadrant BFS</td><td>O(|x| · |y|)</td><td>O(|x| · |y|)</td><td>Safe default</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Memoised DFS</td><td>O(|x| · |y|)</td><td>O(|x| · |y|)</td><td>Smallest search</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest moves on an <b>infinite symmetric board</b> → fold into one quadrant and bound the search (or recurse toward the origin).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>(0, 0) → 0 · (1, 1) → 2 · (1, 0) → 3 · negative coordinates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/knight-probability-in-chessboard/">#688 Knight Probability in Chessboard</a> · <a href="/notes/dsa/graphs-i-traversal/open-the-lock/">#752 Open the Lock</a> · <a href="/notes/dsa/graphs-i-traversal/shortest-path-in-binary-matrix/">#1091 Shortest Path in Binary Matrix</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>use (|x|, |y|); BFS within −2 … target + 2; or dfs = 1 + min of the two backward moves.</p></div></div>
