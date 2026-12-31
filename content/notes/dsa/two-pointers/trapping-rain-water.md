---
{
 "title": "Trapping Rain Water",
 "lc": 42,
 "difficulty": "Hard",
 "tags": [
  "Opposite ends",
  "Running max"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 11,
 "technique": "Lower side's max decides",
 "description": "Bars of width 1 have heights height[i]. How much rain water is trapped between them?",
 "problem": [
  "Bars of width 1 have heights <code>height[i]</code>. How much rain water is trapped between them?",
  "Water at a spot rises to the lower of the tallest wall on its left and the tallest wall on its right, like a valley between two hills."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 × 10⁴; 0 ≤ height[i] ≤ 10⁵."
 ],
 "example": "Input:  [0,1,0,2,1,0,1,3,2,1,2,1]\nOutput: 6\n\nInput:  [4, 2, 0, 3, 2, 5]\nOutput: 9",
 "exampleNote": "Water at i = min(max left, max right) − height[i].",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Valid Triangle Number",
  "url": "/notes/dsa/two-pointers/valid-triangle-number/"
 },
 "next": {
  "title": "Move Zeroes",
  "url": "/notes/dsa/two-pointers/move-zeroes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan both sides for every bar" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each i, find the tallest bar on its left and on its right (including itself); the water is the lower one minus height[i].</p>

<ol><li>leftMax = max of height[0…i].</li><li>rightMax = max of height[i…].</li><li>Add min − height[i].</li></ol>

```swift
func trap(_ height: [Int]) -> Int {
    var water = 0
    for i in height.indices {
        let leftMax = height[...i].max()!
        let rightMax = height[i...].max()!
        water += min(leftMax, rightMax) - height[i]
    }
    return water
}
```

<p class="dsa-note">Recomputes the maxima for every bar.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix and suffix maxima" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> precompute leftMax[i] in one pass from the left and rightMax[i] in one pass from the right; then apply the formula.</p>

<ol><li>leftMax[i] = max(leftMax[i − 1], h[i]).</li><li>rightMax[i] = max(rightMax[i + 1], h[i]).</li><li>Sum min − h[i].</li></ol>

```swift
func trap(_ height: [Int]) -> Int {
    let n = height.count
    var leftMax = height, rightMax = height
    for i in 1..<n {
        leftMax[i] = max(leftMax[i - 1], height[i])
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        rightMax[i] = max(rightMax[i + 1], height[i])
    }
    var water = 0
    for i in 0..<n {
        water += min(leftMax[i], rightMax[i]) - height[i]
    }
    return water
}
```

<p class="dsa-note">Three linear passes.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two pointers with running maxima" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> if height[l] &lt; height[r], the right side already has a wall taller than height[l], so the water at l depends only on leftMax. Settle l and move it; otherwise settle r.</p>

<ol><li>Lower side moves.</li><li>Update that side's max.</li><li>Add max − height at that spot.</li></ol>

```swift
func trap(_ height: [Int]) -> Int {
    var l = 0, r = height.count - 1
    var leftMax = 0, rightMax = 0, water = 0
    while l < r {
        if height[l] < height[r] {
            leftMax = max(leftMax, height[l])
            water += leftMax - height[l]
            l += 1
        } else {
            rightMax = max(rightMax, height[r])
            water += rightMax - height[r]
            r -= 1
        }
    }
    return water
}
```

<p class="dsa-note">One pass, two variables.</p><p class="dsa-why"><b>Why leftMax alone is enough:</b> when height[l] &lt; height[r], the real right maximum for l is at least height[r] &gt; height[l]. leftMax ≤ max seen on the left, which is &lt; height[r] or we'd have moved r instead, so min(leftMax, rightMax) = leftMax. <b>Alternative:</b> a monotonic stack fills water layer by layer.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">height = <code>[4, 2, 0, 3, 2, 5]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Side</th><th>Index</th><th>Height</th><th>leftMax</th><th>Water here</th><th>Total</th></tr></thead><tbody><tr><td>l</td><td>0</td><td>4</td><td>4</td><td>0</td><td>0</td></tr><tr><td>l</td><td>1</td><td>2</td><td>4</td><td>2</td><td>2</td></tr><tr><td>l</td><td>2</td><td>0</td><td>4</td><td>4</td><td>6</td></tr><tr><td>l</td><td>3</td><td>3</td><td>4</td><td>1</td><td>7</td></tr><tr class="hit"><td>l</td><td>4</td><td>2</td><td>4</td><td>2</td><td>9 ✓</td></tr></tbody></table></div>

<p class="dsa-note">height[r] = 5 is taller than everything on the left, so l does all the moving.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan both sides</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix / suffix max</td><td>O(n)</td><td>O(n)</td><td>Clear and safe</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A value at i depends on the <b>max to its left and right</b> → prefix/suffix arrays, or two pointers moving the lower side.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Fewer than 3 bars → 0 · strictly increasing or decreasing → 0 · flat plateaus · one huge wall in the middle.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/container-with-most-water/">#11 Container With Most Water</a> · #407 Trapping Rain Water II · <a href="/notes/dsa/stacks/largest-rectangle-in-histogram/">#84 Largest Rectangle in Histogram</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Move the lower side; update its max; add max − height. O(n), O(1).</p></div></div>
