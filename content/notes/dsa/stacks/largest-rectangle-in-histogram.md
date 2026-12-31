---
{
 "title": "Largest Rectangle in Histogram",
 "lc": 84,
 "difficulty": "Hard",
 "tags": [
  "Monotonic stack",
  "Boundaries"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 37,
 "technique": "When a bar is popped, its width is known",
 "description": "Bars of width 1 with the given heights. Return the area of the largest rectangle inside the histogram.",
 "problem": [
  "Bars of width 1 with the given heights. Return the area of the largest rectangle inside the histogram.",
  "For each bar, the widest rectangle of its full height stretches left and right until a shorter bar. An increasing stack finds both edges at the moment the bar is popped."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ heights ≤ 10⁴."
 ],
 "example": "[2, 1, 5, 6, 2, 3] → 10\n[2, 4]             → 4",
 "exampleNote": "Bars 5 and 6 give height 5 × width 2.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Sum of Subarray Ranges",
  "url": "/notes/dsa/stacks/sum-of-subarray-ranges/"
 },
 "next": {
  "title": "Maximal Rectangle",
  "url": "/notes/dsa/stacks/maximal-rectangle/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every start, running minimum height" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each left edge, extend right; the height is the minimum so far.</p>

<ol><li>m = min(m, h[j]); best = max(best, m · (j − i + 1)).</li></ol>

```swift
func largestRectangleArea(_ heights: [Int]) -> Int {
    var best = 0
    for i in heights.indices {
        var m = heights[i]
        for j in i..<heights.count {
            m = min(m, heights[j])
            best = max(best, m * (j - i + 1))
        }
    }
    return best
}
```

<p class="dsa-note">10¹⁰ steps at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Previous and next smaller, two passes" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> left[i] = index of the previous shorter bar, right[i] = index of the next shorter bar. Bar i's rectangle is heights[i] · (right − left − 1).</p>

<ol><li>Pass 1: stack gives left[i].</li><li>Pass 2 (from the right): stack gives right[i].</li><li>Max over i.</li></ol>

```swift
func largestRectangleArea(_ heights: [Int]) -> Int {
    let n = heights.count
    var left = [Int](repeating: -1, count: n)
    var right = [Int](repeating: n, count: n)
    var stack: [Int] = []
    for i in 0..<n {
        while let t = stack.last, heights[t] >= heights[i] {
            stack.removeLast()
        }
        left[i] = stack.last ?? -1; stack.append(i)
    }
    stack.removeAll()
    for i in stride(from: n - 1, through: 0, by: -1) {
        while let t = stack.last, heights[t] >= heights[i] {
            stack.removeLast()
        }
        right[i] = stack.last ?? n; stack.append(i)
    }
    return (0..<n).map {
        heights[$0] * (right[$0] - left[$0] - 1)
    }.max()!
}
```

<p class="dsa-note">Clear, and the same arrays solve many related problems.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One pass with a 0 sentinel" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep an increasing stack. When a shorter bar arrives at i, the popped bar's right edge is i and its left edge is the new top. A 0-height bar at the end pops everything.</p>

<ol><li>h = heights[i], or 0 at i == n.</li><li>While heights[top] ≥ h: pop top; width = i − newTop − 1; best = max(best, heights[top] · width).</li><li>Push i.</li></ol>

```swift
func largestRectangleArea(_ heights: [Int]) -> Int {
    let n = heights.count
    var stack: [Int] = [], best = 0  // increasing heights
    for i in 0...n {
        let h = i < n ? heights[i] : 0  // sentinel flushes
        while let top = stack.last, heights[top] >= h {
            stack.removeLast()
            let left = stack.last ?? -1  // previous shorter bar
            best = max(best, heights[top] * (i - left - 1))
        }
        stack.append(i)
    }
    return best
}
```

<p class="dsa-note">Both edges come from the stack, so one pass is enough.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[2, 1, 5, 6, 2, 3]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i, h</th><th>Popped (height × width)</th><th>best</th><th>Stack</th></tr></thead><tbody><tr><td>1, 1</td><td class=mono>2 × 1</td><td class=mono>2</td><td class=mono>1</td></tr><tr><td>2, 5 / 3, 6</td><td class=mono></td><td class=mono>2</td><td class=mono>1 2 3</td></tr><tr class="hit"><td>4, 2</td><td class=mono>6 × 1, 5 × 2</td><td class=mono>10</td><td class=mono>1 4</td></tr><tr><td>5, 3</td><td class=mono></td><td class=mono>10</td><td class=mono>1 4 5</td></tr><tr><td>6, 0</td><td class=mono>3 × 1, 2 × 4, 1 × 6</td><td class=mono>10 ✓</td><td class=mono></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All starts</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Two passes</td><td>O(n)</td><td>O(n)</td><td>Reusable arrays</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One pass + sentinel</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Largest area / span where something is the minimum" → <b>increasing stack</b>; a pop knows both edges.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal · strictly increasing (flushed by the sentinel) · zeros.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/maximal-rectangle/">#85 Maximal Rectangle</a> · <a href="/notes/dsa/stacks/sum-of-subarray-minimums/">#907 Sum of Subarray Minimums</a> · #1793 Maximum Score of a Good Subarray</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sentinel 0; while heights[top] ≥ h: pop, area = heights[top] · (i − newTop − 1); push i.</p></div></div>
