---
{
 "title": "Majority Element II",
 "lc": 229,
 "difficulty": "Medium",
 "tags": [
  "Boyer–Moore ×2",
  "Verify pass"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Majority voting (Boyer-Moore)",
 "weight": 15,
 "technique": "Two-candidate voting",
 "description": "Return every value that appears more than n / 3 times. There can be at most two.",
 "problem": [
  "Return <b>every</b> value that appears <b>more than n / 3 times</b>. There can be at most two.",
  "Like an election where three different votes cancel each other out: anyone with over a third of the votes survives the cancelling."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 × 10⁴; −10⁹ ≤ nums[i] ≤ 10⁹.",
  "Follow-up: O(n) time and O(1) space."
 ],
 "example": "Input:  [3, 2, 3]\nOutput: [3]\n\nInput:  [1, 2]\nOutput: [1, 2]",
 "exampleNote": "n / 3 rounds down: with n = 2, appearing once is already more than 0.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Majority Element",
  "url": "/notes/dsa/arrays-and-strings-basics/majority-element/"
 },
 "next": {
  "title": "Reverse Words in a String",
  "url": "/notes/dsa/arrays-and-strings-basics/reverse-words-in-a-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count each distinct value" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each value not yet reported, count it with a full scan.</p>

<ol><li>Skip values already in the result.</li><li>Count; more than n / 3 → add.</li></ol>

```swift
func majorityElement(_ nums: [Int]) -> [Int] {
    var result: [Int] = []
    for x in nums where !result.contains(x) {
        let count = nums.reduce(0) { $0 + ($1 == x ? 1 : 0) }
        if count > nums.count / 3 { result.append(x) }
    }
    return result
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Frequency map" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> count everything in a dictionary, then keep the keys above n / 3.</p>

<ol><li><code>freq[x, default: 0] += 1</code>.</li><li>Filter counts &gt; n / 3.</li></ol>

```swift
func majorityElement(_ nums: [Int]) -> [Int] {
    var freq: [Int: Int] = [:]
    for x in nums { freq[x, default: 0] += 1 }
    return freq.filter { $0.value > nums.count / 3 }
        .map(\.key)
}
```

<p class="dsa-note">Linear, but up to n distinct keys.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two candidates, then verify" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep two candidates with counts. A value different from both cancels one vote from each. Survivors are the only possible answers, so a second pass confirms them.</p>

<ol><li>Matches a candidate → its count + 1.</li><li>A count is 0 → adopt x there.</li><li>Else → both counts − 1; then verify both.</li></ol>

```swift
func majorityElement(_ nums: [Int]) -> [Int] {
    var c1 = 0, c2 = 1, n1 = 0, n2 = 0  // c1 != c2
    for x in nums {
        if x == c1 { n1 += 1 }
        else if x == c2 { n2 += 1 }
        else if n1 == 0 { c1 = x; n1 = 1 }
        else if n2 == 0 { c2 = x; n2 = 1 }
        else { n1 -= 1; n2 -= 1 }  // cancel a triple
    }
    return [c1, c2].filter { c in
        nums.reduce(0) { $0 + ($1 == c ? 1 : 0) } > nums.count / 3
    }
}
```

<p class="dsa-note">Starting the candidates at different values (0 and 1) keeps them distinct.</p><p class="dsa-why"><b>Why verify?</b> The first pass only guarantees that a real answer survives as a candidate; a survivor can still be fake ([1, 2, 3] leaves two candidates, neither valid). Each cancel removes three different votes, and a value with over n / 3 votes can't lose them all.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[3, 2, 3]</code> · approach 3 (start: c1 = 0, c2 = 1)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Branch</th><th>c1 / n1</th><th>c2 / n2</th></tr></thead><tbody><tr><td>3</td><td class=mono>adopt as c1</td><td class=mono>3 / 1</td><td class=mono>1 / 0</td></tr><tr><td>2</td><td class=mono>adopt as c2</td><td class=mono>3 / 1</td><td class=mono>2 / 1</td></tr><tr><td>3</td><td class=mono>x == c1</td><td class=mono>3 / 2</td><td class=mono>2 / 1</td></tr><tr class="hit"><td>verify</td><td class=mono>3 appears 2 times &gt; 1; 2 appears 1 time</td><td class=mono>—</td><td class=mono>→ [3] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Candidate 2 survives the first pass but fails verification.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count each value</td><td>O(n²)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Frequency map</td><td>O(n)</td><td>O(n)</td><td>Simple and linear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two-candidate voting</td><td>O(n)</td><td>O(1)</td><td>The follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"More than n / k times" → at most k − 1 answers; keep <b>k − 1 candidates</b> with counts, cancel k distinct votes at a time, then verify.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → that value · [1, 2] → both · all values equal · candidates must stay distinct (check <code>x == c2</code> before adopting into c1).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/majority-element/">#169 Majority Element</a> · #1150 Check If a Number Is Majority Element in a Sorted Array · #2404 Most Frequent Even Element</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Two candidates + counts. Match → +1; empty slot → adopt; else both −1. Then count both again and keep those above n / 3. O(n), O(1).</p></div></div>
