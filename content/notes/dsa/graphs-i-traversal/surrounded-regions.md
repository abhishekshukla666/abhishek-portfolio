---
{
 "title": "Surrounded Regions",
 "lc": 130,
 "difficulty": "Medium",
 "tags": [
  "Grid DFS",
  "Border flood"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Grid DFS",
 "weight": 4,
 "technique": "Protect O's connected to the border; capture the rest",
 "description": "board has \"X\" and \"O\". Capture every region of O's that is completely surrounded by X's by flipping it to X, in place. A region touching the border is not ",
 "problem": [
  "board has \"X\" and \"O\". Capture every region of O's that is completely surrounded by X's by flipping it to X, in place. A region touching the border is not surrounded.",
  "Same idea as Number of Enclaves: the O's that survive are exactly those connected to an edge. Mark those first, then flip every unmarked O."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 200; modify board in place."
 ],
 "example": "X X X X        X X X X\nX O O X   →   X X X X\nX X O X        X X X X\nX O X X        X O X X",
 "exampleNote": "The bottom O touches the edge, so it stays.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n) stack"
 },
 "prev": {
  "title": "Number of Enclaves",
  "url": "/notes/dsa/graphs-i-traversal/number-of-enclaves/"
 },
 "next": {
  "title": "Pacific Atlantic Water Flow",
  "url": "/notes/dsa/graphs-i-traversal/pacific-atlantic-water-flow/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS each region, flip if it never touches the edge" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> collect each region of O's with a queue, noting whether any cell lies on the border. If not, flip all of them.</p>

<ol><li>Unseen O → BFS its region, mark seen.</li><li>Track edge = touches the border.</li><li>!edge → every queued cell becomes X.</li></ol>

```swift
func solve(_ board: inout [[Character]]) {
    let m = board.count, n = board[0].count
    var seen = [[Bool]](repeating: [Bool](repeating: false,
                                          count: n), count: m)
    for sr in 0..<m {
        for sc in 0..<n where board[sr][sc] == "O" && !seen[sr][sc] {
            seen[sr][sc] = true
            var q = [(sr, sc)], head = 0, edge = false
            while head < q.count {
                let (r, c) = q[head]; head += 1
                if r == 0 || c == 0 || r == m - 1 || c == n - 1 {
                    edge = true
                }
                for (dr, dc) in dirs {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < m, nc >= 0, nc < n,
                       board[nr][nc] == "O", !seen[nr][nc] {
                        seen[nr][nc] = true; q.append((nr, nc))
                    }
                }
            }
            if !edge { for (r, c) in q { board[r][c] = "X" } }
        }
    }
}
```

<p class="dsa-note">Needs a seen grid because survivors keep their O.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Mark from the border, then flip" time="O(m · n)" space="O(m · n) stack" >}}
<p><b>Idea.</b> turn every O reachable from an edge into a temporary "#". Afterwards, remaining O's are captured (→ X) and # goes back to O.</p>

<ol><li>mark(r, c) on every border cell: O → #, recurse.</li><li>Final pass: # → O, everything else → X.</li></ol>

```swift
func solve(_ board: inout [[Character]]) {
    let m = board.count, n = board[0].count
    func mark(_ r: Int, _ c: Int) {  // safe: connected to the edge
        guard r >= 0, r < m, c >= 0, c < n,
              board[r][c] == "O" else { return }
        board[r][c] = "#"
        mark(r + 1, c); mark(r - 1, c)
        mark(r, c + 1); mark(r, c - 1)
    }
    for r in 0..<m { mark(r, 0); mark(r, n - 1) }
    for c in 0..<n { mark(0, c); mark(m - 1, c) }
    for r in 0..<m {
        for c in 0..<n {
            board[r][c] = board[r][c] == "#" ? "O" : "X"
        }
    }
}
```

<p class="dsa-note">The temporary marker replaces a seen grid.</p><p class="dsa-why"><b>Swift note:</b> a nested func may read and write an <code>inout</code> parameter as long as it doesn't escape, which is why <code>mark</code> can change <code>board</code> directly.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Board (rows)</th><th>Note</th></tr></thead><tbody><tr><td>border marks</td><td class=mono>XXXX / XOOX / XXOX / X#XX</td><td class=mono>only (3, 1) is reachable</td></tr><tr class="hit"><td>final pass</td><td class=mono>XXXX / XXXX / XXXX / XOXX</td><td class=mono># → O, O → X ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS + edge flag</td><td>O(mn)</td><td>O(mn)</td><td>No marker value</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Mark from border</td><td>O(mn)</td><td>O(mn) stack</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Surrounded / enclosed" regions → find the <b>escapees from the border</b> first; everything else is captured.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Board of one row · all O · O's only on the border.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/number-of-enclaves/">#1020 Number of Enclaves</a> · #1254 Number of Closed Islands · <a href="/notes/dsa/graphs-i-traversal/number-of-islands/">#200 Number of Islands</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>border O's → #; then # → O, other O → X.</p></div></div>
