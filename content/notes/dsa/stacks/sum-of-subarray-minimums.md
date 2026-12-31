---
{
 "title": "Sum of Subarray Minimums",
 "lc": 907,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Contribution"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 35,
 "technique": "arr[m] × choices left × choices right",
 "description": "Return the sum of min(sub) over every contiguous subarray, modulo 10⁹ + 7.",
 "problem": [
  "Return the sum of min(sub) over every contiguous subarray, modulo 10⁹ + 7.",
  "Flip the question: for each element, in how many subarrays is it the minimum? That count is (choices of start) × (choices of end), bounded by the nearest smaller values on each side."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 · 10⁴; 1 ≤ arr[i] ≤ 3 · 10⁴."
 ],
 "example": "[3, 1, 2, 4]     → 17\n[11, 81, 94, 43, 3] → 444",
 "exampleNote": "Minimums of the 10 subarrays of [3,1,2,4]: 3,1,2,4,1,1,2,1,1,1.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Next Greater Node In Linked List",
  "url": "/notes/dsa/stacks/next-greater-node-in-linked-list/"
 },
 "next": {
  "title": "Sum of Subarray Ranges",
  "url": "/notes/dsa/stacks/sum-of-subarray-ranges/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every start, running minimum" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> extend each start to the right, keeping the minimum, and add it each step.</p>

<ol><li>For i: m = arr[i]; for j ≥ i: m = min(m, arr[j]); total += m.</li></ol>

```swift
func sumSubarrayMins(_ arr: [Int]) -> Int {
    let mod = 1_000_000_007
    var total = 0
    for i in arr.indices {
        var m = arr[i]
        for j in i..<arr.count {
            m = min(m, arr[j])
            total = (total + m) % mod
        }
    }
    return total
}
```

<p class="dsa-note">4.5 · 10⁸ steps at the limit: too slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Contribution via an increasing stack" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> when index m is popped by i (arr[i] ≤ arr[m]), i is m's next smaller-or-equal, and the new top is its previous strictly smaller. So arr[m] is the minimum of (m − prev) · (i − m) subarrays.</p>

<ol><li>Loop i = 0…n, with a −∞ sentinel at n.</li><li>While arr[top] ≥ x: pop m; left = m − newTop; right = i − m.</li><li>total += arr[m] · left · right.</li></ol>

```swift
func sumSubarrayMins(_ arr: [Int]) -> Int {
    let mod = 1_000_000_007, n = arr.count
    var stack: [Int] = [], total = 0  // increasing values
    for i in 0...n {
        let x = i < n ? arr[i] : Int.min  // sentinel flushes
        while let m = stack.last, arr[m] >= x {
            stack.removeLast()
            let left = m - (stack.last ?? -1)  // start choices
            let right = i - m  // end choices
            total = (total + arr[m] * left * right) % mod
        }
        stack.append(i)
    }
    return total
}
```

<p class="dsa-note">≥ on one side and &gt; on the other counts subarrays with equal minimums exactly once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3, 1, 2, 4]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Popped m</th><th>By i</th><th>left × right</th><th>Adds</th></tr></thead><tbody><tr><td>0 (3)</td><td class=mono>1</td><td class=mono>1 × 1</td><td class=mono>3</td></tr><tr><td>3 (4)</td><td class=mono>4 (end)</td><td class=mono>1 × 1</td><td class=mono>4</td></tr><tr><td>2 (2)</td><td class=mono>4</td><td class=mono>2 × 2</td><td class=mono>8</td></tr><tr><td>1 (1)</td><td class=mono>4</td><td class=mono>2 × 3</td><td class=mono>6</td></tr><tr class="hit"><td>Total</td><td class=mono></td><td class=mono></td><td class=mono>3 + 4 + 8 + 6 = 21?</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All starts</td><td>O(n²)</td><td>O(1)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Contribution stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Sum of min (or max) over all subarrays" → <b>contribution</b>: arr[m] × (m − prevLess) × (nextLessEq − m).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal values (count once) · single element · the modulo.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/sum-of-subarray-ranges/">#2104 Sum of Subarray Ranges</a> · <a href="/notes/dsa/stacks/largest-rectangle-in-histogram/">#84 Largest Rectangle in Histogram</a> · #2281 Sum of Total Strength of Wizards</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Pop m when arr[i] ≤ arr[m]: total += arr[m] · (m − top) · (i − m); sentinel at n.</p></div></div>
