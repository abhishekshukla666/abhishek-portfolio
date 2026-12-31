---
{
 "title": "Contains Duplicate",
 "lc": 217,
 "difficulty": "Easy",
 "tags": [
  "Set",
  "Early exit"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Lookup and complement",
 "weight": 3,
 "technique": "Set insert, stop on repeat",
 "description": "Return true if any value appears at least twice.",
 "problem": [
  "Return <code>true</code> if any value appears <b>at least twice</b>.",
  "Like a guest list at the door: the moment someone gives a name that's already ticked, you know there's a duplicate."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; −10⁹ ≤ nums[i] ≤ 10⁹."
 ],
 "example": "Input:  [1, 2, 3, 1]\nOutput: true\n\nInput:  [1, 2, 3, 4]\nOutput: false",
 "exampleNote": "1 appears twice in the first case.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Two Sum",
  "url": "/notes/dsa/hashing-and-frequency-counting/two-sum/"
 },
 "next": {
  "title": "Contains Duplicate II",
  "url": "/notes/dsa/hashing-and-frequency-counting/contains-duplicate-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> check every i &lt; j for equal values.</p>

<ol><li>Two loops; equal → true.</li></ol>

```swift
func containsDuplicate(_ nums: [Int]) -> Bool {
    for i in nums.indices {
        for j in (i + 1)..<nums.count where nums[i] == nums[j] {
            return true
        }
    }
    return false
}
```

<p class="dsa-note">5 × 10⁹ comparisons at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort, then check neighbours" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> after sorting, equal values are next to each other.</p>

<ol><li>Sort.</li><li>Any <code>a[i] == a[i - 1]</code> → true.</li></ol>

```swift
func containsDuplicate(_ nums: [Int]) -> Bool {
    let a = nums.sorted()
    for i in a.indices.dropFirst() where a[i] == a[i - 1] {
        return true
    }
    return false
}
```

<p class="dsa-note">No hashing; the copy and sort dominate.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Set with early exit" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> insert each value; <code>insert</code> tells you whether it was already there, so you can stop at the first repeat.</p>

<ol><li><code>seen.insert(x).inserted == false</code> → true.</li></ol>

```swift
func containsDuplicate(_ nums: [Int]) -> Bool {
    var seen = Set<Int>()
    seen.reserveCapacity(nums.count)
    for x in nums where !seen.insert(x).inserted {
        return true
    }
    return false
}
```

<p class="dsa-note">Stops as soon as the answer is known.</p><p class="dsa-why"><b>Swift one-liner:</b> <code>Set(nums).count != nums.count</code> is correct and short, but always hashes the whole array. The loop returns at the first duplicate.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 3, 1]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Already in seen?</th><th>seen after</th></tr></thead><tbody><tr><td>1</td><td class=mono>no</td><td class=mono>{1}</td></tr><tr><td>2</td><td class=mono>no</td><td class=mono>{1, 2}</td></tr><tr><td>3</td><td class=mono>no</td><td class=mono>{1, 2, 3}</td></tr><tr class="hit"><td>1</td><td class=mono>yes → true ✓</td><td class=mono>—</td></tr></tbody></table></div>

<p class="dsa-note">Four steps; on [1, 1, …] it would stop after two.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every pair</td><td>O(n²)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort + neighbours</td><td>O(n log n)</td><td>O(n)</td><td>No hashing allowed</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Set, early exit</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Has this been seen before?" → a <b>Set</b>; use the result of <code>insert</code> to exit early.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One element → false · all equal → true at index 1 · large negative and positive values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/contains-duplicate-ii/">#219 Contains Duplicate II</a> · <a href="/notes/dsa/sorting/contains-duplicate-iii/">#220 Contains Duplicate III</a> · <a href="/notes/dsa/cyclic-sort/find-the-duplicate-number/">#287 Find the Duplicate Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>for x: if !seen.insert(x).inserted return true. O(n) time, O(n) space.</p></div></div>
