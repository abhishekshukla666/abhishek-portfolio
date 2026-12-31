---
{
 "title": "Maximal Rectangle",
 "lc": 85,
 "difficulty": "Hard",
 "tags": [
  "Histogram",
  "Monotonic stack",
  "Matrix"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 38,
 "technique": "Each row is a histogram",
 "description": "A grid of \"0\" and \"1\". Return the area of the largest rectangle containing only 1s.",
 "problem": [
  "A grid of \"0\" and \"1\". Return the area of the largest rectangle containing only 1s.",
  "For each row, heights[c] = how many 1s stand in an unbroken column ending at this row. Then each row is Largest Rectangle in Histogram."
 ],
 "constraints": [
  "1 ≤ rows, cols ≤ 200."
 ],
 "example": "[\"10100\",\n \"10111\",\n \"11111\",\n \"10010\"] → 6",
 "exampleNote": "Rows 1–2, columns 2–4.",
 "approachCount": 2,
 "best": {
  "time": "O(m · n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Largest Rectangle in Histogram",
  "url": "/notes/dsa/stacks/largest-rectangle-in-histogram/"
 },
 "next": {
  "title": "Number of Visible People in a Queue",
  "url": "/notes/dsa/stacks/number-of-visible-people-in-a-queue/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Row histograms, each solved by brute force" time="O(m · n²)" space="O(n)" >}}
<p><b>Idea.</b> build heights row by row, then try every left edge with a running minimum.</p>

<ol><li>heights[c] = cell == 1 ? heights[c] + 1 : 0.</li><li>Histogram brute force per row.</li></ol>

```swift
func maximalRectangle(_ matrix: [[Character]]) -> Int {
    var heights = [Int](repeating: 0, count: matrix[0].count)
    var best = 0
    for row in matrix {
        for (c, ch) in row.enumerated() {
            heights[c] = ch == "1" ? heights[c] + 1 : 0
        }
        for i in heights.indices {  // histogram brute force
            var m = heights[i]
            for j in i..<heights.count {
                m = min(m, heights[j])
                best = max(best, m * (j - i + 1))
            }
        }
    }
    return best
}
```

<p class="dsa-note">200 · 200² = 8 · 10⁶: fine here, but the stack is cleaner.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Row histograms + the one-pass stack" time="O(m · n)" space="O(n)" >}}
<p><b>Idea.</b> same heights, but each row's histogram is solved in O(n) with the sentinel stack from #84.</p>

<ol><li>Update heights.</li><li>best = max(best, largestRectangleArea(heights)).</li></ol>

```swift
func maximalRectangle(_ matrix: [[Character]]) -> Int {
    func largest(_ h: [Int]) -> Int {  // #84, one pass
        var stack: [Int] = [], best = 0
        for i in 0...h.count {
            let x = i < h.count ? h[i] : 0
            while let top = stack.last, h[top] >= x {
                stack.removeLast()
                let left = stack.last ?? -1
                best = max(best, h[top] * (i - left - 1))
            }
            stack.append(i)
        }
        return best
    }
    var heights = [Int](repeating: 0, count: matrix[0].count)
    var best = 0
    for row in matrix {
        for (c, ch) in row.enumerated() {
            heights[c] = ch == "1" ? heights[c] + 1 : 0
        }
        best = max(best, largest(heights))
    }
    return best
}
```

<p class="dsa-note">Reduces a 2-D problem to m 1-D ones.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Row</th><th>heights</th><th>Largest in row</th></tr></thead><tbody><tr><td>0</td><td class=mono>1 0 1 0 0</td><td class=mono>1</td></tr><tr><td>1</td><td class=mono>2 0 2 1 1</td><td class=mono>3</td></tr><tr class="hit"><td>2</td><td class=mono>3 1 3 2 2</td><td class=mono>6 (2 × 3)</td></tr><tr><td>3</td><td class=mono>4 0 0 3 0</td><td class=mono>4 → 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Histogram brute</td><td>O(m · n²)</td><td>O(n)</td><td>Small grids</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Histogram stack</td><td>O(m · n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Largest all-1 rectangle in a grid → <b>heights per row</b> + Largest Rectangle in Histogram.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All zeros · single row or column · all ones.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/largest-rectangle-in-histogram/">#84 Largest Rectangle in Histogram</a> · <a href="/notes/dsa/grid-dp/maximal-square/">#221 Maximal Square</a> · #1504 Count Submatrices With All Ones</p></div><div class="tk hue-green"><span class="num">In one line</span><p>heights[c] = cell ? heights[c] + 1 : 0 per row; answer = max over rows of the histogram stack.</p></div></div>
