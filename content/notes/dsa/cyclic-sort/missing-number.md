---
{
 "title": "Missing Number",
 "lc": 268,
 "difficulty": "Easy",
 "tags": [
  "XOR",
  "Gauss sum"
 ],
 "chapter": "Cyclic Sort",
 "chapterNum": "09",
 "chapterSlug": "cyclic-sort",
 "hue": "teal",
 "subtopic": "",
 "weight": 1,
 "technique": "XOR indices with values",
 "description": "nums holds n distinct values from 0…n, so exactly one is missing. Return it.",
 "problem": [
  "<code>nums</code> holds n <b>distinct</b> values from <code>0…n</code>, so exactly one is missing. Return it.",
  "Like a roll call for seats 0 to n: everyone answers except one, and you match names against seat numbers to find who."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; all values distinct.",
  "Follow-up: O(1) extra space, O(n) time."
 ],
 "example": "Input:  [3, 0, 1]\nOutput: 2\n\nInput:  [9,6,4,2,3,5,7,0,1]\nOutput: 8",
 "exampleNote": "n = 3, so the range is 0…3; 2 is absent.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Find All Numbers Disappeared in an Array",
  "url": "/notes/dsa/cyclic-sort/find-all-numbers-disappeared-in-an-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set lookup" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> put the values in a Set and check 0…n in order.</p>

<ol><li><code>seen = Set(nums)</code>.</li><li>First v in 0…n not in seen.</li></ol>

```swift
func missingNumber(_ nums: [Int]) -> Int {
    let seen = Set(nums)
    for v in 0...nums.count where !seen.contains(v) {
        return v
    }
    return -1  // unreachable
}
```

<p class="dsa-note">Breaks the O(1) space follow-up.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Cyclic sort: put each value at its own index" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> value v belongs at index v. Swap values home (ignoring n, which has no slot); afterwards the first index i holding something other than i is the missing number.</p>

<ol><li>v &lt; n and a[v] ≠ v → swap a[i] with a[v] (don't move i).</li><li>Else i += 1.</li><li>First i with a[i] ≠ i; none → n.</li></ol>

```swift
func missingNumber(_ nums: [Int]) -> Int {
    var a = nums, i = 0
    while i < a.count {
        let v = a[i]
        if v < a.count && a[v] != v {
            a.swapAt(i, v)  // send v to index v
        } else {
            i += 1
        }
    }
    return a.indices.first { a[$0] != $0 } ?? a.count
}
```

<p class="dsa-note">Each swap puts one value home for good, so at most n swaps. Works on a copy.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="XOR indices with values" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> XOR every index 0…n with every value. Each present value cancels its matching index; the missing value has no partner and survives.</p>

<ol><li>Start with <code>result = n</code> (the index with no slot).</li><li><code>result ^= i ^ nums[i]</code> for every i.</li></ol>

```swift
func missingNumber(_ nums: [Int]) -> Int {
    var result = nums.count  // the index without a slot
    for (i, x) in nums.enumerated() {
        result ^= i ^ x
    }
    return result
}
```

<p class="dsa-note">Can't overflow, whatever n is.</p><p class="dsa-why"><b>Overflow:</b> in Swift, <code>+</code> and <code>*</code> trap on overflow instead of wrapping. n(n + 1) is tiny here in 64-bit, but in a 32-bit setting it overflows past n ≈ 46,000. XOR never overflows, which is why it's the safer default. <b>Gauss sum</b> works too: n(n + 1) / 2 minus the actual sum.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[3, 0, 1]</code>, n = 3 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>nums[i]</th><th>result ^= i ^ nums[i]</th><th>result</th></tr></thead><tbody><tr><td>start</td><td class=mono>—</td><td class=mono>result = n = 3</td><td class=mono>3</td></tr><tr><td>0</td><td class=mono>3</td><td class=mono>3 ^ 0 ^ 3</td><td class=mono>0</td></tr><tr><td>1</td><td class=mono>0</td><td class=mono>0 ^ 1 ^ 0</td><td class=mono>1</td></tr><tr class="hit"><td>2</td><td class=mono>1</td><td class=mono>1 ^ 2 ^ 1</td><td class=mono>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Indices 0, 1, 2, 3 and values 3, 0, 1 all pair up except 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set lookup</td><td>O(n)</td><td>O(n)</td><td>Quick to explain</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Cyclic sort</td><td>O(n)</td><td>O(1) extra</td><td>The topic's pattern</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>XOR</td><td>O(n)</td><td>O(1)</td><td>Default: no overflow risk</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Values from a known range like 0…n → <b>cyclic sort</b> them home, or XOR / Gauss sum without moving anything.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Missing 0 · missing n (no index holds it, so start result at n) · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/single-number/">#136 Single Number</a> · <a href="/notes/dsa/cyclic-sort/set-mismatch/">#645 Set Mismatch</a> · <a href="/notes/dsa/cyclic-sort/first-missing-positive/">#41 First Missing Positive</a> · <a href="/notes/dsa/cyclic-sort/find-all-numbers-disappeared-in-an-array/">#448 Find All Numbers Disappeared</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>result = n; for each i, result ^= i ^ nums[i]. Pairs cancel; the missing value remains. O(n), O(1).</p></div></div>
