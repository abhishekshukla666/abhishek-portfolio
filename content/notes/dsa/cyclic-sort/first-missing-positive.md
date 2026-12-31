---
{
 "title": "First Missing Positive",
 "lc": 41,
 "difficulty": "Hard",
 "tags": [
  "Index as hash",
  "Cyclic placement"
 ],
 "chapter": "Cyclic Sort",
 "chapterNum": "09",
 "chapterSlug": "cyclic-sort",
 "hue": "teal",
 "subtopic": "",
 "weight": 5,
 "technique": "Index as hash",
 "description": "Return the smallest positive integer not in nums, in O(n) time and O(1) extra space.",
 "problem": [
  "Return the <b>smallest positive integer not in</b> <code>nums</code>, in O(n) time and O(1) extra space.",
  "n chairs numbered 1 to n: seat each value v on chair v. The first chair without its own number is the answer."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; values fit in a 32-bit Int.",
  "Key fact: the answer is always in 1…n + 1."
 ],
 "example": "Input:  nums = [3, 4, -1, 1]\nOutput: 2\n\nInput:  nums = [7, 8, 9, 11, 12]\nOutput: 1",
 "exampleNote": "With n values, at best 1…n are all present, so the answer is n + 1 at most.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find the Duplicate Number",
  "url": "/notes/dsa/cyclic-sort/find-the-duplicate-number/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try 1, 2, 3, … with a search" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> start at 1 and keep going while the array contains the candidate.</p>

<ol><li><code>candidate = 1</code>.</li><li>While <code>nums.contains(candidate)</code>: candidate += 1.</li></ol>

```swift
func firstMissingPositive(_ nums: [Int]) -> Int {
    var candidate = 1
    while nums.contains(candidate) { candidate += 1 }
    return candidate
}
```

<p class="dsa-note">Up to n + 1 searches of n elements.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Set lookup" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> put everything in a Set, then check 1…n + 1 in order.</p>

<ol><li><code>seen = Set(nums)</code>.</li><li>First v in 1…n + 1 not in seen.</li></ol>

```swift
func firstMissingPositive(_ nums: [Int]) -> Int {
    let seen = Set(nums)
    for v in 1...(nums.count + 1) where !seen.contains(v) {
        return v
    }
    return nums.count + 1
}
```

<p class="dsa-note">Linear, but breaks the O(1) space rule.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Place each value at its home index" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> value v belongs at index v − 1. Swap values home until every in-range value sits there; the first index i holding the wrong value means i + 1 is missing.</p>

<ol><li>While <code>1 ≤ nums[i] ≤ n</code> and not home → swap it home.</li><li>Scan: first <code>nums[i] != i + 1</code> → return i + 1.</li><li>All placed → n + 1.</li></ol>

```swift
func firstMissingPositive(_ nums: [Int]) -> Int {
    var nums = nums  // LeetCode passes nums by value
    let n = nums.count
    for i in 0..<n {
        // value v lives at index v - 1
        while nums[i] > 0 && nums[i] <= n && nums[nums[i] - 1] != nums[i] {
            let home = nums[i] - 1
            nums.swapAt(i, home)
        }
    }
    for i in 0..<n where nums[i] != i + 1 {
        return i + 1
    }
    return n + 1
}
```

<p class="dsa-note">Each swap seats one value for good, so there are at most n swaps in total.</p><p class="dsa-why"><b>Why check <code>nums[home] != nums[i]</code>?</b> With duplicates like [1, 1], the value is already home, and swapping equal values would loop forever. Note: <code>var nums = nums</code> copies the input once, because LeetCode's Swift signature isn't <code>inout</code>.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[3, 4, -1, 1]</code>, n = 4</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Action</th><th>Array after</th></tr></thead><tbody><tr><td>0</td><td class=mono>3 → home 2: swapAt(0, 2)</td><td class=mono>[-1, 4, 3, 1]</td></tr><tr><td>0</td><td class=mono>−1 out of range → next</td><td class=mono>[-1, 4, 3, 1]</td></tr><tr><td>1</td><td class=mono>4 → home 3: swapAt(1, 3)</td><td class=mono>[-1, 1, 3, 4]</td></tr><tr><td>1</td><td class=mono>1 → home 0: swapAt(1, 0)</td><td class=mono>[1, -1, 3, 4]</td></tr><tr><td>2, 3</td><td class=mono>3 and 4 already home</td><td class=mono>[1, -1, 3, 4]</td></tr><tr class="hit"><td>scan</td><td class=mono>index 1 holds −1, not 2</td><td class=mono>return 2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Index 1 should hold 2; it doesn't, so 2 is the first missing positive.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Try 1, 2, 3, …</td><td>O(n²)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Set lookup</td><td>O(n)</td><td>O(n)</td><td>When space is free</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Cyclic placement</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Values meant to be <b>1…n</b> + O(1) space → <b>use the index as the hash</b>: cyclic sort, or mark presence by negating.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All negative → 1 · [1…n] complete → n + 1 · duplicates [1, 1] → 2 · huge values are ignored · 0 isn't positive.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/cyclic-sort/find-all-numbers-disappeared-in-an-array/">#448 Find All Numbers Disappeared in an Array</a> · <a href="/notes/dsa/cyclic-sort/find-the-duplicate-number/">#287 Find the Duplicate Number</a> · <a href="/notes/dsa/cyclic-sort/missing-number/">#268 Missing Number</a> · #442 Find All Duplicates</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Answer is in 1…n + 1. Swap each in-range value v to index v − 1 (skip if already there). First index i with nums[i] ≠ i + 1 → i + 1; else n + 1. O(n), O(1).</p></div></div>
