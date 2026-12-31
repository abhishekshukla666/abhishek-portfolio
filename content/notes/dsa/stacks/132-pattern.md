---
{
 "title": "132 Pattern",
 "lc": 456,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Scan from right"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 30,
 "technique": "Best \"2\" = largest value popped by a \"3\"",
 "description": "Return whether there are i < j < k with nums[i] < nums[k] < nums[j]: small, big, middle.",
 "problem": [
  "Return whether there are i &lt; j &lt; k with nums[i] &lt; nums[k] &lt; nums[j]: small, big, middle.",
  "From the right: a \"3\" that pops smaller values makes the largest popped value a candidate \"2\". Any later-seen (further left) value below that \"2\" is the \"1\"."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 · 10⁵."
 ],
 "example": "[1, 2, 3, 4]    → false\n[3, 1, 4, 2]    → true  (1, 4, 2)\n[-1, 3, 2, 0]   → true  (-1, 3, 2)",
 "exampleNote": "Only the order of positions matters, not adjacency.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Remove Duplicate Letters",
  "url": "/notes/dsa/stacks/remove-duplicate-letters/"
 },
 "next": {
  "title": "Maximum Width Ramp",
  "url": "/notes/dsa/stacks/maximum-width-ramp/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every triple" time="O(n³)" space="O(1)" >}}
<p><b>Idea.</b> check nums[i] &lt; nums[k] &lt; nums[j] for all i &lt; j &lt; k.</p>

<ol><li>Three nested loops.</li></ol>

```swift
func find132pattern(_ nums: [Int]) -> Bool {
    let n = nums.count
    for i in 0..<n {
        for j in (i + 1)..<max(n, i + 1) {
            for k in (j + 1)..<max(n, j + 1)
            where nums[i] < nums[k] && nums[k] < nums[j] {
                return true
            }
        }
    }
    return false
}
```

<p class="dsa-note">Only for tiny inputs.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Fix the \"3\", use the smallest value before it" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each j, the best "1" is the minimum of everything before j. Then look for a k after j with low &lt; nums[k] &lt; nums[j].</p>

<ol><li>low = running min.</li><li>For k &gt; j: low &lt; nums[k] &lt; nums[j] → true.</li></ol>

```swift
func find132pattern(_ nums: [Int]) -> Bool {
    var low = Int.max  // smallest value up to j
    for j in nums.indices {
        low = min(low, nums[j])
        for k in (j + 1)..<nums.count
        where low < nums[k] && nums[k] < nums[j] {
            return true
        }
    }
    return false
}
```

<p class="dsa-note">Removes one loop.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Decreasing stack from the right" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> scan right to left. third holds the best "2" seen: the largest value that has a bigger value (a "3") to its left among those scanned. Popping smaller values when a bigger one arrives sets third.</p>

<ol><li>x &lt; third → x is the "1": true.</li><li>While top &lt; x: third = pop.</li><li>Push x.</li></ol>

```swift
func find132pattern(_ nums: [Int]) -> Bool {
    var stack: [Int] = [], third = Int.min  // best "2"
    for x in nums.reversed() {
        if x < third { return true }  // x is the "1"
        while let top = stack.last, top < x {
            third = stack.removeLast()  // x is a "3" for it
        }
        stack.append(x)
    }
    return false
}
```

<p class="dsa-note">third only increases, so it's always the best candidate.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3, 1, 4, 2]</code> · approach 3 (right to left)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>x &lt; third?</th><th>Popped → third</th><th>Stack</th></tr></thead><tbody><tr><td>2</td><td>no (−∞)</td><td></td><td>2</td></tr><tr><td>4</td><td>no</td><td>2</td><td>4</td></tr><tr class="hit"><td>1</td><td>1 &lt; 2 → true ✓</td><td></td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All triples</td><td>O(n³)</td><td>O(1)</td><td>Tiny n</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix min</td><td>O(n²)</td><td>O(1)</td><td>Medium n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack from right</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pattern "low, high, middle" across positions → scan <b>from the right</b>; the stack's pops give the best middle.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n &lt; 3 · duplicates (strict inequalities) · negatives.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/increasing-triplet-subsequence/">#334 Increasing Triplet Subsequence</a> · <a href="/notes/dsa/stacks/maximum-width-ramp/">#962 Maximum Width Ramp</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Right to left: if x &lt; third → true; pop smaller into third; push x.</p></div></div>
