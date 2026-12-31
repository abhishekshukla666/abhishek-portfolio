---
{
 "title": "Shuffle the Array",
 "lc": 1470,
 "difficulty": "Easy",
 "tags": [
  "Interleave",
  "Bit packing"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "In-place rearrangement",
 "weight": 9,
 "technique": "Interleave halves",
 "description": "nums is [x₁…xₙ, y₁…yₙ]. Return [x₁, y₁, x₂, y₂, …, xₙ, yₙ].",
 "problem": [
  "<code>nums</code> is <code>[x₁…xₙ, y₁…yₙ]</code>. Return <code>[x₁, y₁, x₂, y₂, …, xₙ, yₙ]</code>.",
  "Like riffle-shuffling a deck split exactly in half: one card from the left pile, one from the right."
 ],
 "constraints": [
  "1 ≤ n ≤ 500; 1 ≤ nums[i] ≤ 10³.",
  "Values fit in 10 bits, which enables the in-place trick."
 ],
 "example": "Input:  nums = [2, 5, 1, 3, 4, 7], n = 3\nOutput: [2, 3, 5, 4, 1, 7]",
 "exampleNote": "x = 2, 5, 1 and y = 3, 4, 7, interleaved.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Number of Zero-Filled Subarrays",
  "url": "/notes/dsa/arrays-and-strings-basics/number-of-zero-filled-subarrays/"
 },
 "next": {
  "title": "Rotate String",
  "url": "/notes/dsa/arrays-and-strings-basics/rotate-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Straightforward" hue="blue" title="Append pairs to a new array" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> for each i, append <code>nums[i]</code> then <code>nums[i + n]</code>.</p>

<ol><li>Reserve 2n.</li><li>Append x, then y, for each i.</li></ol>

```swift
func shuffle(_ nums: [Int], _ n: Int) -> [Int] {
    var result: [Int] = []
    result.reserveCapacity(2 * n)
    for i in 0..<n {
        result.append(nums[i])
        result.append(nums[i + n])
    }
    return result
}
```

<p class="dsa-note">What you'd write in production.</p>
{{< /approach >}}

{{< approach n="2" kind="Swift one-liner" hue="blue" title="flatMap over the pairs" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> map each index to the pair <code>[x, y]</code> and flatten.</p>

<ol><li><code>(0..&lt;n).flatMap { [nums[$0], nums[$0 + n]] }</code>.</li></ol>

```swift
func shuffle(_ nums: [Int], _ n: Int) -> [Int] {
    (0..<n).flatMap { [nums[$0], nums[$0 + n]] }
}
```

<p class="dsa-note">Short, but allocates a tiny array per pair.</p>
{{< /approach >}}

{{< approach n="3" kind="In place" hue="blue" title="Pack two values per slot" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> values are below 1024, so one Int can hold two of them. Store yᵢ in the high bits of slot i, then unpack from the back into slots 2i and 2i + 1.</p>

<ol><li><code>a[i] |= a[i + n] &lt;&lt; 10</code>.</li><li>From i = n − 1 down: x = low 10 bits, y = high bits.</li><li><code>a[2i] = x</code>, <code>a[2i + 1] = y</code>.</li></ol>

```swift
func shuffle(_ nums: [Int], _ n: Int) -> [Int] {
    var a = nums  // LeetCode passes nums by value
    for i in 0..<n {
        a[i] |= a[i + n] << 10  // y in high bits, x in low
    }
    for i in stride(from: n - 1, through: 0, by: -1) {
        let x = a[i] & 1023, y = a[i] >> 10
        a[2 * i] = x
        a[2 * i + 1] = y
    }
    return a
}
```

<p class="dsa-note">Unpacking backwards never overwrites a slot that's still packed.</p><p class="dsa-why"><b>Why go backwards?</b> Slots 2i and 2i + 1 are at or after i, and every packed slot after i has already been unpacked. Going forwards would overwrite slot 1 (still packed) when writing yᵢ for i = 0.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[2, 5, 1, 3, 4, 7]</code>, n = 3 · approach 3 (packed value shown as x + y·1024)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Phase</th><th>Action</th><th>Array after</th></tr></thead><tbody><tr><td>Pack</td><td class=mono>slots 0–2 take y in the high bits</td><td class=mono>[2+3·1024, 5+4·1024, 1+7·1024, 3, 4, 7]</td></tr><tr><td>i = 2</td><td class=mono>a[4] = 1, a[5] = 7</td><td class=mono>[…, …, 1+7·1024, 3, 1, 7]</td></tr><tr><td>i = 1</td><td class=mono>a[2] = 5, a[3] = 4</td><td class=mono>[…, 5+4·1024, 5, 4, 1, 7]</td></tr><tr class="hit"><td>i = 0</td><td class=mono>a[0] = 2, a[1] = 3</td><td class=mono>[2, 3, 5, 4, 1, 7] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each unpack writes only slots whose packed value has already been read.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Append pairs</td><td>O(n)</td><td>O(n)</td><td>Default in real code</td></tr><tr><td><span class="dsa-dot hue-blue"></span>flatMap</td><td>O(n)</td><td>O(n)</td><td>Shortest Swift</td></tr><tr class="hit"><td><span class="dsa-dot hue-blue"></span>Bit packing</td><td>O(n)</td><td>O(1) extra</td><td>The in-place follow-up</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Rearrange in place" with <b>small bounded values</b> → pack two values into one integer (also #1920).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · values must fit in 10 bits (≤ 1023) for this packing · LeetCode's nums isn't inout, so the in-place version works on a copy.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1920 Build Array from Permutation (same packing trick) · #2149 Rearrange Array Elements by Sign · #1528 Shuffle String</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Result[2i] = nums[i], result[2i + 1] = nums[i + n]. In place: pack y into high bits, unpack from the back. O(n).</p></div></div>
