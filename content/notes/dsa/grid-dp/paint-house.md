---
{
 "title": "Paint House",
 "lc": 256,
 "difficulty": "Medium",
 "tags": [
  "DP over rows",
  "Three states"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 9,
 "technique": "Best total ending in each colour",
 "description": "costs[i][k] is the cost to paint house i colour k (red, blue, green). Adjacent houses must differ. Return the minimum total cost.",
 "problem": [
  "costs[i][k] is the cost to paint house i colour k (red, blue, green). Adjacent houses must differ. Return the minimum total cost.",
  "Treat costs as an n × 3 grid where each step moves down to a different column. Keep the best total for each colour of the previous house: painting house i red costs its red price plus the cheaper of the other two colours before it."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; 1 ≤ costs[i][k] ≤ 20."
 ],
 "example": "[[17,2,17],[16,16,5],[14,3,19]] → 10\n[[7,6,2]] → 2",
 "exampleNote": "First: blue 2, green 5, blue 3.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Count Square Submatrices with All Ones",
  "url": "/notes/dsa/grid-dp/count-square-submatrices-with-all-ones/"
 },
 "next": {
  "title": "Maximum Number of Points with Cost",
  "url": "/notes/dsa/grid-dp/maximum-number-of-points-with-cost/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memo on (house, last colour)" time="O(n · 9)" space="O(n · 3)" >}}
<p><b>Idea.</b> f(i, last) = cheapest way to paint houses i… when house i − 1 had colour last.</p>

<ol><li>Past the end → 0.</li><li>Try each colour ≠ last.</li><li>Cache on (i, last).</li></ol>

```swift
func minCost(_ costs: [[Int]]) -> Int {
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ last: Int) -> Int {  // last = 3: none
        if i == costs.count { return 0 }
        if let v = memo[i * 4 + last] { return v }
        let v = (0..<3).filter { $0 != last }
            .map { costs[i][$0] + f(i + 1, $0) }.min()!
        memo[i * 4 + last] = v
        return v
    }
    return f(0, 3)
}
```

<p class="dsa-note">last = 3 means no previous house.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Three rolling totals" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> r, b, g = best total if the current house is red, blue, green. Each update uses the other two from before.</p>

<ol><li>Start at 0, 0, 0.</li><li>(r, b, g) = (x + min(b, g), y + min(r, g), z + min(r, b)).</li><li>Return min of the three.</li></ol>

```swift
func minCost(_ costs: [[Int]]) -> Int {
    var r = 0, b = 0, g = 0  // best total ending in each colour
    for c in costs {
        (r, b, g) = (c[0] + min(b, g), c[1] + min(r, g),
                     c[2] + min(r, b))
    }
    return min(r, b, g)
}
```

<p class="dsa-note">The tuple assignment reads all old values first.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[17,2,17],[16,16,5],[14,3,19]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>House</th><th>r</th><th>b</th><th>g</th></tr></thead><tbody><tr><td>0</td><td>17</td><td>2</td><td>17</td></tr><tr><td>1</td><td>16 + 2 = 18</td><td>16 + 17 = 33</td><td>5 + 2 = 7</td></tr><tr><td>2</td><td>14 + 7 = 21</td><td>3 + 7 = 10</td><td>19 + 18 = 37</td></tr><tr class="hit"><td></td><td></td><td>min = 10 ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo</td><td>O(9n)</td><td>O(3n)</td><td>From the recursion</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Three totals</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sequence of choices where <b>neighbours must differ</b> → best total per choice, rolled forward.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One house → cheapest colour · equal costs · n = 100.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#265 Paint House II · <a href="/notes/dsa/dp-foundations-and-1-d-dp/number-of-ways-to-paint-n-3-grid/">#1411 Ways to Paint N × 3 Grid</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/house-robber/">#198 House Robber</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>(r, b, g) = (x + min(b, g), y + min(r, g), z + min(r, b)).</p></div></div>
