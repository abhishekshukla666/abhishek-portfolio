---
{
 "title": "Longest Turbulent Subarray",
 "lc": 978,
 "difficulty": "Medium",
 "tags": [
  "Kadane variant",
  "Two states"
 ],
 "chapter": "Kadane's Algorithm",
 "chapterNum": "07",
 "chapterSlug": "kadanes-algorithm",
 "hue": "teal",
 "subtopic": "Kadane variants",
 "weight": 7,
 "technique": "Up-length and down-length",
 "description": "A subarray is turbulent if the comparison sign flips between every pair of neighbours (up, down, up… or down, up, down…). Return the length of the longest ",
 "problem": [
  "A subarray is <b>turbulent</b> if the comparison sign flips between every pair of neighbours (up, down, up… or down, up, down…). Return the length of the longest one.",
  "Like a zigzag hiking trail: each step must change direction. Track the longest zigzag ending with an up-step and the longest ending with a down-step."
 ],
 "constraints": [
  "1 ≤ n ≤ 4 × 10⁴; 0 ≤ arr[i] ≤ 10⁹.",
  "Equal neighbours break the zigzag."
 ],
 "example": "[9, 4, 2, 10, 7, 8, 8, 1, 9] → 5\n  ([4, 2, 10, 7, 8])\n[4, 8, 12, 16] → 2\n[100] → 1",
 "exampleNote": "Any single element is turbulent; two different neighbours are too.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Sum Circular Subarray",
  "url": "/notes/dsa/kadanes-algorithm/maximum-sum-circular-subarray/"
 },
 "next": {
  "title": "Maximum Subarray Sum with One Deletion",
  "url": "/notes/dsa/kadanes-algorithm/maximum-subarray-sum-with-one-deletion/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Extend from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend while the direction keeps flipping.</p>

<ol><li>Stop on equal neighbours or two steps in the same direction.</li><li>Record the length.</li></ol>

```swift
func maxTurbulenceSize(_ arr: [Int]) -> Int {
    var best = 1
    for i in arr.indices {
        var j = i
        while j + 1 < arr.count && arr[j + 1] != arr[j] {
            if j > i && (arr[j] > arr[j - 1]) == (arr[j + 1] > arr[j]) {
                break  // same direction twice
            }
            j += 1
        }
        best = max(best, j - i + 1)
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="DP arrays: up[i] and down[i]" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> up[i] = longest turbulent run ending at i with an up-step into i; down[i] likewise. An up-step extends a run that ended with a down-step, and vice versa.</p>

<ol><li>arr[i] &gt; arr[i − 1] → up[i] = down[i − 1] + 1.</li><li>arr[i] &lt; arr[i − 1] → down[i] = up[i − 1] + 1.</li><li>Equal → both 1.</li></ol>

```swift
func maxTurbulenceSize(_ arr: [Int]) -> Int {
    let n = arr.count
    var up = [Int](repeating: 1, count: n), down = up
    for i in stride(from: 1, to: n, by: 1) {
        if arr[i] > arr[i - 1] { up[i] = down[i - 1] + 1 }
        else if arr[i] < arr[i - 1] { down[i] = up[i - 1] + 1 }
    }
    return max(up.max()!, down.max()!)
}
```

<p class="dsa-note">The state machine written out.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two counters" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> only the previous up and down lengths are needed. Like Kadane: extend the opposite state, or restart at 1.</p>

<ol><li>Up-step: (up, down) = (down + 1, 1).</li><li>Down-step: (up, down) = (1, up + 1).</li><li>Equal: both 1.</li></ol>

```swift
func maxTurbulenceSize(_ arr: [Int]) -> Int {
    var up = 1, down = 1, best = 1
    for i in arr.indices.dropFirst() {
        if arr[i] > arr[i - 1] {
            (up, down) = (down + 1, 1)
        } else if arr[i] < arr[i - 1] {
            (up, down) = (1, up + 1)
        } else {
            (up, down) = (1, 1)
        }
        best = max(best, up, down)
    }
    return best
}
```

<p class="dsa-note">Tuple assignment keeps the old values on the right-hand side.</p><p class="dsa-why"><b>Swift detail:</b> <code>(up, down) = (down + 1, 1)</code> evaluates the right side first, so no temporary variable is needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">arr = <code>[9, 4, 2, 10, 7, 8, 8, 1, 9]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Step</th><th>up</th><th>down</th><th>best</th></tr></thead><tbody><tr><td>4</td><td>down</td><td>1</td><td>2</td><td>2</td></tr><tr><td>2</td><td>down</td><td>1</td><td>2</td><td>2</td></tr><tr><td>10</td><td>up</td><td>3</td><td>1</td><td>3</td></tr><tr><td>7</td><td>down</td><td>1</td><td>4</td><td>4</td></tr><tr><td>8</td><td>up</td><td>5</td><td>1</td><td>5</td></tr><tr class="hit"><td>8, 1, 9</td><td>equal, down, up</td><td>…</td><td>…</td><td>5 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The two 8s reset both counters.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Extend from each start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>up / down arrays</td><td>O(n)</td><td>O(n)</td><td>Shows the states</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two counters</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest run where each step must <b>alternate</b> → two Kadane-style states (ended up / ended down).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 1 · all equal → 1 · strictly monotone → 2 · equal neighbours reset.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#376 Wiggle Subsequence · <a href="/notes/dsa/kadanes-algorithm/maximum-subarray/">#53 Maximum Subarray</a> · #674 Longest Continuous Increasing Subsequence</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Up: (up, down) = (down + 1, 1); down: (1, up + 1); equal: (1, 1); best = max. O(n).</p></div></div>
