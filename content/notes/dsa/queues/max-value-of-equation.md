---
{
 "title": "Max Value of Equation",
 "lc": 1499,
 "difficulty": "Hard",
 "tags": [
  "Monotonic deque",
  "Sliding window",
  "Rewrite"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Monotonic deque",
 "weight": 16,
 "technique": "(yᵢ − xᵢ) + (yⱼ + xⱼ)",
 "description": "Points are sorted by x. Return the maximum of yᵢ + yⱼ + |xᵢ − xⱼ| over pairs i < j with xⱼ − xᵢ ≤ k.",
 "problem": [
  "Points are sorted by x. Return the maximum of yᵢ + yⱼ + |xᵢ − xⱼ| over pairs i &lt; j with xⱼ − xᵢ ≤ k.",
  "Since xⱼ ≥ xᵢ, the value is (yᵢ − xᵢ) + (yⱼ + xⱼ). For each j, you want the largest yᵢ − xᵢ among points within distance k behind it: a sliding window maximum."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; at least one valid pair exists.",
  "x strictly increasing."
 ],
 "example": "[[1,3],[2,0],[5,10],[6,-10]]\nk = 1 → 4\n[[0,0],[3,0],[9,2]], k = 3 → 3",
 "exampleNote": "First: points 1 and 2 give 3 + 0 + 1 = 4.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Shortest Subarray with Sum at Least K",
  "url": "/notes/dsa/queues/shortest-subarray-with-sum-at-least-k/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Pairs within distance k" time="O(n · w)" space="O(1)" >}}
<p><b>Idea.</b> for each j, look back while xⱼ − xᵢ ≤ k.</p>

<ol><li>Scan i = j − 1 down; stop when too far.</li><li>Track the best value.</li></ol>

```swift
func findMaxValueOfEquation(_ points: [[Int]],
                            _ k: Int) -> Int {
    var best = Int.min
    for j in points.indices {
        for i in stride(from: j - 1, through: 0, by: -1) {
            let dx = points[j][0] - points[i][0]
            if dx > k { break }
            best = max(best, points[i][1] + points[j][1] + dx)
        }
    }
    return best
}
```

<p class="dsa-note">w = points within k: up to n.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Deque of the best yᵢ − xᵢ in range" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep indices with decreasing yᵢ − xᵢ. For each j: drop fronts more than k behind; the front gives the best partner; then insert j, removing worse values from the back.</p>

<ol><li>Pop front while xⱼ − x_front &gt; k.</li><li>Front exists → best = max(best, y − x of front + yⱼ + xⱼ).</li><li>Pop back while its y − x ≤ yⱼ − xⱼ; push j.</li></ol>

```swift
func findMaxValueOfEquation(_ points: [[Int]],
                            _ k: Int) -> Int {
    func key(_ i: Int) -> Int { points[i][1] - points[i][0] }
    var q: [Int] = [], head = 0, best = Int.min  // key falling
    for (j, p) in points.enumerated() {
        let xj = p[0], yj = p[1]
        while q.count > head && xj - points[q[head]][0] > k {
            head += 1  // too far behind
        }
        if q.count > head { best = max(best, key(q[head]) + yj + xj) }
        while q.count > head && key(q.last!) <= yj - xj {
            q.removeLast()
        }
        q.append(j)
    }
    return best
}
```

<p class="dsa-note">Query before inserting j, because i must be strictly before j.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[[1,3],[2,0],[5,10],[6,−10]]</code>, k = 1 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>j (x, y)</th><th>Front (y − x)</th><th>Value</th><th>best</th></tr></thead><tbody><tr><td>0 (1, 3)</td><td>none</td><td></td><td>−∞</td></tr><tr class="hit"><td>1 (2, 0)</td><td>0 (2)</td><td>2 + 0 + 2 = 4</td><td>4</td></tr><tr><td>2 (5, 10)</td><td>all too far</td><td></td><td>4</td></tr><tr><td>3 (6, −10)</td><td>2 (5)</td><td>5 − 10 + 6 = 1</td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Look back</td><td>O(n · w)</td><td>O(1)</td><td>Small windows</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Deque</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Maximise f(i) + g(j) with j − i limited → <b>sliding window max of f</b> (deque).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Only one valid pair · equal keys · large negative y.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/sliding-window-maximum/">#239 Sliding Window Maximum</a> · <a href="/notes/dsa/queues/shortest-subarray-with-sum-at-least-k/">#862 Shortest Subarray with Sum at Least K</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/constrained-subsequence-sum/">#1425 Constrained Subsequence Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Value = (yᵢ − xᵢ) + (yⱼ + xⱼ); deque max of yᵢ − xᵢ within k; query, then insert j.</p></div></div>
