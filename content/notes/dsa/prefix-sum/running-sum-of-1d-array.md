---
{
 "title": "Running Sum of 1d Array",
 "lc": 1480,
 "difficulty": "Easy",
 "tags": [
  "Prefix sum",
  "In place"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Basic prefix sum",
 "weight": 1,
 "technique": "Each value adds the previous total",
 "description": "Return the running sum: result[i] = nums[0] + … + nums[i].",
 "problem": [
  "Return the running sum: <code>result[i] = nums[0] + … + nums[i]</code>.",
  "Like a bank balance after each transaction: the new balance is the old balance plus today's amount."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; −10⁶ ≤ nums[i] ≤ 10⁶."
 ],
 "example": "[1, 2, 3, 4]    → [1, 3, 6, 10]\n[1, 1, 1, 1, 1] → [1, 2, 3, 4, 5]\n[3, 1, 2, 10, 1] → [3, 4, 6, 16, 17]",
 "exampleNote": "This array is the prefix sum the rest of the topic builds on.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra"
 },
 "prev": null,
 "next": {
  "title": "Range Sum Query - Immutable",
  "url": "/notes/dsa/prefix-sum/range-sum-query-immutable/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sum each prefix from scratch" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> for each i, add up nums[0…i] again.</p>

<ol><li>result[i] = sum of nums[...i].</li></ol>

```swift
func runningSum(_ nums: [Int]) -> [Int] {
    nums.indices.map { nums[...$0].reduce(0, +) }
}
```

<p class="dsa-note">Ignores that each total extends the previous one.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Carry a running total" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep one total; add each value and append it.</p>

<ol><li>sum += x; append sum.</li></ol>

```swift
func runningSum(_ nums: [Int]) -> [Int] {
    var result: [Int] = [], sum = 0
    result.reserveCapacity(nums.count)
    for x in nums {
        sum += x
        result.append(sum)
    }
    return result
}
```

<p class="dsa-note">One pass into a new array.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="In place: add the previous slot" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> a[i] += a[i − 1] turns the array into its own running sum, left to right.</p>

<ol><li>For i from 1: a[i] += a[i − 1].</li></ol>

```swift
func runningSum(_ nums: [Int]) -> [Int] {
    var a = nums  // parameters are immutable in Swift
    for i in a.indices.dropFirst() {
        a[i] += a[i - 1]
    }
    return a
}
```

<p class="dsa-note">No extra array beyond the copy LeetCode already gives you.</p><p class="dsa-why"><b>Swift note:</b> the standard library has no <code>scan</code>; <code>reduce(into:)</code> can build it: <code>nums.reduce(into: []) { $0.append(($0.last ?? 0) + $1) }</code>.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 3, 4]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>a[i − 1]</th><th>a[i] after</th><th>Array</th></tr></thead><tbody><tr><td>1</td><td class=mono>1</td><td class=mono>2 + 1 = 3</td><td class=mono>[1, 3, 3, 4]</td></tr><tr><td>2</td><td class=mono>3</td><td class=mono>3 + 3 = 6</td><td class=mono>[1, 3, 6, 4]</td></tr><tr class="hit"><td>3</td><td class=mono>6</td><td class=mono>4 + 6 = 10</td><td class=mono>[1, 3, 6, 10] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each step uses the slot just finished.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>From scratch</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Running total</td><td>O(n)</td><td>O(n)</td><td>Keep the input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>In place</td><td>O(n)</td><td>O(1) extra</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Total so far at each position" → <b>running sum</b>; the foundation of every prefix-sum trick.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · negatives · values up to 10⁶ × 1000 fit easily.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/range-sum-query-immutable/">#303 Range Sum Query - Immutable</a> · <a href="/notes/dsa/prefix-sum/find-pivot-index/">#724 Find Pivot Index</a> · #2574 Left and Right Sum Differences</p></div><div class="tk hue-green"><span class="num">In one line</span><p>For i from 1: a[i] += a[i − 1]. O(n), O(1) extra.</p></div></div>
