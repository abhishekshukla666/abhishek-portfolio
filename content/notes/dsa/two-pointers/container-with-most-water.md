---
{
 "title": "Container With Most Water",
 "lc": 11,
 "difficulty": "Medium",
 "tags": [
  "Opposite ends",
  "Move the shorter"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 6,
 "technique": "Move the shorter wall",
 "description": "Vertical lines stand at each index with heights height[i]. Pick two lines that, with the x-axis, hold the most water: width × the shorter height.",
 "problem": [
  "Vertical lines stand at each index with heights <code>height[i]</code>. Pick two lines that, with the x-axis, hold the <b>most water</b>: width × the shorter height.",
  "Like holding a tarp between two poles: the shorter pole decides the height, so the only hope of doing better is to replace the shorter pole."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; 0 ≤ height[i] ≤ 10⁴."
 ],
 "example": "Input:  [1, 8, 6, 2, 5, 4, 8, 3, 7]\nOutput: 49   (lines 1 and 8: 7 × 7)\n\nInput:  [1, 1]\nOutput: 1",
 "exampleNote": "Width 7 (index 8 − 1) times min(8, 7) = 7.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Two Sum II - Input Array Is Sorted",
  "url": "/notes/dsa/two-pointers/two-sum-ii-input-array-is-sorted/"
 },
 "next": {
  "title": "3Sum",
  "url": "/notes/dsa/two-pointers/3sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every pair of lines" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> compute the area for every i &lt; j and keep the largest.</p>

<ol><li>Area = min(h[i], h[j]) × (j − i).</li><li>Track the maximum.</li></ol>

```swift
func maxArea(_ height: [Int]) -> Int {
    var best = 0
    for i in height.indices {
        for j in (i + 1)..<height.count {
            let area = min(height[i], height[j]) * (j - i)
            best = max(best, area)
        }
    }
    return best
}
```

<p class="dsa-note">5 × 10⁹ pairs at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two pointers, move the shorter line" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> start with the widest container. Every other container is narrower, so it can only win with a taller short side. Moving the taller line can't raise the minimum; moving the shorter one might.</p>

<ol><li>l = 0, r = n − 1; record the area.</li><li>Move whichever line is shorter.</li><li>Stop when they meet.</li></ol>

```swift
func maxArea(_ height: [Int]) -> Int {
    var l = 0, r = height.count - 1, best = 0
    while l < r {
        let area = min(height[l], height[r]) * (r - l)
        best = max(best, area)
        if height[l] < height[r] { l += 1 } else { r -= 1 }
    }
    return best
}
```

<p class="dsa-note">n − 1 steps in total.</p><p class="dsa-why"><b>Why discarding the shorter line is safe:</b> say height[l] ≤ height[r]. Any container using l with another line inside is narrower and still capped at height[l], so it's no bigger than the one just measured. l can never do better, so drop it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">height = <code>[1, 8, 6, 2, 5, 4, 8, 3, 7]</code></p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>l</th><th>r</th><th>Heights</th><th>Area</th><th>Best</th><th>Move</th></tr></thead><tbody><tr><td>0</td><td>8</td><td>1, 7</td><td>1 × 8 = 8</td><td>8</td><td>l (shorter)</td></tr><tr><td>1</td><td>8</td><td>8, 7</td><td>7 × 7 = 49</td><td>49</td><td>r</td></tr><tr><td>1</td><td>7</td><td>8, 3</td><td>3 × 6 = 18</td><td>49</td><td>r</td></tr><tr><td>1</td><td>6</td><td>8, 8</td><td>8 × 5 = 40</td><td>49</td><td>r (tie)</td></tr><tr class="hit"><td>1</td><td>5 … 2</td><td>8, 4 / 5 / 2 / 6</td><td>≤ 16</td><td>49 ✓</td><td>r each time</td></tr></tbody></table></div>

<p class="dsa-note">8 checks instead of 36; the answer is found on the second.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every pair</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Maximise something limited by the <b>smaller of two ends</b> times their distance → start wide, move the limiting end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Ties (move either one) · all heights equal → widest pair · zero heights · only two lines.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/trapping-rain-water/">#42 Trapping Rain Water</a> · <a href="/notes/dsa/stacks/largest-rectangle-in-histogram/">#84 Largest Rectangle in Histogram</a> · #2realised placeholder</p></div><div class="tk hue-green"><span class="num">In one line</span><p>l = 0, r = n − 1; area = min × width; move the shorter line. O(n), O(1).</p></div></div>
