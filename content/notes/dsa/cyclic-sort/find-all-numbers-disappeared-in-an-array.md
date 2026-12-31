---
{
 "title": "Find All Numbers Disappeared in an Array",
 "lc": 448,
 "difficulty": "Easy",
 "tags": [
  "Index as hash",
  "Sign marking"
 ],
 "chapter": "Cyclic Sort",
 "chapterNum": "09",
 "chapterSlug": "cyclic-sort",
 "hue": "teal",
 "subtopic": "",
 "weight": 2,
 "technique": "Mark seen by negating",
 "description": "nums has n values in 1…n; some appear twice, so others are missing. Return all the missing values.",
 "problem": [
  "<code>nums</code> has n values in <code>1…n</code>; some appear twice, so others are missing. Return all the <b>missing</b> values.",
  "Like checking hotel rooms 1 to n: each guest puts a sticker on their own room's door, and the doors without stickers belong to nobody."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ n.",
  "Follow-up: no extra space (the output doesn't count)."
 ],
 "example": "Input:  [4, 3, 2, 7, 8, 2, 3, 1]\nOutput: [5, 6]\n\nInput:  [1, 1]\nOutput: [2]",
 "exampleNote": "2 and 3 appear twice; 5 and 6 never do.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Missing Number",
  "url": "/notes/dsa/cyclic-sort/missing-number/"
 },
 "next": {
  "title": "Set Mismatch",
  "url": "/notes/dsa/cyclic-sort/set-mismatch/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set of present values" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> put every value in a Set, then list 1…n not in it.</p>

<ol><li>present = Set(nums).</li><li>Filter 1…n.</li></ol>

```swift
func findDisappearedNumbers(_ nums: [Int]) -> [Int] {
    let present = Set(nums)
    return (1...nums.count).filter { !present.contains($0) }
}
```

<p class="dsa-note">Breaks the no-extra-space follow-up.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Cyclic sort, then read the gaps" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> value v belongs at index v − 1. Swap each value home; a duplicate stops when its home already holds the same value. Afterwards, index i holding something other than i + 1 means i + 1 is missing.</p>

<ol><li>a[home] ≠ a[i] → swap (stay at i).</li><li>Else i += 1.</li><li>Collect i + 1 for every a[i] ≠ i + 1.</li></ol>

```swift
func findDisappearedNumbers(_ nums: [Int]) -> [Int] {
    var a = nums, i = 0
    while i < a.count {
        let home = a[i] - 1
        if a[home] != a[i] {
            a.swapAt(i, home)  // send a[i] home
        } else {
            i += 1  // home, or its home already holds a copy
        }
    }
    return a.indices.filter { a[$0] != $0 + 1 }.map { $0 + 1 }
}
```

<p class="dsa-note">Comparing values (not indices) stops duplicates from swapping forever.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Mark by negating the home index" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> value v's home is index v − 1. Make the number there negative to record "v was seen". Indices still positive at the end were never visited.</p>

<ol><li><code>home = abs(a[i]) - 1</code>; negate <code>a[home]</code> if positive.</li><li>Indices with a positive value → missing <code>i + 1</code>.</li></ol>

```swift
func findDisappearedNumbers(_ nums: [Int]) -> [Int] {
    var a = nums  // LeetCode passes nums by value
    for i in a.indices {
        let home = abs(a[i]) - 1
        if a[home] > 0 { a[home] = -a[home] }  // mark seen
    }
    return a.indices.filter { a[$0] > 0 }.map { $0 + 1 }
}
```

<p class="dsa-note"><code>abs</code> because the value may already have been negated.</p><p class="dsa-why"><b>Why this is a hash table:</b> the array itself is the table, with the index as the key and the sign bit as the "seen" flag. Cyclic sort (Sorting notes) solves the same problem by swapping values home instead.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[4, 3, 2, 7, 8, 2, 3, 1]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>|a[i]|</th><th>Home index</th><th>Array after</th></tr></thead><tbody><tr><td>0</td><td class=mono>4</td><td class=mono>3</td><td class=mono>[4, 3, 2, -7, 8, 2, 3, 1]</td></tr><tr><td>1</td><td class=mono>3</td><td class=mono>2</td><td class=mono>[4, 3, -2, -7, 8, 2, 3, 1]</td></tr><tr><td>2</td><td class=mono>2</td><td class=mono>1</td><td class=mono>[4, -3, -2, -7, 8, 2, 3, 1]</td></tr><tr><td>3</td><td class=mono>7</td><td class=mono>6</td><td class=mono>[4, -3, -2, -7, 8, 2, -3, 1]</td></tr><tr><td>4</td><td class=mono>8</td><td class=mono>7</td><td class=mono>[4, -3, -2, -7, 8, 2, -3, -1]</td></tr><tr><td>5, 6</td><td class=mono>2, 3</td><td class=mono>1, 2</td><td class=mono>already negative</td></tr><tr><td>7</td><td class=mono>1</td><td class=mono>0</td><td class=mono>[-4, -3, -2, -7, 8, 2, -3, -1]</td></tr><tr class="hit"><td>scan</td><td class=mono>—</td><td class=mono>4, 5 positive</td><td class=mono>→ [5, 6] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Indices 4 and 5 were never marked, so 5 and 6 are missing.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set</td><td>O(n)</td><td>O(n)</td><td>Simplest linear</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Cyclic sort</td><td>O(n)</td><td>O(1) extra</td><td>The topic's pattern</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sign marking</td><td>O(n)</td><td>O(1) extra</td><td>The follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Values in <b>1…n</b> and O(1) extra space → use the <b>array as its own hash table</b>: negate (or swap) at index value − 1.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Read with <code>abs</code> (values may be negated already) · no missing values → [] · duplicates don't double-negate (check &gt; 0 first).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#442 Find All Duplicates in an Array · <a href="/notes/dsa/cyclic-sort/first-missing-positive/">#41 First Missing Positive</a> · <a href="/notes/dsa/cyclic-sort/missing-number/">#268 Missing Number</a> · <a href="/notes/dsa/cyclic-sort/set-mismatch/">#645 Set Mismatch</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each value v: negate a[|v| − 1] if positive. Indices still positive → i + 1 is missing. O(n), O(1).</p></div></div>
