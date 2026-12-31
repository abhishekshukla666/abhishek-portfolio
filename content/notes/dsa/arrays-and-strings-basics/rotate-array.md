---
{
 "title": "Rotate Array",
 "lc": 189,
 "difficulty": "Medium",
 "tags": [
  "Reverse three times",
  "In place"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "In-place rearrangement",
 "weight": 11,
 "technique": "Reverse three times",
 "description": "Rotate nums to the right by k steps, in place: each value moves k slots right, wrapping around the end.",
 "problem": [
  "Rotate <code>nums</code> to the <b>right by k</b> steps, in place: each value moves k slots right, wrapping around the end.",
  "Like a train where the last k carriages are unhooked and moved to the front, in the same order."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ k ≤ 10⁵ (k can be larger than n).",
  "Follow-up: O(1) extra space."
 ],
 "example": "Input:  nums = [1,2,3,4,5,6,7], k = 3\nOutput: [5,6,7,1,2,3,4]\n\nInput:  nums = [-1,-100,3,99], k = 2\nOutput: [3,99,-1,-100]",
 "exampleNote": "The last k values, 5, 6, 7, move to the front in the same order.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Rotate String",
  "url": "/notes/dsa/arrays-and-strings-basics/rotate-string/"
 },
 "next": {
  "title": "Next Permutation",
  "url": "/notes/dsa/arrays-and-strings-basics/next-permutation/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Rotate by one, k times" time="O(n·k)" space="O(1)" >}}
<p><b>Idea.</b> save the last value, shift everything one slot right, put the saved value at the front. Repeat k % n times.</p>

<ol><li><code>last = nums[n - 1]</code>.</li><li>Shift right by one.</li><li><code>nums[0] = last</code>; repeat.</li></ol>

```swift
func rotate(_ nums: inout [Int], _ k: Int) {
    let n = nums.count
    for _ in 0..<(k % n) {
        let last = nums[n - 1]
        for i in stride(from: n - 1, to: 0, by: -1) {
            nums[i] = nums[i - 1]
        }
        nums[0] = last
    }
}
```

<p class="dsa-note">n = k = 10⁵ → 10¹⁰ moves: too slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Copy to the target index" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> value at index i ends at <code>(i + k) % n</code>. Write each one there in a second array.</p>

<ol><li><code>result[(i + k) % n] = nums[i]</code>.</li><li><code>nums = result</code>.</li></ol>

```swift
func rotate(_ nums: inout [Int], _ k: Int) {
    let n = nums.count
    var result = nums
    for i in 0..<n {
        result[(i + k) % n] = nums[i]
    }
    nums = result
}
```

<p class="dsa-note">Simple and linear, but not in place.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Reverse all, then each part" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> reversing the whole array brings the last k values to the front, but backwards. Reversing each block fixes the order inside it.</p>

<ol><li><code>shift = k % n</code>.</li><li>Reverse all.</li><li>Reverse <code>[..&lt;shift]</code>, then <code>[shift...]</code>.</li></ol>

```swift
func rotate(_ nums: inout [Int], _ k: Int) {
    let shift = k % nums.count
    nums.reverse()
    nums[..<shift].reverse()
    nums[shift...].reverse()
}
```

<p class="dsa-note">Each element moves at most twice.</p><p class="dsa-why"><b>Swift detail:</b> <code>nums[..&lt;shift].reverse()</code> mutates the array in place through the subscript's modify accessor, with no copy. In an real-world you can also show a hand-written <code>reverse(l, r)</code> with <code>swapAt</code>.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 3, 4, 5, 6, 7]</code>, k = 3 → shift = 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Operation</th><th>Array after</th></tr></thead><tbody><tr><td>0</td><td class=mono>start</td><td class=mono>[1, 2, 3, 4, 5, 6, 7]</td></tr><tr><td>1</td><td class=mono>reverse all</td><td class=mono>[7, 6, 5, 4, 3, 2, 1]</td></tr><tr><td>2</td><td class=mono>reverse [0..&lt;3]</td><td class=mono>[5, 6, 7, 4, 3, 2, 1]</td></tr><tr class="hit"><td>3</td><td class=mono>reverse [3...]</td><td class=mono>[5, 6, 7, 1, 2, 3, 4] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Step 1 puts 7, 6, 5 at the front; step 2 turns them back into 5, 6, 7.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Rotate by one</td><td>O(n·k)</td><td>O(1)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Copy to target</td><td>O(n)</td><td>O(n)</td><td>Clear and safe</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Three reversals</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Rotate / shift by k in place" → <b>reverse all, then reverse each part</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k ≥ n → use k % n · k = 0 or k = n → unchanged · n = 1 · negative values are fine.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/rotate-list/">#61 Rotate List</a> · <a href="/notes/dsa/arrays-and-strings-basics/reverse-words-in-a-string/">#151 Reverse Words in a String</a> · <a href="/notes/dsa/arrays-and-strings-basics/rotate-string/">#796 Rotate String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>shift = k % n. Reverse all, reverse the first shift, reverse the rest. O(n), O(1).</p></div></div>
