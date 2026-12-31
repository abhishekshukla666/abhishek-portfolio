---
{
 "title": "Flood Fill",
 "lc": 733,
 "difficulty": "Easy",
 "tags": [
  "Grid DFS",
  "BFS"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Grid DFS",
 "weight": 1,
 "technique": "Recolour the connected same-colour region",
 "description": "Starting from image[sr][sc], recolour that pixel and every pixel connected to it (up, down, left, right) that has the same original colour. Return the imag",
 "problem": [
  "Starting from image[sr][sc], recolour that pixel and every pixel connected to it (up, down, left, right) that has the same original colour. Return the image.",
  "This is the paint-bucket tool. Spread from the start to neighbours with the old colour; painting a pixel also marks it as visited, so no separate visited set is needed. The one trap: if the new colour equals the old one, painting marks nothing and the search never stops."
 ],
 "constraints": [
  "1 ≤ m, n ≤ 50; colours are 0 … 2¹⁶ − 1."
 ],
 "example": "image = [[1, 1, 1],\n         [1, 1, 0],\n         [1, 0, 1]]\nsr = 1, sc = 1, color = 2\n→ [[2, 2, 2],\n   [2, 2, 0],\n   [2, 0, 1]]",
 "exampleNote": "The bottom-right 1 isn't connected to the centre.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(m · n)"
 },
 "prev": null,
 "next": {
  "title": "Number of Islands",
  "url": "/notes/dsa/graphs-i-traversal/number-of-islands/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursive DFS" time="O(m · n)" space="O(m · n) stack" >}}
<p><b>Idea.</b> paint the pixel if it's in bounds and still the old colour, then recurse in four directions.</p>

<ol><li>old == color → return unchanged.</li><li>fill(r, c): out of bounds or not old → stop.</li><li>Paint; recurse on the four neighbours.</li></ol>

```swift
func floodFill(_ image: [[Int]], _ sr: Int, _ sc: Int,
               _ color: Int) -> [[Int]] {
    var img = image
    let old = img[sr][sc], m = img.count, n = img[0].count
    guard old != color else { return img }  // would loop forever
    func fill(_ r: Int, _ c: Int) {
        guard r >= 0, r < m, c >= 0, c < n,
              img[r][c] == old else { return }
        img[r][c] = color  // painting marks it visited
        fill(r + 1, c); fill(r - 1, c)
        fill(r, c + 1); fill(r, c - 1)
    }
    fill(sr, sc)
    return img
}
```

<p class="dsa-note">Recursion depth can reach m · n on a snake-shaped region.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS with a queue" time="O(m · n)" space="O(m · n)" >}}
<p><b>Idea.</b> the same spread, level by level. Paint a pixel when it's queued so it can't be queued twice.</p>

<ol><li>Paint the start; queue it.</li><li>Pop; for each neighbour with the old colour: paint, queue.</li></ol>

```swift
func floodFill(_ image: [[Int]], _ sr: Int, _ sc: Int,
               _ color: Int) -> [[Int]] {
    var img = image
    let old = img[sr][sc], m = img.count, n = img[0].count
    guard old != color else { return img }
    img[sr][sc] = color
    var q = [(sr, sc)], head = 0
    while head < q.count {
        let (r, c) = q[head]; head += 1
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n, img[nr][nc] == old {
                img[nr][nc] = color; q.append((nr, nc))
            }
        }
    }
    return img
}
```

<p class="dsa-note">No recursion, so no stack-depth risk.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>Painted neighbours</th><th>Queue after</th></tr></thead><tbody><tr><td>(1, 1)</td><td>(2, 1)? 0 no · (0, 1) (1, 0)</td><td>(0, 1) (1, 0)</td></tr><tr><td>(0, 1)</td><td>(0, 0) (0, 2)</td><td>(1, 0) (0, 0) (0, 2)</td></tr><tr><td>(1, 0)</td><td>(2, 0)</td><td>(0, 0) (0, 2) (2, 0)</td></tr><tr class="hit"><td>rest</td><td>none</td><td>done ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursive DFS</td><td>O(mn)</td><td>O(mn) stack</td><td>Shortest code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS</td><td>O(mn)</td><td>O(mn)</td><td>No recursion</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Change everything connected to this cell" → <b>flood fill</b> (DFS/BFS), marking by overwriting.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>New colour equals old colour · 1 × 1 image · whole image one colour.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/number-of-islands/">#200 Number of Islands</a> · <a href="/notes/dsa/graphs-i-traversal/surrounded-regions/">#130 Surrounded Regions</a> · #463 Island Perimeter</p></div><div class="tk hue-green"><span class="num">In one line</span><p>old == color → return; paint then spread to 4 neighbours with the old colour.</p></div></div>
