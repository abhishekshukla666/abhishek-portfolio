---
{
 "title": "Max Consecutive Ones III",
 "lc": 1004,
 "difficulty": "Medium",
 "tags": [
  "Variable window",
  "Zero budget"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (longest window)",
 "weight": 10,
 "technique": "At most k zeros inside",
 "description": "Binary array; you may flip at most k zeros to ones. Return the longest run of ones you can make.",
 "problem": [
  "Binary array; you may flip at most <b>k</b> zeros to ones. Return the longest run of ones you can make.",
  "Like bridging gaps in a path with k planks: the longest walk is the longest stretch containing at most k gaps."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ k ≤ n."
 ],
 "example": "[1,1,1,0,0,0,1,1,1,1,0], k = 2 → 6\n[0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1],\nk = 3 → 10",
 "exampleNote": "Rephrased: longest subarray with at most k zeros.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Longest Repeating Character Replacement",
  "url": "/notes/dsa/sliding-window/longest-repeating-character-replacement/"
 },
 "next": {
  "title": "Fruit Into Baskets",
  "url": "/notes/dsa/sliding-window/fruit-into-baskets/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend while the zeros used stay within k.</p>

<ol><li>Count zeros while extending.</li><li>More than k → stop; record lengths.</li></ol>

```swift
func longestOnes(_ nums: [Int], _ k: Int) -> Int {
    var best = 0
    for i in nums.indices {
        var zeros = 0
        for j in i..<nums.count {
            if nums[j] == 0 { zeros += 1 }
            if zeros > k { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Shrink while too many zeros" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> count zeros in the window; while there are more than k, move l, uncounting zeros that leave.</p>

<ol><li>zeros += (a[r] == 0).</li><li>While zeros &gt; k: drop a[l].</li><li>Record r − l + 1.</li></ol>

```swift
func longestOnes(_ nums: [Int], _ k: Int) -> Int {
    var l = 0, zeros = 0, best = 0
    for r in nums.indices {
        if nums[r] == 0 { zeros += 1 }
        while zeros > k {
            if nums[l] == 0 { zeros -= 1 }
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">Classic template.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Never-shrinking window with a budget" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> spend k on each zero. When the budget goes negative, slide the window one step (refund if a zero leaves) instead of shrinking. Its size never drops, so the final size is the answer.</p>

<ol><li>Zero enters → budget −= 1.</li><li>Budget &lt; 0 → a[l] leaves (refund if 0), l += 1.</li><li>Return n − l.</li></ol>

```swift
func longestOnes(_ nums: [Int], _ k: Int) -> Int {
    var budget = k, l = 0
    for x in nums {
        if x == 0 { budget -= 1 }
        if budget < 0 {  // slide, keeping the size
            if nums[l] == 0 { budget += 1 }
            l += 1
        }
    }
    return nums.count - l
}
```

<p class="dsa-note">Same idea as Character Replacement.</p><p class="dsa-why"><b>Why n − l?</b> The window starts empty and grows by one on every step where the budget holds; otherwise it slides at the same size. Its final size equals the largest valid size seen.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,1,1,0,0,0,1,1,1,1,0]</code>, k = 2 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>x</th><th>Budget</th><th>Action</th><th>l</th><th>Size</th></tr></thead><tbody><tr><td>0–4</td><td>1 1 1 0 0</td><td>0</td><td>grow</td><td>0</td><td>5</td></tr><tr><td>5</td><td>0</td><td>−1</td><td>slide</td><td>1</td><td>5</td></tr><tr><td>6–7</td><td>1, 1</td><td>−1</td><td>slide (1s leave)</td><td>3</td><td>5</td></tr><tr><td>8</td><td>1</td><td>0</td><td>slide (a 0 leaves)</td><td>4</td><td>5</td></tr><tr><td>9</td><td>1</td><td>0</td><td>grow</td><td>4</td><td>6</td></tr><tr class="hit"><td>10</td><td>0</td><td>0 after refund</td><td>slide</td><td>5</td><td>6 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The best window [0, 0, 1, 1, 1, 1] is indices 4–9.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Shrink while > k</td><td>O(n)</td><td>O(1)</td><td>Classic template</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Never shrink</td><td>O(n)</td><td>O(1)</td><td>Shortest code</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Longest run with at most k exceptions" → window with an <b>exception budget</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 → longest run of ones · k ≥ number of zeros → n · all zeros → k.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/max-consecutive-ones/">#485 Max Consecutive Ones</a> · #487 Max Consecutive Ones II · <a href="/notes/dsa/sliding-window/longest-repeating-character-replacement/">#424 Longest Repeating Character Replacement</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Zero → budget−−; if budget < 0: refund if a[l] == 0, l++. Answer n − l. O(n), O(1).</p></div></div>
