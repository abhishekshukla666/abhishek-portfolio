---
{
 "title": "Candy",
 "lc": 135,
 "difficulty": "Hard",
 "tags": [
  "Greedy",
  "Two passes"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Hard greedy",
 "weight": 14,
 "technique": "Satisfy left neighbours, then right neighbours",
 "description": "Children stand in a line with ratings. Each gets at least one candy, and a child with a higher rating than a neighbour gets more than that neighbour. Retur",
 "problem": [
  "Children stand in a line with <code>ratings</code>. Each gets at least one candy, and a child with a higher rating than a neighbour gets more than that neighbour. Return the fewest candies.",
  "The two rules don't interfere if handled separately. A left-to-right pass fixes every \"higher than the left neighbour\" rule with the smallest counts. A right-to-left pass fixes the other side, taking the maximum so the first pass's work is kept."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 · 10⁴; 0 ≤ ratings[i] ≤ 2 · 10⁴."
 ],
 "example": "[1, 0, 2] → 5\n[1, 2, 2] → 4",
 "exampleNote": "Second: 1, 2, 1; equal ratings need nothing extra.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Maximum Score From Removing Substrings",
  "url": "/notes/dsa/greedy/maximum-score-from-removing-substrings/"
 },
 "next": {
  "title": "Minimum Number of Refueling Stops",
  "url": "/notes/dsa/greedy/minimum-number-of-refueling-stops/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Fix violations until nothing changes" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> start with one candy each and keep raising any child who breaks a rule, until a full sweep changes nothing.</p>

<ol><li>c = all 1.</li><li>Repeat: for each i, raise c[i] above a lower-rated neighbour that has as many or more.</li></ol>

```swift
func candy(_ ratings: [Int]) -> Int {
    let n = ratings.count
    var c = [Int](repeating: 1, count: n), changed = true
    while changed {
        changed = false
        for i in 0..<n {
            if i > 0, ratings[i] > ratings[i - 1], c[i] <= c[i - 1] {
                c[i] = c[i - 1] + 1; changed = true
            }
            if i < n - 1, ratings[i] > ratings[i + 1],
               c[i] <= c[i + 1] {
                c[i] = c[i + 1] + 1; changed = true
            }
        }
    }
    return c.reduce(0, +)
}
```

<p class="dsa-note">A long decreasing run needs n sweeps.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two passes" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> left pass: rising from the left gets one more than the left neighbour. Right pass: rising from the right needs one more than the right neighbour; keep the larger of the two.</p>

<ol><li>c = all 1.</li><li>Left to right: ratings[i] &gt; ratings[i − 1] → c[i] = c[i − 1] + 1.</li><li>Right to left: ratings[i] &gt; ratings[i + 1] → c[i] = max(c[i], c[i + 1] + 1).</li></ol>

```swift
func candy(_ ratings: [Int]) -> Int {
    let n = ratings.count
    var c = [Int](repeating: 1, count: n)
    for i in 1..<n where ratings[i] > ratings[i - 1] {
        c[i] = c[i - 1] + 1                 // beat the left
    }
    for i in stride(from: n - 2, through: 0, by: -1)
    where ratings[i] > ratings[i + 1] {
        c[i] = max(c[i], c[i + 1] + 1)      // beat the right too
    }
    return c.reduce(0, +)
}
```

<p class="dsa-note">A one-pass O(1)-space version counts up and down slopes; much harder to get right.</p><p class="dsa-why"><b>Why max in the second pass?</b> A peak must beat both neighbours. The left pass gave the left requirement; max adds the right one without breaking it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 3, 4, 5, 2] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>rating</th><th>After left pass</th><th>After right pass</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>1</td><td>1</td></tr><tr><td>1</td><td>3</td><td>2</td><td>2</td></tr><tr><td>2</td><td>4</td><td>3</td><td>3</td></tr><tr><td>3</td><td>5</td><td>4</td><td>max(4, 2) = 4</td></tr><tr><td>4</td><td>2</td><td>1</td><td>1</td></tr><tr class="hit"><td>sum</td><td>—</td><td>—</td><td>11 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Relax until stable</td><td>O(n²)</td><td>O(n)</td><td>To see the rules</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two passes</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Constraints from <b>both neighbours</b> in a line → one pass per direction, combine with max.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal neighbours impose nothing · single child → 1 · strictly decreasing line → n(n + 1)/2.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/trapping-rain-water/">#42 Trapping Rain Water</a> · <a href="/notes/dsa/prefix-sum/product-of-array-except-self/">#238 Product of Array Except Self</a> · #2909 Minimum Sum of Mountain Triplets II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Left pass +1 over a lower left; right pass max(c[i], c[i + 1] + 1) over a lower right; sum.</p></div></div>
