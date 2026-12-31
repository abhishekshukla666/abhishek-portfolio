---
{
 "title": "Two Sum",
 "lc": 1,
 "difficulty": "Easy",
 "tags": [
  "Complement",
  "Hash map"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Lookup and complement",
 "weight": 2,
 "technique": "Look up target − x",
 "description": "Return the indices of the two numbers that add up to target. Exactly one answer exists; you can't use the same element twice.",
 "problem": [
  "Return the <b>indices</b> of the two numbers that add up to <code>target</code>. Exactly one answer exists; you can't use the same element twice.",
  "Like finding a dance partner by height: each person asks \"is someone of height target − mine already here?\""
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁴; values and target in ±10⁹.",
  "The input is <b>not</b> sorted."
 ],
 "example": "nums = [2, 7, 11, 15], target = 9\n→ [0, 1]\n\nnums = [3, 2, 4], target = 6\n→ [1, 2]",
 "exampleNote": "In the second case 3 + 3 isn't allowed: there's only one 3.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Design HashMap",
  "url": "/notes/dsa/hashing-and-frequency-counting/design-hashmap/"
 },
 "next": {
  "title": "Contains Duplicate",
  "url": "/notes/dsa/hashing-and-frequency-counting/contains-duplicate/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> check all i &lt; j.</p>

<ol><li>Two loops; sum equals target → return.</li></ol>

```swift
func twoSum(_ nums: [Int], _ target: Int) -> [Int] {
    for i in nums.indices {
        for j in (i + 1)..<nums.count
        where nums[i] + nums[j] == target {
            return [i, j]
        }
    }
    return []
}
```

<p class="dsa-note">5 × 10⁷ checks at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort the indices, then two pointers" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sorting values would lose the original indices, so sort the <b>indices</b> by value. Then walk inward from both ends.</p>

<ol><li><code>idx</code> = indices sorted by value.</li><li>Sum too small → l += 1; too big → r −= 1.</li></ol>

```swift
func twoSum(_ nums: [Int], _ target: Int) -> [Int] {
    let idx = nums.indices.sorted { nums[$0] < nums[$1] }
    var l = 0, r = idx.count - 1
    while l < r {
        let sum = nums[idx[l]] + nums[idx[r]]
        if sum == target { return [idx[l], idx[r]] }
        if sum < target { l += 1 } else { r -= 1 }
    }
    return []
}
```

<p class="dsa-note">Shows the two-pointer idea on unsorted input.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Hash map of seen values" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> for each x, the partner must be target − x. Check whether it's been seen; if not, record x with its index.</p>

<ol><li><code>seen[target - x]</code> exists → return both indices.</li><li>Else <code>seen[x] = i</code>.</li></ol>

```swift
func twoSum(_ nums: [Int], _ target: Int) -> [Int] {
    var seen: [Int: Int] = [:]  // value → index
    for (i, x) in nums.enumerated() {
        if let j = seen[target - x] { return [j, i] }
        seen[x] = i
    }
    return []
}
```

<p class="dsa-note">Checking before inserting stops x from pairing with itself.</p><p class="dsa-why"><b>When to prefer two pointers:</b> if the input is already sorted (Two Sum II) or memory is tight, two pointers give O(n) time with O(1) space.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[3, 2, 4]</code>, target = 6 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>Need</th><th>In seen?</th><th>seen after</th></tr></thead><tbody><tr><td>0</td><td class=mono>3</td><td class=mono>3</td><td class=mono>no (not yet)</td><td class=mono>{3: 0}</td></tr><tr><td>1</td><td class=mono>2</td><td class=mono>4</td><td class=mono>no</td><td class=mono>{3: 0, 2: 1}</td></tr><tr class="hit"><td>2</td><td class=mono>4</td><td class=mono>2</td><td class=mono>yes, index 1</td><td class=mono>→ [1, 2] ✓</td></tr></tbody></table></div>

<p class="dsa-note">At i = 0, 3 needs 3, but 3 isn't in seen yet, so it can't pair with itself.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every pair</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sorted indices + 2 ptrs</td><td>O(n log n)</td><td>O(n)</td><td>Bridge to Two Sum II</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Hash map</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pair with a given sum, unsorted → <b>hash the complement</b>. Sorted → two pointers.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicates (3 + 3 with two 3s works) · negative values · the answer uses the last element.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/two-sum-ii-input-array-is-sorted/">#167 Two Sum II</a> · <a href="/notes/dsa/two-pointers/3sum/">#15 3Sum</a> · <a href="/notes/dsa/binary-tree/two-sum-iv-input-is-a-bst/">#653 Two Sum IV - Input is a BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each x: if seen[target − x] exists return it; else seen[x] = i. O(n).</p></div></div>
