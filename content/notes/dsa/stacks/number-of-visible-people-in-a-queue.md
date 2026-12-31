---
{
 "title": "Number of Visible People in a Queue",
 "lc": 1944,
 "difficulty": "Hard",
 "tags": [
  "Monotonic stack",
  "Scan from right"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 39,
 "technique": "Count the pops, plus one taller",
 "description": "People stand in a line looking right; heights are distinct. Person i sees j > i if everyone between them is shorter than both. Return how many people each ",
 "problem": [
  "People stand in a line looking right; heights are distinct. Person i sees j &gt; i if everyone between them is shorter than both. Return how many people each person sees.",
  "From the right, person i sees every shorter person they pop off the stack (nobody between blocks them), plus the first taller person, who stops the view."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; heights distinct."
 ],
 "example": "[10, 6, 8, 5, 11, 9] → [3, 1, 2, 1, 1, 0]\n[5, 1, 2, 3, 10]     → [4, 1, 1, 1, 0]",
 "exampleNote": "10 sees 6, 8 and 11; 5 is hidden behind 8.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Maximal Rectangle",
  "url": "/notes/dsa/stacks/maximal-rectangle/"
 },
 "next": {
  "title": "Create Maximum Number",
  "url": "/notes/dsa/stacks/create-maximum-number/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan right with the tallest in between" time="O(n²)" space="O(1) extra" >}}
<p><b>Idea.</b> j is visible if the tallest person between is shorter than both. Stop once someone taller than i appears.</p>

<ol><li>between &lt; min(h[i], h[j]) → count.</li><li>h[j] &gt; h[i] → break.</li><li>between = max(between, h[j]).</li></ol>

```swift
func canSeePersonsCount(_ heights: [Int]) -> [Int] {
    let n = heights.count
    return (0..<n).map { i in
        var count = 0, between = 0  // tallest so far
        for j in (i + 1)..<max(n, i + 1) {
            if between < min(heights[i], heights[j]) { count += 1 }
            if heights[j] > heights[i] { break }  // blocks the rest
            between = max(between, heights[j])
        }
        return count
    }
}
```

<p class="dsa-note">Quadratic for a falling line.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Decreasing stack from the right" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> scan right to left. Everyone shorter than i on the stack is visible to i and, from now on, hidden behind i: pop and count them. If someone is left, that taller person is visible too.</p>

<ol><li>While top &lt; h[i]: pop, seen += 1.</li><li>Stack not empty → seen += 1.</li><li>Push h[i].</li></ol>

```swift
func canSeePersonsCount(_ heights: [Int]) -> [Int] {
    var answer = [Int](repeating: 0, count: heights.count)
    var stack: [Int] = []  // heights to the right, visible ones
    for i in heights.indices.reversed() {
        var seen = 0
        while let top = stack.last, top < heights[i] {
            stack.removeLast()  // seen now, hidden behind i later
            seen += 1
        }
        if !stack.isEmpty { seen += 1 }  // the first taller one
        answer[i] = seen
        stack.append(heights[i])
    }
    return answer
}
```

<p class="dsa-note">Each height is pushed and popped once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[10, 6, 8, 5, 11, 9]</code> · approach 2 (right to left)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i, h</th><th>Popped</th><th>Taller left?</th><th>answer[i]</th></tr></thead><tbody><tr><td>5, 9</td><td></td><td>no</td><td>0</td></tr><tr><td>4, 11</td><td>9</td><td>no</td><td>1</td></tr><tr><td>3, 5</td><td></td><td>11</td><td>1</td></tr><tr><td>2, 8</td><td>5</td><td>11</td><td>2</td></tr><tr><td>1, 6</td><td></td><td>8</td><td>1</td></tr><tr class="hit"><td>0, 10</td><td>6, 8</td><td>11</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan right</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack from right</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"How many can I see" (blocked by taller ones) → <b>decreasing stack from the right</b>; count pops + 1.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Last person (0) · strictly increasing · strictly decreasing.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/buildings-with-an-ocean-view/">#1762 Buildings With an Ocean View</a> · <a href="/notes/dsa/stacks/daily-temperatures/">#739 Daily Temperatures</a> · #2282 Number of People That Can Be Seen in a Grid</p></div><div class="tk hue-green"><span class="num">In one line</span><p>From the right: pop shorter ones (count them), +1 if anyone remains, push h[i].</p></div></div>
