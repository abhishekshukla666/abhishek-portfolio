---
{
 "title": "Maximum Average Subarray I",
 "lc": 643,
 "difficulty": "Easy",
 "tags": [
  "Fixed window",
  "Running sum"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Fixed size window",
 "weight": 1,
 "technique": "Add one, drop one",
 "description": "Find the contiguous subarray of length exactly k with the largest average, and return that average.",
 "problem": [
  "Find the contiguous subarray of length exactly <b>k</b> with the largest average, and return that average.",
  "Like a k-day moving average on a stock chart: each new day adds one price and drops the oldest one."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴.",
  "Max average = max sum / k, so track sums."
 ],
 "example": "nums = [1, 12, -5, -6, 50, 3], k = 4\n→ 12.75   (12 − 5 − 6 + 50 = 51)\n\nnums = [5], k = 1 → 5.0",
 "exampleNote": "Compare sums, divide once at the end.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Maximum Number of Vowels in a Substring of Given Length",
  "url": "/notes/dsa/sliding-window/maximum-number-of-vowels-in-a-substring-of-given-length/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sum every window from scratch" time="O(n · k)" space="O(1)" >}}
<p><b>Idea.</b> for each start, add up the next k values.</p>

<ol><li>For i in 0…n − k: sum nums[i..&lt;i + k].</li><li>Keep the largest sum.</li></ol>

```swift
func findMaxAverage(_ nums: [Int], _ k: Int) -> Double {
    var best = Int.min
    for i in 0...(nums.count - k) {
        best = max(best, nums[i..<(i + k)].reduce(0, +))
    }
    return Double(best) / Double(k)
}
```

<p class="dsa-note">Re-adds k − 1 shared values every step.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix sums" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> with prefix[i] = sum of the first i values, any window sum is one subtraction.</p>

<ol><li>prefix[i + 1] = prefix[i] + nums[i].</li><li>Window [i, i + k) = prefix[i + k] − prefix[i].</li></ol>

```swift
func findMaxAverage(_ nums: [Int], _ k: Int) -> Double {
    var prefix = [0]
    for x in nums { prefix.append(prefix.last! + x) }
    var best = Int.min
    for i in 0...(nums.count - k) {
        best = max(best, prefix[i + k] - prefix[i])
    }
    return Double(best) / Double(k)
}
```

<p class="dsa-note">Handy when many different window sizes are asked.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Slide a running sum" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> neighbouring windows share k − 1 values. Moving right adds nums[i] and drops nums[i − k].</p>

<ol><li>sum = first k values.</li><li>For i from k: sum += nums[i] − nums[i − k].</li><li>Track the max; divide at the end.</li></ol>

```swift
func findMaxAverage(_ nums: [Int], _ k: Int) -> Double {
    var sum = nums[..<k].reduce(0, +)
    var best = sum
    for i in k..<nums.count {
        sum += nums[i] - nums[i - k]  // enters, leaves
        best = max(best, sum)
    }
    return Double(best) / Double(k)
}
```

<p class="dsa-note">The fixed-window template in its simplest form.</p><p class="dsa-why"><b>Why compare sums, not averages?</b> Dividing by the same k keeps the order, and integer sums avoid floating-point rounding until the very end.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 12, -5, -6, 50, 3]</code>, k = 4 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Enters</th><th>Leaves</th><th>sum</th><th>best</th></tr></thead><tbody><tr><td>start</td><td>1, 12, −5, −6</td><td>—</td><td>2</td><td>2</td></tr><tr><td>4</td><td>50</td><td>1</td><td>51</td><td>51</td></tr><tr class="hit"><td>5</td><td>3</td><td>12</td><td>42</td><td>51 → 51 / 4 = 12.75 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Two slides after the first window; each costs O(1).</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Each window from scratch</td><td>O(n · k)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix sums</td><td>O(n)</td><td>O(n)</td><td>Many window sizes</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Running sum</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Every subarray of length k" → keep a <b>running value</b>: add the entering element, remove the leaving one.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = n (one window) · all negative values (start best at the first window, not 0) · integer division by k.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1343 Number of Sub-arrays of Size K and Average ≥ Threshold · #2090 K Radius Subarray Averages · #644 Maximum Average Subarray II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>sum = first k; for i from k: sum += a[i] − a[i − k], best = max. Return best / k. O(n), O(1).</p></div></div>
