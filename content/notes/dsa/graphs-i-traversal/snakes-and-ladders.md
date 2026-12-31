---
{
 "title": "Snakes and Ladders",
 "lc": 909,
 "difficulty": "Medium",
 "tags": [
  "BFS",
  "Board mapping"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 20,
 "technique": "Flatten the zigzag board, then BFS over squares",
 "description": "An n × n board is numbered 1 … n² in a zigzag starting bottom-left. From square s you roll 1–6; if you land on a snake or ladder (board value ≠ −1) you mus",
 "problem": [
  "An n × n board is numbered 1 … n² in a zigzag starting bottom-left. From square s you roll 1–6; if you land on a snake or ladder (board value ≠ −1) you must take it. Return the fewest rolls to reach n², or −1.",
  "Squares are nodes and each roll is an edge of cost 1, so BFS gives the fewest rolls. The fiddly part is the numbering: convert it once into jump[s] = where landing on s finally puts you."
 ],
 "constraints": [
  "2 ≤ n ≤ 20; squares 1 and n² have no snake or ladder; you only follow one snake/ladder per roll."
 ],
 "example": "6 × 6 board with a ladder 2 → 15,\na snake 17 → 13, a ladder 14 → 35\n→ 4",
 "exampleNote": "1 → 2 (to 15) → 17 (to 13) → 14 (to 35) → 36.",
 "approachCount": 2,
 "best": {
  "time": "O(n² · 6)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Minimum Knight Moves",
  "url": "/notes/dsa/graphs-i-traversal/minimum-knight-moves/"
 },
 "next": {
  "title": "Word Ladder",
  "url": "/notes/dsa/graphs-i-traversal/word-ladder/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Relax every roll until nothing improves" time="O(n⁴ · 6)" space="O(n²)" >}}
<p><b>Idea.</b> Bellman-Ford style: repeatedly sweep all squares and lower dist[target] through any roll that gives a shorter count. Snakes can send you backwards, so one sweep isn't enough.</p>

<ol><li>dist[1] = 0, others ∞.</li><li>Sweep squares; for each roll, dist[jump[s + d]] = min(…, dist[s] + 1).</li><li>Repeat until a sweep changes nothing.</li></ol>

```swift
func snakesAndLadders(_ board: [[Int]]) -> Int {
    let last = board.count * board.count, jump = flatten(board)
    var dist = [Int](repeating: .max, count: last + 1)
    dist[1] = 0
    var changed = true
    while changed {  // relax every roll until stable
        changed = false
        for s in 1..<last where dist[s] != .max {
            for d in 1...6 where s + d <= last {
                let t = jump[s + d]
                if dist[s] + 1 < dist[t] {
                    dist[t] = dist[s] + 1; changed = true
                }
            }
        }
    }
    return dist[last] == .max ? -1 : dist[last]
}

func flatten(_ board: [[Int]]) -> [Int] {  // jump[s] = landing
    let n = board.count
    var jump = [Int](repeating: 0, count: n * n + 1)
    for s in 1...n * n {
        let row = (s - 1) / n  // counted from the bottom
        var col = (s - 1) % n
        if row % 2 == 1 { col = n - 1 - col }  // zigzag rows
        let v = board[n - 1 - row][col]
        jump[s] = v == -1 ? s : v
    }
    return jump
}
```

<p class="dsa-note">Correct, but each improvement may need another full sweep.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS over squares" time="O(n² · 6)" space="O(n²)" >}}
<p><b>Idea.</b> every roll costs 1, so BFS from square 1 reaches each square first by the fewest rolls. A square's neighbours are jump[s + 1 … s + 6].</p>

<ol><li>jump = flatten(board); dist[1] = 0.</li><li>Pop s; s == n² → dist.</li><li>For t in s + 1 … min(s + 6, n²): unvisited jump[t] → dist + 1.</li></ol>

```swift
func snakesAndLadders(_ board: [[Int]]) -> Int {
    let last = board.count * board.count, jump = flatten(board)
    var dist = [Int](repeating: -1, count: last + 1)
    dist[1] = 0
    var q = [1], head = 0
    while head < q.count {
        let s = q[head]; head += 1
        if s == last { return dist[s] }
        for t in s + 1...min(s + 6, last) {
            let dest = jump[t]  // forced snake or ladder
            if dist[dest] == -1 {
                dist[dest] = dist[s] + 1; q.append(dest)
            }
        }
    }
    return -1
}
```

<p class="dsa-note">Mark the destination after the jump, not the square you rolled onto.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Rolls</th><th>Squares reached</th><th>Note</th></tr></thead><tbody><tr><td>0</td><td>1</td><td></td></tr><tr><td>1</td><td>15 (via 2), 3 … 7</td><td>ladder at 2</td></tr><tr><td>2</td><td>13 (via 17), 8 … 21</td><td>snake at 17</td></tr><tr><td>3</td><td>35 (via 14), …</td><td>ladder at 14</td></tr><tr class="hit"><td>4</td><td>36</td><td>goal → 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Relax until stable</td><td>O(n⁴ · 6)</td><td>O(n²)</td><td>Shows why BFS works</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS</td><td>O(n² · 6)</td><td>O(n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Board game with dice and forced jumps → <b>BFS over positions</b> after mapping the board to a 1-D array.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Ladder straight to the end · snake right before the end · unreachable end → −1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1306 Jump Game III · <a href="/notes/dsa/graphs-i-traversal/open-the-lock/">#752 Open the Lock</a> · <a href="/notes/dsa/greedy/jump-game-vii/">#1871 Jump Game VII</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>flatten zigzag into jump[]; BFS: neighbours jump[s + 1 … s + 6].</p></div></div>
