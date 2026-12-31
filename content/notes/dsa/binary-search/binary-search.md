---
{
 "title": "Binary Search",
 "lc": 704,
 "difficulty": "Easy",
 "tags": [
  "Closed interval",
  "lo ≤ hi"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Standard binary search",
 "weight": 1,
 "technique": "Halve the range each step",
 "description": "nums is sorted ascending with distinct values. Return the index of target, or −1, in O(log n).",
 "problem": [
  "<code>nums</code> is sorted ascending with distinct values. Return the index of <code>target</code>, or −1, in O(log n).",
  "Like finding a word in a dictionary: open the middle, decide which half the word must be in, and never look at the other half again."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; values in ±10⁴, all distinct."
 ],
 "example": "[-1, 0, 3, 5, 9, 12], target = 9\n→ 4\n[-1, 0, 3, 5, 9, 12], target = 2\n→ -1",
 "exampleNote": "10⁴ elements need at most 14 comparisons.",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Valid Perfect Square",
  "url": "/notes/dsa/binary-search/valid-perfect-square/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Linear scan" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> check every element.</p>

<ol><li>Return the first index holding target.</li></ol>

```swift
func search(_ nums: [Int], _ target: Int) -> Int {
    nums.firstIndex(of: target) ?? -1
}
```

<p class="dsa-note">Ignores the sorting.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Recursive halving" time="O(log n)" space="O(log n)" >}}
<p><b>Idea.</b> compare with the middle; recurse into the only half that can hold target.</p>

<ol><li>Empty range → −1.</li><li>Middle equals → found; smaller → right half; bigger → left half.</li></ol>

```swift
func search(_ nums: [Int], _ target: Int) -> Int {
    func find(_ lo: Int, _ hi: Int) -> Int {
        if lo > hi { return -1 }
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        return nums[mid] < target ? find(mid + 1, hi)
                                  : find(lo, mid - 1)
    }
    return find(0, nums.count - 1)
}
```

<p class="dsa-note">Clear, but uses the call stack.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Iterative, closed interval [lo, hi]" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> keep the invariant "if target exists, it's in [lo, hi]". Each comparison discards half of that range.</p>

<ol><li>while lo ≤ hi: mid = lo + (hi − lo) / 2.</li><li>Equal → mid; smaller → lo = mid + 1; bigger → hi = mid − 1.</li><li>Range empty → −1.</li></ol>

```swift
func search(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo <= hi {  // [lo, hi] may still hold target
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        if nums[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    return -1
}
```

<p class="dsa-note">The template the rest of the topic builds on.</p><p class="dsa-why"><b>Why lo + (hi − lo) / 2?</b> In languages with 32-bit ints, lo + hi can overflow. Swift's Int is 64-bit and traps on overflow, so it's safe here, but the habit costs nothing.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[-1, 0, 3, 5, 9, 12]</code>, target = 9 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>nums[mid]</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>5</td><td>2</td><td>3</td><td>3 &lt; 9 → lo = 3</td></tr><tr class="hit"><td>3</td><td>5</td><td>4</td><td>9</td><td>found → 4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Two comparisons for six elements.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Linear scan</td><td>O(n)</td><td>O(1)</td><td>Unsorted data</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Recursive</td><td>O(log n)</td><td>O(log n)</td><td>Explaining the idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Iterative</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Sorted</b> data and a lookup → binary search; state the invariant on [lo, hi].</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Target smaller or larger than everything · one element · target at either end.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/search-insert-position/">#35 Search Insert Position</a> · <a href="/notes/dsa/binary-search/find-first-and-last-position-of-element-in-sorted-array/">#34 Find First and Last Position</a> · <a href="/notes/dsa/binary-search/search-in-rotated-sorted-array/">#33 Search in Rotated Sorted Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = 0, hi = n − 1; while lo ≤ hi: mid; equal → mid; less → lo = mid + 1; more → hi = mid − 1. −1.</p></div></div>
