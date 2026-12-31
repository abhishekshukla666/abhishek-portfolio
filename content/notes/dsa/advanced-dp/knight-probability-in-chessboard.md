---
{
 "title": "Knight Probability in Chessboard",
 "lc": 688,
 "difficulty": "Medium",
 "tags": [
  "Probability DP",
  "Grid"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Probability DP",
 "weight": 16,
 "technique": "Spread probability one move at a time",
 "description": "A knight starts at (row, column) on an n × n board and makes k random moves, each of the 8 directions with probability 1/8, even off the board. Return the ",
 "problem": [
  "A knight starts at (row, column) on an n × n board and makes k random moves, each of the 8 directions with probability 1/8, even off the board. Return the probability it is still on the board after k moves.",
  "Track a probability for every square. After each move, each square sends 1/8 of its probability to each of its 8 targets; mass sent off the board is lost. The answer is the mass left after k rounds."
 ],
 "constraints": [
  "1 ≤ n ≤ 25; 0 ≤ k ≤ 100."
 ],
 "example": "n = 3, k = 2, row = 0, column = 0 → 0.0625\nn = 1, k = 0 → 1",
 "exampleNote": "From a corner of 3 × 3, 2 of 8 moves stay on; then 2 of 8 again: 1/16.",
 "approachCount": 2,
 "best": {
  "time": "O(k · n² · 8)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Numbers At Most N Given Digit Set",
  "url": "/notes/dsa/advanced-dp/numbers-at-most-n-given-digit-set/"
 },
 "next": {
  "title": "Soup Servings",
  "url": "/notes/dsa/advanced-dp/soup-servings/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion over every move sequence" time="O(8ᵏ)" space="O(k)" >}}
<p><b>Idea.</b> p(r, c, left) = 0 if off the board, 1 if no moves left, else the average of p over the 8 moves.</p>

<ol><li>Off the board → 0.</li><li>left == 0 → 1.</li><li>Average the eight recursive calls.</li></ol>

```swift
func knightProbability(_ n: Int, _ k: Int,
                       _ row: Int, _ column: Int) -> Double {
    let moves = [(1, 2), (2, 1), (2, -1), (1, -2),
                 (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
    func p(_ r: Int, _ c: Int, _ left: Int) -> Double {
        if r < 0 || r >= n || c < 0 || c >= n { return 0 }
        if left == 0 { return 1 }
        return moves.reduce(0) { $0 + p(r + $1.0, c + $1.1, left - 1) } / 8
    }
    return p(row, column, k)
}
```

<p class="dsa-note">Memoising on (r, c, left) turns this into the DP below.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Board of probabilities, k rounds" time="O(k · n² · 8)" space="O(n²)" >}}
<p><b>Idea.</b> cur[r][c] = probability of being on (r, c) now. Each round builds next by spreading cur / 8 along the moves that stay on the board.</p>

<ol><li>cur = 1 at the start square.</li><li>k times: next[target] += cur[r][c] / 8 for each move on the board.</li><li>Sum the board.</li></ol>

```swift
func knightProbability(_ n: Int, _ k: Int,
                       _ row: Int, _ column: Int) -> Double {
    let moves = [(1, 2), (2, 1), (2, -1), (1, -2),
                 (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
    let empty = [[Double]](repeating: [Double](repeating: 0, count: n),
                           count: n)
    var cur = empty
    cur[row][column] = 1
    for _ in 0..<k {
        var next = empty
        for r in 0..<n {
            for c in 0..<n where cur[r][c] > 0 {
                for (dr, dc) in moves {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < n, nc >= 0, nc < n {
                        next[nr][nc] += cur[r][c] / 8
                    }
                }
            }
        }
        cur = next
    }
    return cur.flatMap { $0 }.reduce(0, +)
}
```

<p class="dsa-note">Two n × n boards are all the memory needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 3, k = 2, start (0, 0) · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Round</th><th>Squares with mass</th><th>Total on board</th></tr></thead><tbody><tr><td>0</td><td>(0,0) = 1</td><td>1</td></tr><tr><td>1</td><td>(1,2) = 1/8, (2,1) = 1/8</td><td>0.25</td></tr><tr class="hit"><td>2</td><td>(0,0) = 1/32, (0,2) = 1/64, (2,0) = 1/64</td><td>1/16 = 0.0625 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(8ᵏ)</td><td>O(k)</td><td>k ≤ 5</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Board DP</td><td>O(k·n²·8)</td><td>O(n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Probability after <b>k random steps</b> on a board → keep a probability per cell, spread it one step per round.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 → 1 · n = 1 or 2: every move leaves the board · use Double throughout.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#576 Out of Boundary Paths · #935 Knight Dialer · <a href="/notes/dsa/advanced-dp/soup-servings/">#808 Soup Servings</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>cur[start] = 1; k rounds: next[move] += cur / 8 if on board; answer Σ cur.</p></div></div>
