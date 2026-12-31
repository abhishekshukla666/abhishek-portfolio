---
{
 "title": "Majority Element",
 "lc": 169,
 "difficulty": "Easy",
 "tags": [
  "Boyer–Moore voting",
  "Counting"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Majority voting (Boyer-Moore)",
 "weight": 14,
 "technique": "Boyer–Moore voting",
 "description": "Return the value that appears more than n / 2 times. The input always has one.",
 "problem": [
  "Return the value that appears <b>more than n / 2 times</b>. The input always has one.",
  "Like an election where every vote for someone else cancels one vote for the leader: the majority candidate has too many votes to be wiped out."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 × 10⁴; −10⁹ ≤ nums[i] ≤ 10⁹.",
  "Follow-up: O(n) time and O(1) space."
 ],
 "example": "Input:  nums = [3, 2, 3]\nOutput: 3\n\nInput:  nums = [2, 2, 1, 1, 1, 2, 2]\nOutput: 2",
 "exampleNote": "In the second case 2 appears 4 times out of 7, more than 7 / 2 = 3.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Increasing Triplet Subsequence",
  "url": "/notes/dsa/arrays-and-strings-basics/increasing-triplet-subsequence/"
 },
 "next": {
  "title": "Majority Element II",
  "url": "/notes/dsa/arrays-and-strings-basics/majority-element-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count every value" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each value, count how often it appears with a second scan. Stop at the first one above n / 2.</p>

<ol><li>For each x.</li><li>Count matches in the whole array.</li><li>count > n / 2 → return x.</li></ol>

```swift
func majorityElement(_ nums: [Int]) -> Int {
    for x in nums {
        var count = 0
        for y in nums where y == x { count += 1 }
        if count > nums.count / 2 { return x }
    }
    return -1  // unreachable: a majority always exists
}
```

<p class="dsa-note">5 × 10⁴ elements → up to 2.5 × 10⁹ comparisons.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Frequency map" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> one pass with a dictionary of counts. Return as soon as a count passes n / 2.</p>

<ol><li><code>freq[x, default: 0] += 1</code>.</li><li><code>freq[x]! &gt; n / 2</code> → return x.</li></ol>

```swift
func majorityElement(_ nums: [Int]) -> Int {
    var freq: [Int: Int] = [:]
    for x in nums {
        freq[x, default: 0] += 1
        if freq[x]! > nums.count / 2 { return x }
    }
    return -1
}
```

<p class="dsa-note">Sorting and taking <code>nums[n / 2]</code> also works: O(n log n), no map.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Boyer–Moore voting" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep one <code>candidate</code> and a <code>count</code>. Same value → +1, different → −1. When the count hits 0, the next value becomes the candidate.</p>

<ol><li><code>count == 0</code> → <code>candidate = x</code>.</li><li><code>count += (x == candidate) ? 1 : -1</code>.</li></ol>

```swift
func majorityElement(_ nums: [Int]) -> Int {
    var candidate = 0, count = 0
    for x in nums {
        if count == 0 { candidate = x }
        count += (x == candidate) ? 1 : -1
    }
    return candidate
}
```

<p class="dsa-note">The survivor is the majority.</p><p class="dsa-why"><b>Why it works:</b> every −1 pairs one majority vote with one other vote. The majority has more than half the votes, so it can't be fully cancelled. Without the guarantee, add a second pass to confirm the candidate.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[2, 2, 1, 1, 1, 2, 2]</code></p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>count before</th><th>candidate</th><th>count after</th></tr></thead><tbody><tr><td>0</td><td>2</td><td>0 → reset</td><td>2</td><td>1</td></tr><tr><td>1</td><td>2</td><td>1</td><td>2</td><td>2</td></tr><tr><td>2</td><td>1</td><td>2</td><td>2</td><td>1</td></tr><tr><td>3</td><td>1</td><td>1</td><td>2</td><td>0</td></tr><tr><td>4</td><td>1</td><td>0 → reset</td><td>1</td><td>1</td></tr><tr><td>5</td><td>2</td><td>1</td><td>1</td><td>0</td></tr><tr class="hit"><td>6</td><td>2</td><td>0 → reset</td><td>2</td><td>1 → return 2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The candidate flips twice, yet 2 is the one left standing at the end.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count every value</td><td>O(n²)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Frequency map</td><td>O(n)</td><td>O(n)</td><td>Also gives every frequency</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Boyer–Moore voting</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Appears more than n / 2 times" → <b>cancel pairs</b> with a voting counter; more than n / 3 → two candidates.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → that value · all values the same · negatives work the same way · no guaranteed majority → verify the candidate with a second pass.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/majority-element-ii/">#229 Majority Element II</a> · #1150 Check If a Number Is Majority Element in a Sorted Array · #2404 Most Frequent Even Element</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Candidate + count. Count 0 → adopt x. Same → +1, different → −1. The majority survives because it outnumbers everyone else combined. O(n), O(1).</p></div></div>
