---
{
 "title": "Maximum Sum of Distinct Subarrays With Length K",
 "lc": 2461,
 "difficulty": "Medium",
 "tags": [
  "Fixed window",
  "Counts map"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Fixed size window",
 "weight": 3,
 "technique": "Window sum + distinct count",
 "description": "Among subarrays of length k whose elements are all distinct, return the largest sum (0 if none qualify).",
 "problem": [
  "Among subarrays of length <b>k</b> whose elements are all <b>distinct</b>, return the largest sum (0 if none qualify).",
  "Like choosing k consecutive cards from a row where no value may repeat: slide along, and only score windows with no duplicates."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ 10⁵.",
  "Sums up to 10¹⁰: fine for Swift's 64-bit Int."
 ],
 "example": "nums = [1, 5, 4, 2, 9, 9, 9], k = 3\n→ 15   ([4, 2, 9])\n\nnums = [4, 4, 4], k = 3 → 0",
 "exampleNote": "[2, 9, 9] has the bigger sum (20) but repeats 9.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Maximum Number of Vowels in a Substring of Given Length",
  "url": "/notes/dsa/sliding-window/maximum-number-of-vowels-in-a-substring-of-given-length/"
 },
 "next": {
  "title": "Find All Anagrams in a String",
  "url": "/notes/dsa/sliding-window/find-all-anagrams-in-a-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check each window with a Set" time="O(n · k)" space="O(k)" >}}
<p><b>Idea.</b> for every window, build a Set; if it has k elements, the values are distinct.</p>

<ol><li>Window i..&lt;i + k → Set.</li><li>count == k → candidate sum.</li></ol>

```swift
func maximumSubarraySum(_ nums: [Int], _ k: Int) -> Int {
    var best = 0
    for i in 0...(nums.count - k) {
        let window = nums[i..<(i + k)]
        if Set(window).count == k {
            best = max(best, window.reduce(0, +))
        }
    }
    return best
}
```

<p class="dsa-note">Rebuilds the Set and the sum each time.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Slide a sum and a counts map" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> keep the window's sum and a dictionary of counts. The window is all-distinct exactly when the dictionary has k keys.</p>

<ol><li>Add the entering value to sum and counts.</li><li>Remove the leaving value; delete its key at count 0.</li><li>From i = k − 1: if counts.count == k, update best.</li></ol>

```swift
func maximumSubarraySum(_ nums: [Int], _ k: Int) -> Int {
    var counts: [Int: Int] = [:]
    var sum = 0, best = 0
    for (i, x) in nums.enumerated() {
        counts[x, default: 0] += 1
        sum += x
        if i >= k {
            let y = nums[i - k]
            sum -= y
            counts[y]! -= 1
            if counts[y] == 0 { counts[y] = nil }  // drop key
        }
        if i >= k - 1 && counts.count == k { best = max(best, sum) }
    }
    return best
}
```

<p class="dsa-note">Deleting zero-count keys is what makes counts.count mean "distinct values".</p><p class="dsa-why"><b>Alternative:</b> keep only a Set and shrink from the left on a duplicate (variable window capped at k). Same O(n), slightly trickier bookkeeping.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 5, 4, 2, 9, 9, 9]</code>, k = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Window</th><th>sum</th><th>Distinct</th><th>best</th></tr></thead><tbody><tr><td>2</td><td class=mono>[1, 5, 4]</td><td class=mono>10</td><td class=mono>3</td><td class=mono>10</td></tr><tr><td>3</td><td class=mono>[5, 4, 2]</td><td class=mono>11</td><td class=mono>3</td><td class=mono>11</td></tr><tr><td>4</td><td class=mono>[4, 2, 9]</td><td class=mono>15</td><td class=mono>3</td><td class=mono>15</td></tr><tr><td>5</td><td class=mono>[2, 9, 9]</td><td class=mono>20</td><td class=mono>2</td><td class=mono>15 (repeat)</td></tr><tr class="hit"><td>6</td><td class=mono>[9, 9, 9]</td><td class=mono>27</td><td class=mono>1</td><td class=mono>15 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The two largest sums are rejected because 9 repeats.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set per window</td><td>O(n · k)</td><td>O(k)</td><td>Opening answer</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sum + counts map</td><td>O(n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fixed window with a <b>distinctness</b> rule → counts map; distinct ⇔ number of keys == k.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No valid window → 0 · k = 1 → max element · remove zero-count keys · large sums.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/longest-substring-without-repeating-characters/">#3 Longest Substring Without Repeating Characters</a> · #1695 Maximum Erasure Value · #2841 Maximum Sum of Almost Unique Subarray</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Slide sum and counts; delete keys at 0; when i ≥ k − 1 and counts.count == k, best = max(best, sum). O(n).</p></div></div>
