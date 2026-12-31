---
{
 "title": "Find the Duplicate Number",
 "lc": 287,
 "difficulty": "Medium",
 "tags": [
  "Cycle detection",
  "Pigeonhole"
 ],
 "chapter": "Cyclic Sort",
 "chapterNum": "09",
 "chapterSlug": "cyclic-sort",
 "hue": "teal",
 "subtopic": "",
 "weight": 4,
 "technique": "Floyd's tortoise and hare",
 "description": "nums has n + 1 values, each in 1…n, so at least one repeats; exactly one value repeats (possibly many times). Return it without modifying nums and with O(1",
 "problem": [
  "<code>nums</code> has n + 1 values, each in 1…n, so at least one repeats; exactly one value repeats (possibly many times). Return it <b>without modifying</b> nums and with O(1) extra space.",
  "Read each value as a pointer: index i points to index nums[i]. Two indices point at the same place (the duplicate), so following the pointers from index 0 must fall into a loop, and the loop's entrance is the duplicate."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; nums.count = n + 1.",
  "Follow-up: O(n) time, O(1) space, no changes to nums."
 ],
 "example": "[1, 3, 4, 2, 2] → 2\n[3, 1, 3, 4, 2] → 3\n[3, 3, 3, 3, 3] → 3",
 "exampleNote": "The duplicate can appear more than twice.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Set Mismatch",
  "url": "/notes/dsa/cyclic-sort/set-mismatch/"
 },
 "next": {
  "title": "First Missing Positive",
  "url": "/notes/dsa/cyclic-sort/first-missing-positive/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Cyclic sort on a copy" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the topic's move: swap each value v to index v − 1. When the home already holds v and it isn't this slot, v is the duplicate.</p>

<ol><li>home = a[i] − 1.</li><li>a[home] == a[i]: if home ≠ i return a[i], else i += 1.</li><li>Otherwise swap.</li></ol>

```swift
func findDuplicate(_ nums: [Int]) -> Int {
    var a = nums  // a copy: the input must stay unchanged
    var i = 0
    while true {
        let home = a[i] - 1
        if a[home] == a[i] {
            if home != i { return a[i] }  // a copy is already home
            i += 1
        } else {
            a.swapAt(i, home)
        }
    }
}
```

<p class="dsa-note">Fast, but it rearranges the array, so it needs a copy (the input must stay unchanged).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Binary search on the value (pigeonhole)" time="O(n log n)" space="O(1)" >}}
<p><b>Idea.</b> count how many values are ≤ mid. Without a duplicate at or below mid, that count is at most mid; if it's more, the duplicate is in 1…mid.</p>

<ol><li>lo = 1, hi = n.</li><li>count(≤ mid) &gt; mid → hi = mid; else lo = mid + 1.</li><li>Return lo.</li></ol>

```swift
func findDuplicate(_ nums: [Int]) -> Int {
    var lo = 1, hi = nums.count - 1
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        let count = nums.filter { $0 <= mid }.count
        if count > mid { hi = mid } else { lo = mid + 1 }
    }
    return lo
}
```

<p class="dsa-note">Respects every constraint, at a log factor.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Floyd's cycle detection" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> treat i → nums[i] as a linked list starting at 0. The duplicate has two incoming pointers, so it's where a cycle begins. Phase 1: slow moves 1 step and fast 2 until they meet inside the cycle. Phase 2: restart slow at 0 and move both 1 step; they meet at the entrance.</p>

<ol><li>slow = nums[0], fast = nums[nums[0]]; until equal: slow 1 step, fast 2.</li><li>slow = 0; move both 1 step until equal.</li><li>That index is the duplicate.</li></ol>

```swift
func findDuplicate(_ nums: [Int]) -> Int {
    var slow = nums[0], fast = nums[nums[0]]
    while slow != fast {  // phase 1: meet inside the cycle
        slow = nums[slow]
        fast = nums[nums[fast]]
    }
    slow = 0
    while slow != fast {  // phase 2: meet at the entrance
        slow = nums[slow]
        fast = nums[fast]
    }
    return slow
}
```

<p class="dsa-note">The answer to every follow-up.</p><p class="dsa-why"><b>Why do they meet at the entrance?</b> If the entrance is μ steps from 0 and the meeting point is k steps into a cycle of length λ, then μ + k is a multiple of λ. So walking μ more steps from the meeting point lands on the entrance, exactly when the restarted pointer gets there.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 3, 4, 2, 2]</code> (0 → 1 → 3 → 2 → 4 → 2 …) · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Phase</th><th>slow</th><th>fast</th></tr></thead><tbody><tr><td>1 (start)</td><td>1</td><td>3</td></tr><tr><td>1</td><td>3</td><td>4</td></tr><tr><td>1</td><td>2</td><td>4</td></tr><tr><td>1</td><td>4</td><td>4 → meet</td></tr><tr><td>2</td><td>0 → 1 → 3 → 2</td><td>4 → 2 → 4 → 2</td></tr><tr class="hit"><td>2</td><td>2</td><td>2 → entrance = 2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Index 2 is reached from both 3 and 4: two pointers into it.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Cyclic sort on a copy</td><td>O(n)</td><td>O(n)</td><td>If modifying were allowed</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Binary search on value</td><td>O(n log n)</td><td>O(1)</td><td>Meets constraints</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Floyd's cycle</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Values 1…n in n + 1 slots, <b>read-only</b>, O(1) space → treat values as pointers and find the <b>cycle entrance</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicate appears many times · duplicate is 1 or n · n = 1 ([1, 1]).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/linked-list-cycle-ii/">#142 Linked List Cycle II</a> · <a href="/notes/dsa/cyclic-sort/first-missing-positive/">#41 First Missing Positive</a> · #442 Find All Duplicates in an Array</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Phase 1: slow = nums[slow], fast = nums[nums[fast]] until equal. Phase 2: slow = 0; step both until equal.</p></div></div>
