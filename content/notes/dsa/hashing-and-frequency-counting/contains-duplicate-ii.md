---
{
 "title": "Contains Duplicate II",
 "lc": 219,
 "difficulty": "Easy",
 "tags": [
  "Last index",
  "Sliding window"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Lookup and complement",
 "weight": 4,
 "technique": "Last index or window Set",
 "description": "Return true if two equal values sit at most k positions apart: nums[i] == nums[j] and |i − j| ≤ k.",
 "problem": [
  "Return <code>true</code> if two <b>equal</b> values sit at most <b>k</b> positions apart: <code>nums[i] == nums[j]</code> and <code>|i − j| ≤ k</code>.",
  "Like spotting the same car twice within k minutes on a traffic camera."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ k ≤ 10⁵."
 ],
 "example": "nums = [1, 2, 3, 1], k = 3       → true\nnums = [1, 0, 1, 1], k = 1       → true\nnums = [1, 2, 3, 1, 2, 3], k = 2 → false",
 "exampleNote": "In the last case, equal values are always 3 apart.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Contains Duplicate",
  "url": "/notes/dsa/hashing-and-frequency-counting/contains-duplicate/"
 },
 "next": {
  "title": "Intersection of Two Arrays II",
  "url": "/notes/dsa/hashing-and-frequency-counting/intersection-of-two-arrays-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check the next k values" time="O(n · k)" space="O(1)" >}}
<p><b>Idea.</b> for each i, compare with the following k elements.</p>

<ol><li>For j in i + 1 … i + k: equal → true.</li></ol>

```swift
func containsNearbyDuplicate(_ nums: [Int], _ k: Int) -> Bool {
    for i in nums.indices {
        let end = min(nums.count, i + k + 1)
        for j in (i + 1)..<max(i + 1, end) where nums[j] == nums[i] {
            return true
        }
    }
    return false
}
```

<p class="dsa-note">Up to 10¹⁰ comparisons when k is large.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Remember the last index of each value" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> only the most recent previous occurrence matters: it's the closest one.</p>

<ol><li><code>last[x]</code> exists and <code>i - last[x] &lt;= k</code> → true.</li><li><code>last[x] = i</code>.</li></ol>

```swift
func containsNearbyDuplicate(_ nums: [Int], _ k: Int) -> Bool {
    var last: [Int: Int] = [:]
    for (i, x) in nums.enumerated() {
        if let j = last[x], i - j <= k { return true }
        last[x] = i
    }
    return false
}
```

<p class="dsa-note">One pass; the map can grow to n entries.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sliding window Set of size k" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> keep only the last k values in a Set. A value already in the window is a duplicate within k.</p>

<ol><li>x in window → true.</li><li>Insert x.</li><li>Window larger than k → remove <code>nums[i - k]</code>.</li></ol>

```swift
func containsNearbyDuplicate(_ nums: [Int], _ k: Int) -> Bool {
    var window = Set<Int>()
    for (i, x) in nums.enumerated() {
        if !window.insert(x).inserted { return true }
        if window.count > k { window.remove(nums[i - k]) }
    }
    return false
}
```

<p class="dsa-note">Memory bounded by k instead of n.</p><p class="dsa-why"><b>Why the window removal is right:</b> after inserting index i, the window must hold indices i − k + 1 … i. When it reaches k + 1 values, index i − k is the one falling out. With k = 0 the window empties every step, so the answer is always false.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 3, 1]</code>, k = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>last[x]</th><th>i − last[x]</th><th>Result</th></tr></thead><tbody><tr><td>0</td><td class=mono>1</td><td class=mono>—</td><td class=mono>—</td><td class=mono>last[1] = 0</td></tr><tr><td>1</td><td class=mono>2</td><td class=mono>—</td><td class=mono>—</td><td class=mono>last[2] = 1</td></tr><tr><td>2</td><td class=mono>3</td><td class=mono>—</td><td class=mono>—</td><td class=mono>last[3] = 2</td></tr><tr class="hit"><td>3</td><td class=mono>1</td><td class=mono>0</td><td class=mono>3 ≤ 3</td><td class=mono>true ✓</td></tr></tbody></table></div>

<p class="dsa-note">The two 1s are exactly k apart, which counts.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Next k values</td><td>O(n · k)</td><td>O(1)</td><td>Small k</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Last index map</td><td>O(n)</td><td>O(n)</td><td>Simplest linear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Window Set</td><td>O(n)</td><td>O(k)</td><td>Memory bounded by k</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Duplicate within distance k" → a <b>sliding window</b> of the last k values, or the last index of each value.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 → always false · k ≥ n → same as Contains Duplicate · |i − j| exactly k counts.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/contains-duplicate/">#217 Contains Duplicate</a> · <a href="/notes/dsa/sorting/contains-duplicate-iii/">#220 Contains Duplicate III</a> · <a href="/notes/dsa/sliding-window/longest-substring-without-repeating-characters/">#3 Longest Substring Without Repeating Characters</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Window Set of the last k values: already inside → true; insert; trim nums[i − k] when it grows past k. O(n), O(k).</p></div></div>
