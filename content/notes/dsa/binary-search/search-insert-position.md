---
{
 "title": "Search Insert Position",
 "lc": 35,
 "difficulty": "Easy",
 "tags": [
  "Lower bound",
  "Half-open"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Standard binary search",
 "weight": 3,
 "technique": "First index with value ≥ target",
 "description": "nums is sorted with distinct values. Return the index of target, or where it would be inserted to keep the order.",
 "problem": [
  "<code>nums</code> is sorted with distinct values. Return the index of <code>target</code>, or where it would be inserted to keep the order.",
  "Like finding where a new book goes on an alphabetised shelf: the first slot whose book is not before it."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; distinct values."
 ],
 "example": "[1, 3, 5, 6], 5 → 2\n[1, 3, 5, 6], 2 → 1\n[1, 3, 5, 6], 7 → 4",
 "exampleNote": "The answer can be n (after everything).",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Valid Perfect Square",
  "url": "/notes/dsa/binary-search/valid-perfect-square/"
 },
 "next": {
  "title": "First Bad Version",
  "url": "/notes/dsa/binary-search/first-bad-version/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Linear scan" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the first index whose value is ≥ target.</p>

<ol><li>Scan; none found → n.</li></ol>

```swift
func searchInsert(_ nums: [Int], _ target: Int) -> Int {
    nums.firstIndex { $0 >= target } ?? nums.count
}
```

<p class="dsa-note">Ignores the sorting.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Closed interval, return lo" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> run the usual search. When it fails, lo has stopped at the first element bigger than target: exactly the insert position.</p>

<ol><li>Usual [lo, hi] search.</li><li>Found → mid; else return lo.</li></ol>

```swift
func searchInsert(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        if nums[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    return lo  // first index with nums[i] > target
}
```

<p class="dsa-note">Reuses Binary Search, plus one observation.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Lower bound on [lo, hi)" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> search for the first index with nums[i] ≥ target. hi = n is a valid answer (insert at the end), so the range is half-open.</p>

<ol><li>lo = 0, hi = n; while lo &lt; hi.</li><li>nums[mid] &lt; target → lo = mid + 1; else hi = mid.</li><li>Return lo.</li></ol>

```swift
func searchInsert(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count  // answer is in [lo, hi]
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] < target { lo = mid + 1 } else { hi = mid }
    }
    return lo
}
```

<p class="dsa-note">The "first true" template: no equality case needed.</p><p class="dsa-why"><b>Two templates to know:</b> closed [lo, hi] with lo ≤ hi for "find exactly"; half-open [lo, hi) with lo &lt; hi and hi = mid for "first index where a condition becomes true". Most later problems use the second.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 3, 5, 6]</code>, target = 2 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>nums[mid]</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>4</td><td>2</td><td>5</td><td>≥ 2 → hi = 2</td></tr><tr><td>0</td><td>2</td><td>1</td><td>3</td><td>≥ 2 → hi = 1</td></tr><tr><td>0</td><td>1</td><td>0</td><td>1</td><td>&lt; 2 → lo = 1</td></tr><tr class="hit"><td>1</td><td>1</td><td>—</td><td>—</td><td>→ 1 ✓</td></tr></tbody></table></div>

<p class="dsa-note">lo and hi meet at the first value ≥ 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Linear</td><td>O(n)</td><td>O(1)</td><td>Tiny arrays</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Closed interval</td><td>O(log n)</td><td>O(1)</td><td>Reuse plain search</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Lower bound</td><td>O(log n)</td><td>O(1)</td><td>Default template</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Where would it go" / "first element ≥ x" → <b>lower bound</b> on a half-open range.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Insert at 0 · insert at n · target present.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/binary-search/">#704 Binary Search</a> · <a href="/notes/dsa/binary-search/find-first-and-last-position-of-element-in-sorted-array/">#34 Find First and Last Position</a> · <a href="/notes/dsa/binary-search/find-smallest-letter-greater-than-target/">#744 Find Smallest Letter Greater Than Target</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = 0, hi = n; while lo < hi: nums[mid] < target ? lo = mid + 1 : hi = mid. Return lo.</p></div></div>
