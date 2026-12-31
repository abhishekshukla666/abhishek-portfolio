---
{
 "title": "Maximum Matrix Sum",
 "lc": 1975,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Parity"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Local choice",
 "weight": 12,
 "technique": "Only the parity of negatives matters",
 "description": "You may multiply any two adjacent cells by −1, any number of times. Return the largest possible sum of the matrix.",
 "problem": [
  "You may multiply any two adjacent cells by −1, any number of times. Return the largest possible sum of the matrix.",
  "Flipping a path of adjacent pairs moves a minus sign anywhere, and two minus signs cancel when they meet. So every negative can be removed in pairs. If the count of negatives is odd, one minus sign must stay: put it on the cell with the smallest absolute value."
 ],
 "constraints": [
  "2 ≤ n ≤ 250; −10⁵ ≤ matrix[i][j] ≤ 10⁵."
 ],
 "example": "[[1, −1], [−1, 1]] → 4\n[[1, 2, 3], [−1, −2, −3], [1, 2, 3]] → 16",
 "exampleNote": "Second: three negatives; the leftover minus goes on a 1, so 18 − 2 = 16.",
 "approachCount": 2,
 "best": {
  "time": "O(N)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Swap",
  "url": "/notes/dsa/greedy/maximum-swap/"
 },
 "next": {
  "title": "Maximum Score From Removing Substrings",
  "url": "/notes/dsa/greedy/maximum-score-from-removing-substrings/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort absolute values" time="O(N log N), N = n²" space="O(N)" >}}
<p><b>Idea.</b> sum of absolute values, minus twice the smallest absolute value if the number of negatives is odd.</p>

<ol><li>Collect absolute values; count negatives.</li><li>Sort to find the smallest.</li><li>Odd count → subtract 2 · smallest.</li></ol>

```swift
func maxMatrixSum(_ matrix: [[Int]]) -> Int {
    let flat = matrix.flatMap { $0 }
    let negatives = flat.filter { $0 < 0 }.count
    let abs = flat.map { Swift.abs($0) }.sorted()
    let total = abs.reduce(0, +)
    return negatives % 2 == 0 ? total : total - 2 * abs[0]
}
```

<p class="dsa-note">The sort only finds a minimum; one pass is enough.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One pass: total, negative count, smallest |x|" time="O(N)" space="O(1)" >}}
<p><b>Idea.</b> the same rule, gathered in a single scan.</p>

<ol><li>total += |x|; count x &lt; 0; track min |x|.</li><li>Even → total; odd → total − 2 · min.</li></ol>

```swift
func maxMatrixSum(_ matrix: [[Int]]) -> Int {
    var total = 0, negatives = 0, smallest = Int.max
    for row in matrix {
        for x in row {
            total += abs(x)
            if x < 0 { negatives += 1 }
            smallest = min(smallest, abs(x))
        }
    }
    return negatives % 2 == 0 ? total : total - 2 * smallest
}
```

<p class="dsa-note">A zero makes the leftover minus free (min |x| = 0).</p><p class="dsa-why"><b>Why can a minus sign move anywhere?</b> Flipping (a, b) then (b, c) changes a and c and leaves b as it was: the sign hops two cells along any path.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1, 2, 3], [−1, −2, −3], [1, 2, 3]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Value</th><th>Result</th></tr></thead><tbody><tr><td>sum of |x|</td><td>18</td></tr><tr><td>negatives</td><td>3 (odd)</td></tr><tr><td>smallest |x|</td><td>1</td></tr><tr class="hit"><td>answer</td><td>18 − 2 = 16 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort</td><td>O(N log N)</td><td>O(N)</td><td>Not needed</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One pass</td><td>O(N)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>An operation that flips signs <b>in pairs</b> → only the parity of negatives matters; leave one minus on the smallest value if odd.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>A zero anywhere → total of |x| · all negative with even count → all positive · large sums fit in Int.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1005 Maximize Sum Of Array After K Negations · #2499 Minimum Total Cost to Make Arrays Unequal · <a href="/notes/dsa/kadanes-algorithm/maximum-subarray/">#53 Maximum Subarray</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>total = Σ|x|; odd number of negatives → subtract 2 · min |x|.</p></div></div>
