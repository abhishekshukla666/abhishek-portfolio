---
{
 "title": "Subarrays with K Different Integers",
 "lc": 992,
 "difficulty": "Hard",
 "tags": [
  "Exactly k",
  "Optional left part"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Counting subarrays",
 "weight": 21,
 "technique": "atMost(k) − atMost(k − 1)",
 "description": "Count the subarrays with exactly k distinct integers.",
 "problem": [
  "Count the subarrays with <b>exactly k distinct</b> integers.",
  "\"At most k distinct\" is a normal window; exactly k is the difference of two of them. A one-pass version also counts how many left elements are optional."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 × 10⁴; 1 ≤ nums[i], k ≤ n."
 ],
 "example": "nums = [1, 2, 1, 2, 3], k = 2 → 7\nnums = [1, 2, 1, 3, 4], k = 3 → 3",
 "exampleNote": "[1,2], [2,1], [1,2], [2,3], [1,2,1], [2,1,2], [1,2,1,2].",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Count Number of Nice Subarrays",
  "url": "/notes/dsa/sliding-window/count-number-of-nice-subarrays/"
 },
 "next": {
  "title": "Count Subarrays With Fixed Bounds",
  "url": "/notes/dsa/sliding-window/count-subarrays-with-fixed-bounds/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow from every start with a Set" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> from each start, extend and count windows with exactly k distinct values; stop past k.</p>

<ol><li>Set per start.</li><li>== k → count; &gt; k → stop.</li></ol>

```swift
func subarraysWithKDistinct(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var seen = Set<Int>()
        for j in i..<nums.count {
            seen.insert(nums[j])
            if seen.count > k { break }
            if seen.count == k { count += 1 }
        }
    }
    return count
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="atMost(k) − atMost(k − 1)" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> a window counts subarrays with at most k distinct values (r − l + 1 per r). Subtract the at-most-(k − 1) count.</p>

<ol><li>Counts array indexed by value (values ≤ n).</li><li>Shrink while distinct &gt; k.</li><li>Two passes, subtract.</li></ol>

```swift
func subarraysWithKDistinct(_ nums: [Int], _ k: Int) -> Int {
    func atMost(_ k: Int) -> Int {
        var count = [Int](repeating: 0, count: nums.count + 1)
        var l = 0, distinct = 0, total = 0
        for r in nums.indices {
            if count[nums[r]] == 0 { distinct += 1 }
            count[nums[r]] += 1
            while distinct > k {
                count[nums[l]] -= 1
                if count[nums[l]] == 0 { distinct -= 1 }
                l += 1
            }
            total += r - l + 1
        }
        return total
    }
    return atMost(k) - atMost(k - 1)
}
```

<p class="dsa-note">The standard answer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One pass with an optional-prefix counter" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep l at the latest start where the window still has k distinct values. Elements before l that have a later copy are optional: any of them can start a valid subarray. <code>prefix</code> counts them.</p>

<ol><li>Too many distinct → drop a[l] (its only copy); prefix = 0.</li><li>While a[l] has a later copy: drop it, prefix += 1.</li><li>distinct == k → result += prefix + 1.</li></ol>

```swift
func subarraysWithKDistinct(_ nums: [Int], _ k: Int) -> Int {
    var count = [Int](repeating: 0, count: nums.count + 1)
    var l = 0, prefix = 0, distinct = 0, result = 0
    for x in nums {
        if count[x] == 0 { distinct += 1 }
        count[x] += 1
        if distinct > k {  // a[l] is its value's only copy
            count[nums[l]] -= 1
            distinct -= 1; l += 1; prefix = 0
        }
        while count[nums[l]] > 1 {  // a later copy exists
            count[nums[l]] -= 1
            l += 1; prefix += 1
        }
        if distinct == k { result += prefix + 1 }
    }
    return result
}
```

<p class="dsa-note">Half the work of two passes.</p><p class="dsa-why"><b>Why is a[l] the only copy when distinct &gt; k?</b> The while loop always moves l past elements that have later copies, so after it, a[l]'s value appears exactly once in the window.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 1, 2, 3]</code>, k = 2 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>x</th><th>l</th><th>prefix</th><th>distinct</th><th>Added</th><th>result</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>2</td><td>0</td><td>0</td><td>2</td><td>1</td><td>1</td></tr><tr><td>2</td><td>1</td><td>1</td><td>1</td><td>2</td><td>2</td><td>3</td></tr><tr><td>3</td><td>2</td><td>2</td><td>2</td><td>2</td><td>3</td><td>6</td></tr><tr class="hit"><td>4</td><td>3</td><td>3</td><td>0</td><td>2</td><td>1</td><td>7 ✓</td></tr></tbody></table></div>

<p class="dsa-note">At r = 3 the window [1, 2] can start at index 0, 1 or 2: prefix 2, plus 1.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>atMost difference</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One pass + prefix</td><td>O(n)</td><td>O(n)</td><td>Single pass</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count subarrays with <b>exactly k distinct</b> → atMost(k) − atMost(k − 1).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k larger than the distinct count → 0 · all equal and k = 1 → n(n + 1)/2 · values index the counts array (≤ n).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/count-number-of-nice-subarrays/">#1248 Count Number of Nice Subarrays</a> · <a href="/notes/dsa/sliding-window/longest-substring-with-at-most-k-distinct-characters/">#340 Longest Substring with At Most K Distinct Characters</a> · <a href="/notes/dsa/sliding-window/count-subarrays-with-fixed-bounds/">#2444 Count Subarrays With Fixed Bounds</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>exactly(k) = atMost(k) − atMost(k − 1); atMost: shrink while distinct > k, add r − l + 1.</p></div></div>
