---
{
 "title": "Best Sightseeing Pair",
 "lc": 1014,
 "difficulty": "Medium",
 "tags": [
  "Split the score",
  "Best so far"
 ],
 "chapter": "Kadane's Algorithm",
 "chapterNum": "07",
 "chapterSlug": "kadanes-algorithm",
 "hue": "teal",
 "subtopic": "Classic kadane",
 "weight": 4,
 "technique": "(v[i] + i) + (v[j] − j)",
 "description": "For i values[i] + values[j] + i − j. Return the best score.",
 "problem": [
  "For i &lt; j, a pair scores <code>values[i] + values[j] + i − j</code>. Return the best score.",
  "Split the score into a part that depends only on i, values[i] + i, and a part that depends only on j, values[j] − j. Walk j left to right, carrying the best i-part seen so far."
 ],
 "constraints": [
  "2 ≤ n ≤ 5 × 10⁴; 1 ≤ values[i] ≤ 1000."
 ],
 "example": "[8, 1, 5, 2, 6] → 11\n  (i = 0, j = 2: 8 + 5 + 0 − 2)\n[1, 2] → 2",
 "exampleNote": "Distance costs one point per step.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Best Time to Buy and Sell Stock II",
  "url": "/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock-ii/"
 },
 "next": {
  "title": "Maximum Product Subarray",
  "url": "/notes/dsa/kadanes-algorithm/maximum-product-subarray/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> score every i &lt; j.</p>

<ol><li>Two loops; keep the max.</li></ol>

```swift
func maxScoreSightseeingPair(_ values: [Int]) -> Int {
    var best = Int.min
    for i in values.indices {
        for j in (i + 1)..<values.count {
            best = max(best, values[i] + values[j] + i - j)
        }
    }
    return best
}
```

<p class="dsa-note">1.25 × 10⁹ pairs at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Best i-part as a prefix array" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> bestI[k] = max of values[i] + i over i ≤ k. For each j, pair values[j] − j with bestI[j − 1].</p>

<ol><li>Prefix maximum of values[i] + i.</li><li>best = max over j of bestI[j − 1] + values[j] − j.</li></ol>

```swift
func maxScoreSightseeingPair(_ values: [Int]) -> Int {
    let n = values.count
    var bestI = [Int](repeating: 0, count: n)
    bestI[0] = values[0]
    for i in 1..<n { bestI[i] = max(bestI[i - 1], values[i] + i) }
    var best = Int.min
    for j in 1..<n {
        best = max(best, bestI[j - 1] + values[j] - j)
    }
    return best
}
```

<p class="dsa-note">Makes the split explicit.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One pass, carry the best i-part" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the same idea with one variable: score j against the best i-part so far, then let j become a candidate i.</p>

<ol><li>best = max(best, bestI + values[j] − j).</li><li>bestI = max(bestI, values[j] + j).</li></ol>

```swift
func maxScoreSightseeingPair(_ values: [Int]) -> Int {
    var bestI = values[0]  // max of values[i] + i so far
    var best = Int.min
    for j in 1..<values.count {
        best = max(best, bestI + values[j] - j)
        bestI = max(bestI, values[j] + j)
    }
    return best
}
```

<p class="dsa-note">Score first, then update: i must be strictly before j.</p><p class="dsa-why"><b>Why is this in Kadane?</b> Same shape: one pass, carrying the best "left part" so far. Best Time to Buy and Sell Stock is the same trick with min price as the left part.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">values = <code>[8, 1, 5, 2, 6]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>j</th><th>values[j] − j</th><th>bestI</th><th>Score</th><th>best</th></tr></thead><tbody><tr><td>1</td><td>0</td><td>8</td><td>8</td><td>8</td></tr><tr><td>2</td><td>3</td><td>8</td><td>11</td><td>11</td></tr><tr><td>3</td><td>−1</td><td>8</td><td>7</td><td>11</td></tr><tr class="hit"><td>4</td><td>2</td><td>8</td><td>10</td><td>11 ✓</td></tr></tbody></table></div>

<p class="dsa-note">values[0] + 0 = 8 stays the best i-part throughout.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every pair</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix max array</td><td>O(n)</td><td>O(n)</td><td>Shows the split</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Carry best i-part</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Score of a pair i &lt; j that <b>splits into f(i) + g(j)</b> → carry the best f(i) while scanning j.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 2 · equal values · the best i isn't always the largest value (distance matters).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/best-time-to-buy-and-sell-stock/">#121 Best Time to Buy and Sell Stock</a> · #1131 Maximum of Absolute Value Expression · #2016 Maximum Difference Between Increasing Elements</p></div><div class="tk hue-green"><span class="num">In one line</span><p>best = max(best, bestI + v[j] − j); bestI = max(bestI, v[j] + j). O(n), O(1).</p></div></div>
