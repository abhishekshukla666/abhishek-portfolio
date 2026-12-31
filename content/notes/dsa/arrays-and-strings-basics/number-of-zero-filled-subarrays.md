---
{
 "title": "Number of Zero-Filled Subarrays",
 "lc": 2348,
 "difficulty": "Medium",
 "tags": [
  "Count runs",
  "Ending here"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Traversal and counting",
 "weight": 8,
 "technique": "Count run lengths",
 "description": "Count the contiguous subarrays made only of zeros.",
 "problem": [
  "Count the contiguous subarrays made <b>only of zeros</b>.",
  "Each new zero in a run starts as many new all-zero subarrays as the run is long so far: one for itself, plus one for each zero just before it."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; −10⁹ ≤ nums[i] ≤ 10⁹.",
  "The answer can pass 2³¹: Swift's 64-bit Int is fine."
 ],
 "example": "Input:  nums = [1, 3, 0, 0, 2, 0, 0, 4]\nOutput: 6\n\nInput:  nums = [0, 0, 0, 2, 0, 0]\nOutput: 9",
 "exampleNote": "Each run of 2 zeros gives [0], [0], [0, 0] → 3; two runs → 6.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Count Binary Substrings",
  "url": "/notes/dsa/arrays-and-strings-basics/count-binary-substrings/"
 },
 "next": {
  "title": "Shuffle the Array",
  "url": "/notes/dsa/arrays-and-strings-basics/shuffle-the-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Extend from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each index, walk right while the values are zero; each step is one more subarray.</p>

<ol><li>For each start i.</li><li>While <code>nums[j] == 0</code>: count += 1, j += 1.</li></ol>

```swift
func zeroFilledSubarray(_ nums: [Int]) -> Int {
    var count = 0
    for i in nums.indices {
        var j = i
        while j < nums.count && nums[j] == 0 {
            count += 1
            j += 1
        }
    }
    return count
}
```

<p class="dsa-note">An array of all zeros costs n²/2 steps.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Run lengths with L(L+1)/2" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> a run of L zeros holds 1 + 2 + … + L = L(L + 1)/2 subarrays. Add that when each run ends.</p>

<ol><li>Zero → <code>run += 1</code>.</li><li>Non-zero → add <code>run * (run + 1) / 2</code>, reset.</li><li>Close the last run after the loop.</li></ol>

```swift
func zeroFilledSubarray(_ nums: [Int]) -> Int {
    var total = 0, run = 0
    for x in nums {
        if x == 0 {
            run += 1
        } else {
            total += run * (run + 1) / 2
            run = 0
        }
    }
    return total + run * (run + 1) / 2  // close the last run
}
```

<p class="dsa-note">Easy to forget the final run.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Add the run length every step" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the zero that makes the run <code>run</code> long ends exactly <code>run</code> all-zero subarrays. Add it on every step.</p>

<ol><li><code>run = (x == 0) ? run + 1 : 0</code>.</li><li><code>total += run</code>.</li></ol>

```swift
func zeroFilledSubarray(_ nums: [Int]) -> Int {
    var total = 0, run = 0
    for x in nums {
        run = (x == 0) ? run + 1 : 0
        total += run  // all-zero subarrays ending here
    }
    return total
}
```

<p class="dsa-note">Same maths as Approach 2, with no end-of-array special case.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 3, 0, 0, 2, 0, 0, 4]</code></p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>run</th><th>total</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>3</td><td>0</td><td>0</td></tr><tr><td>2</td><td>0</td><td>1</td><td>1</td></tr><tr><td>3</td><td>0</td><td>2</td><td>3</td></tr><tr><td>4</td><td>2</td><td>0</td><td>3</td></tr><tr><td>5</td><td>0</td><td>1</td><td>4</td></tr><tr><td>6</td><td>0</td><td>2</td><td>6</td></tr><tr class="hit"><td>7</td><td>4</td><td>0</td><td>6 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each run adds 1 + 2 = 3.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Extend from each start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Run length formula</td><td>O(n)</td><td>O(1)</td><td>Shows the maths</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Add run every step</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Count subarrays where every element meets X" → subarrays <b>ending at i</b> = current run length; sum them.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No zeros → 0 · all zeros → n(n + 1)/2, about 5 × 10⁹ for n = 10⁵ · negatives aren't zero · run at the very end (Approach 2).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1513 Number of Substrings With Only 1s · #413 Arithmetic Slices · #2110 Number of Smooth Descent Periods</p></div><div class="tk hue-green"><span class="num">In one line</span><p>run = zero ? run + 1 : 0; total += run. Each zero ends run new subarrays. O(n), O(1).</p></div></div>
