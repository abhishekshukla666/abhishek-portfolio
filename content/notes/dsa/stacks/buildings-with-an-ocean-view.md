---
{
 "title": "Buildings With an Ocean View",
 "lc": 1762,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Scan from right",
  "Premium"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 26,
 "technique": "Taller than everything to its right",
 "description": "The ocean is to the right. A building has a view if every building to its right is strictly shorter. Return those indices in increasing order.",
 "problem": [
  "The ocean is to the right. A building has a view if every building to its right is strictly shorter. Return those indices in increasing order.",
  "Scanning from the right, you only need the tallest building seen so far."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵.",
  "LeetCode Premium problem."
 ],
 "example": "[4, 2, 3, 1] → [0, 2, 3]\n[4, 3, 2, 1] → [0, 1, 2, 3]\n[1, 3, 2, 4] → [3]",
 "exampleNote": "Building 1 (height 2) is blocked by height 3.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Online Stock Span",
  "url": "/notes/dsa/stacks/online-stock-span/"
 },
 "next": {
  "title": "Car Fleet",
  "url": "/notes/dsa/stacks/car-fleet/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check everything to the right" time="O(n²)" space="O(1) extra" >}}
<p><b>Idea.</b> for each building, check whether all later buildings are shorter.</p>

<ol><li>Keep i if heights[(i + 1)...] are all &lt; heights[i].</li></ol>

```swift
func findBuildings(_ heights: [Int]) -> [Int] {
    heights.indices.filter { i in
        heights[(i + 1)...].allSatisfy { $0 < heights[i] }
    }
}
```

<p class="dsa-note">Quadratic for increasing heights.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Left to right with a stack" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the stack holds buildings that still have a view. A new building blocks every one on the stack that isn't taller than it.</p>

<ol><li>While heights[top] ≤ h: pop.</li><li>Push i.</li><li>The stack is the answer, already in order.</li></ol>

```swift
func findBuildings(_ heights: [Int]) -> [Int] {
    var stack: [Int] = []  // buildings that still see the sea
    for (i, h) in heights.enumerated() {
        while let top = stack.last, heights[top] <= h {
            stack.removeLast()  // now blocked by i
        }
        stack.append(i)
    }
    return stack
}
```

<p class="dsa-note">Useful when buildings arrive one at a time from the left.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Right to left with the tallest so far" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> walk from the ocean. A building has a view exactly when it's taller than every building seen so far.</p>

<ol><li>tallest = 0.</li><li>heights[i] &gt; tallest → record i, update tallest.</li><li>Reverse the result.</li></ol>

```swift
func findBuildings(_ heights: [Int]) -> [Int] {
    var result: [Int] = [], tallest = 0  // tallest to the right
    for i in heights.indices.reversed() where heights[i] > tallest {
        result.append(i)
        tallest = heights[i]
    }
    return result.reversed()
}
```

<p class="dsa-note">The stack from approach 2 collapses to a single number.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[4, 2, 3, 1]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>height</th><th>tallest before</th><th>View?</th></tr></thead><tbody><tr><td>3</td><td>1</td><td>0</td><td>yes</td></tr><tr><td>2</td><td>3</td><td>1</td><td>yes</td></tr><tr><td>1</td><td>2</td><td>3</td><td>no</td></tr><tr class="hit"><td>0</td><td>4</td><td>3</td><td>yes → [0, 2, 3] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Check right</td><td>O(n²)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Streaming from left</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Tallest from right</td><td>O(n)</td><td>O(1) extra</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Nothing to the right as tall" → scan <b>from the right with a running max</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal heights (blocked) · strictly increasing · single building.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/number-of-visible-people-in-a-queue/">#1944 Number of Visible People in a Queue</a> · <a href="/notes/dsa/stacks/daily-temperatures/">#739 Daily Temperatures</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>From the right: keep i if heights[i] &gt; tallest; update tallest; reverse.</p></div></div>
