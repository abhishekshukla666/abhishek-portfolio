---
{
 "title": "Continuous Subarray Sum",
 "lc": 523,
 "difficulty": "Medium",
 "tags": [
  "Prefix remainder",
  "Length ≥ 2"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Prefix sum + hash map",
 "weight": 8,
 "technique": "Same remainder, at least 2 apart",
 "description": "Is there a subarray of length ≥ 2 whose sum is a multiple of k? (0 counts as a multiple.)",
 "problem": [
  "Is there a subarray of <b>length ≥ 2</b> whose sum is a multiple of <b>k</b>? (0 counts as a multiple.)",
  "Same remainder trick as #974, with one twist: the two equal remainders must be at least two positions apart, so remember where each remainder first appeared."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ nums[i] ≤ 10⁹; 1 ≤ k ≤ 2³¹ − 1."
 ],
 "example": "[23, 2, 4, 6, 7],  k = 6  → true\n  ([2, 4])\n[23, 2, 6, 4, 7],  k = 13 → false\n[5, 0, 0, 0],      k = 3  → true",
 "exampleNote": "[0, 0] sums to 0, a multiple of every k.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(min(n, k))"
 },
 "prev": {
  "title": "Subarray Sums Divisible by K",
  "url": "/notes/dsa/prefix-sum/subarray-sums-divisible-by-k/"
 },
 "next": {
  "title": "Maximum Population Year",
  "url": "/notes/dsa/prefix-sum/maximum-population-year/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every subarray of length ≥ 2" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend at least one step and test divisibility.</p>

<ol><li>sum = nums[i]; for j &gt; i: sum += nums[j]; sum % k == 0 → true.</li></ol>

```swift
func checkSubarraySum(_ nums: [Int], _ k: Int) -> Bool {
    for i in nums.indices {
        var sum = nums[i]
        for j in (i + 1)..<nums.count {
            sum += nums[j]
            if sum % k == 0 { return true }
        }
    }
    return false
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="First index of each remainder" time="O(n)" space="O(min(n, k))" >}}
<p><b>Idea.</b> if the remainder at j equals the remainder at an earlier i, the stretch i + 1…j is a multiple of k. Keep the first index of each remainder and require j − i ≥ 2.</p>

<ol><li>first = [0: −1].</li><li>Seen → true if i − first[r] ≥ 2.</li><li>Else store first[r] = i (never overwrite).</li></ol>

```swift
func checkSubarraySum(_ nums: [Int], _ k: Int) -> Bool {
    var first: [Int: Int] = [0: -1]  // remainder → first index
    var rem = 0
    for (i, x) in nums.enumerated() {
        rem = (rem + x) % k  // values are non-negative
        if let j = first[rem] {
            if i - j >= 2 { return true }
        } else {
            first[rem] = i
        }
    }
    return false
}
```

<p class="dsa-note">Keeping the first index maximises the distance.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Set with a one-step delay" time="O(n)" space="O(min(n, k))" >}}
<p><b>Idea.</b> only remainders from at least two prefixes back may match. Insert the <b>previous</b> remainder after checking the current one, so the immediately preceding prefix is never in the Set yet.</p>

<ol><li>rem = (rem + x) % k.</li><li>rem in seen → true.</li><li>Insert prev; prev = rem.</li></ol>

```swift
func checkSubarraySum(_ nums: [Int], _ k: Int) -> Bool {
    var seen = Set<Int>(), prev = 0, rem = 0
    for x in nums {
        rem = (rem + x) % k
        if seen.contains(rem) { return true }
        seen.insert(prev)  // the prefix two steps back is now allowed
        prev = rem
    }
    return false
}
```

<p class="dsa-note">Enforces the length rule without storing indices.</p><p class="dsa-why"><b>Why can't we overwrite first[r]?</b> A later index with the same remainder gives a shorter stretch; keeping the earliest keeps the length check as easy to pass as possible.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[23, 2, 4, 6, 7]</code>, k = 6 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>rem</th><th>first[rem]</th><th>Distance</th><th>Result</th></tr></thead><tbody><tr><td>0</td><td>23</td><td>5</td><td>—</td><td>—</td><td>store 5 → 0</td></tr><tr><td>1</td><td>2</td><td>1</td><td>—</td><td>—</td><td>store 1 → 1</td></tr><tr class="hit"><td>2</td><td>4</td><td>5</td><td>0</td><td>2</td><td>true ✓ ([2, 4])</td></tr></tbody></table></div>

<p class="dsa-note">Remainder 5 repeats two steps later: 2 + 4 = 6.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every subarray</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>First index map</td><td>O(n)</td><td>O(min(n, k))</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Delayed Set</td><td>O(n)</td><td>O(min(n, k))</td><td>No indices needed</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Multiple of k with a <b>minimum length</b> → prefix remainders, keep the <b>first index</b>, check the distance.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Two zeros in a row → true · a single element divisible by k doesn't count · huge k (remainders just equal sums).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/subarray-sums-divisible-by-k/">#974 Subarray Sums Divisible by K</a> · <a href="/notes/dsa/prefix-sum/subarray-sum-equals-k/">#560 Subarray Sum Equals K</a> · #1590 Make Sum Divisible by P</p></div><div class="tk hue-green"><span class="num">In one line</span><p>first = [0: −1]; rem = (rem + x) % k; seen → true if i − first ≥ 2; else store i. O(n).</p></div></div>
