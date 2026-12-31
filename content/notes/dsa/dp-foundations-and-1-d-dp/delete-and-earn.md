---
{
 "title": "Delete and Earn",
 "lc": 740,
 "difficulty": "Medium",
 "tags": [
  "1-D DP",
  "Reduction to House Robber"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "Linear recurrences",
 "weight": 6,
 "technique": "Taking value v forbids v − 1 and v + 1: House Robber over values",
 "description": "Pick nums[i] to earn its value; every element equal to nums[i] − 1 or nums[i] + 1 is then deleted. Repeat as long as you like. Return the maximum points.",
 "problem": [
  "Pick nums[i] to earn its value; every element equal to nums[i] − 1 or nums[i] + 1 is then deleted. Repeat as long as you like. Return the maximum points.",
  "If you take one copy of v you might as well take all of them (v · count). Taking v rules out v − 1 and v + 1, exactly like neighbouring houses. So group by value and run House Robber over the values in order."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 · 10⁴; 1 ≤ nums[i] ≤ 10⁴."
 ],
 "example": "[3, 4, 2] → 6\n[2, 2, 3, 3, 3, 4] → 9",
 "exampleNote": "Second: take all three 3s; the 2s and the 4 are deleted.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "House Robber II",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/house-robber-ii/"
 },
 "next": {
  "title": "Decode Ways",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/decode-ways/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Points per value + House Robber" time="O(n + max)" space="O(max)" >}}
<p><b>Idea.</b> points[v] = v · (copies of v). Values v and v + 1 are adjacent houses.</p>

<ol><li>points[x] += x for each x.</li><li>Two-variable House Robber over points.</li></ol>

```swift
func deleteAndEarn(_ nums: [Int]) -> Int {
    var points = [Int](repeating: 0, count: nums.max()! + 1)
    for x in nums { points[x] += x }  // take every copy of x
    var prev = 0, cur = 0  // House Robber over values
    for p in points { (prev, cur) = (cur, max(cur, prev + p)) }
    return cur
}
```

<p class="dsa-note">The array size depends on the largest value (≤ 10⁴ here).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sorted distinct values, take or skip" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> walk the distinct values in order. If v follows v − 1 directly, taking v requires skipping v − 1; after a gap, v can be taken on top of the best so far.</p>

<ol><li>Count values.</li><li>take = (v == prev + 1 ? skip : best) + v · count; skip = best.</li><li>Answer max(take, skip).</li></ol>

```swift
func deleteAndEarn(_ nums: [Int]) -> Int {
    var count: [Int: Int] = [:]
    for x in nums { count[x, default: 0] += 1 }
    var take = 0, skip = 0, prev = Int.min
    for v in count.keys.sorted() {
        let gain = v * count[v]!, best = max(take, skip)
        take = (v == prev + 1 ? skip : best) + gain  // v − 1 blocks v
        skip = best
        prev = v
    }
    return max(take, skip)
}
```

<p class="dsa-note">Works even when values are huge or sparse.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[2, 2, 3, 3, 3, 4] · approach 1 (points 0 0 4 9 4)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Value</th><th>points</th><th>prev</th><th>cur</th></tr></thead><tbody><tr><td>0, 1</td><td>0</td><td>0</td><td>0</td></tr><tr><td>2</td><td>4</td><td>0</td><td>4</td></tr><tr><td>3</td><td>9</td><td>4</td><td>9</td></tr><tr class="hit"><td>4</td><td>4</td><td>9</td><td>max(9, 4 + 4) = 9 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Value array</td><td>O(n + max)</td><td>O(max)</td><td>Default for small values</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sorted distinct</td><td>O(n log n)</td><td>O(n)</td><td>Large or sparse values</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Choosing x <b>removes x ± 1</b> → aggregate by value, then House Robber over the value line.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal values · consecutive run · single element.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/house-robber/">#198 House Robber</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/house-robber-ii/">#213 House Robber II</a> · #2320 Count Number of Ways to Place Houses</p></div><div class="tk hue-green"><span class="num">In one line</span><p>points[v] = v · count; House Robber over points.</p></div></div>
