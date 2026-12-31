---
{
 "title": "Longest Consecutive Sequence",
 "lc": 128,
 "difficulty": "Medium",
 "tags": [
  "Set",
  "Sequence starts"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Lookup and complement",
 "weight": 6,
 "technique": "Start only at sequence starts",
 "description": "Return the length of the longest run of consecutive integers (x, x + 1, x + 2, …) found anywhere in the unsorted array, in O(n) time.",
 "problem": [
  "Return the length of the longest run of <b>consecutive integers</b> (x, x + 1, x + 2, …) found anywhere in the unsorted array, in <b>O(n)</b> time.",
  "Like a jumbled pile of numbered tiles: count each run only from its first tile, the one with no tile just below it."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁵; −10⁹ ≤ nums[i] ≤ 10⁹.",
  "Must run in O(n)."
 ],
 "example": "Input:  [100, 4, 200, 1, 3, 2]\nOutput: 4\n\nInput:  [0,3,7,2,5,8,4,6,0,1]\nOutput: 9",
 "exampleNote": "1, 2, 3, 4 is the longest run in the first case.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Intersection of Two Arrays II",
  "url": "/notes/dsa/hashing-and-frequency-counting/intersection-of-two-arrays-ii/"
 },
 "next": {
  "title": "Valid Sudoku",
  "url": "/notes/dsa/hashing-and-frequency-counting/valid-sudoku/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count up from every value" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> from each value, walk x + 1, x + 2, … while they're in a Set.</p>

<ol><li>Put values in a Set.</li><li>From each x, extend upward and record the length.</li></ol>

```swift
func longestConsecutive(_ nums: [Int]) -> Int {
    let set = Set(nums)
    var best = 0
    for x in nums {
        var y = x
        while set.contains(y + 1) { y += 1 }
        best = max(best, y - x + 1)
    }
    return best
}
```

<p class="dsa-note">A long run is re-walked from every one of its members.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort, then count runs" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> after sorting (and skipping duplicates), consecutive values sit next to each other.</p>

<ol><li>Sort the distinct values.</li><li><code>a[i] == a[i - 1] + 1</code> → run += 1; else run = 1.</li></ol>

```swift
func longestConsecutive(_ nums: [Int]) -> Int {
    let a = Set(nums).sorted()
    guard !a.isEmpty else { return 0 }
    var best = 1, run = 1
    for i in a.indices.dropFirst() {
        run = a[i] == a[i - 1] + 1 ? run + 1 : 1
        best = max(best, run)
    }
    return best
}
```

<p class="dsa-note">Simple, but breaks the O(n) requirement.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Walk only from sequence starts" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> x starts a run only if x − 1 is absent. Walking up only from starts means every value is visited at most twice in total.</p>

<ol><li>Set of values.</li><li>Skip x when <code>x - 1</code> is in the set.</li><li>From each start, walk up and record the length.</li></ol>

```swift
func longestConsecutive(_ nums: [Int]) -> Int {
    let set = Set(nums)
    var best = 0
    for x in set where !set.contains(x - 1) {  // a run starts
        var y = x
        while set.contains(y + 1) { y += 1 }
        best = max(best, y - x + 1)
    }
    return best
}
```

<p class="dsa-note">Iterate the Set, not the array, so duplicate starts aren't walked twice.</p><p class="dsa-why"><b>Why O(n)?</b> The inner while loop only runs from starts, and each run is walked once from its start. Across all starts, the walks cover each value once: n steps in total, plus n Set checks.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[100, 4, 200, 1, 3, 2]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>x − 1 in set?</th><th>Action</th><th>Run length</th></tr></thead><tbody><tr><td>100</td><td>no</td><td>start: 100</td><td>1</td></tr><tr><td>4</td><td>yes (3)</td><td>skip</td><td>—</td></tr><tr><td>200</td><td>no</td><td>start: 200</td><td>1</td></tr><tr><td>1</td><td>no</td><td>start: 1 → 2 → 3 → 4</td><td>4</td></tr><tr class="hit"><td>3, 2</td><td>yes</td><td>skip</td><td>best = 4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Only 1, 100 and 200 start a walk; 2, 3, 4 are visited once, inside 1's walk.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count up from every value</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort</td><td>O(n log n)</td><td>O(n)</td><td>If O(n) isn't required</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Starts only</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Longest run of consecutive values, unsorted, O(n)" → a <b>Set</b>, and walk only from values whose predecessor is missing.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty array → 0 · duplicates · negative values · all values equal → 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#298 Binary Tree Longest Consecutive Sequence · #674 Longest Continuous Increasing Subsequence · #2501 Longest Square Streak</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Set of values; for x with x − 1 absent, walk x + 1, x + 2… and take the longest. O(n).</p></div></div>
