---
{
 "title": "Maximum Gap",
 "lc": 164,
 "difficulty": "Medium",
 "tags": [
  "Bucketing",
  "Pigeonhole"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Counting and bucketing",
 "weight": 11,
 "technique": "Buckets; gap lies between them",
 "description": "Return the largest difference between two neighbours in the sorted form of nums, in linear time and space. Fewer than 2 elements → 0.",
 "problem": [
  "Return the largest difference between two <b>neighbours</b> in the sorted form of <code>nums</code>, in linear time and space. Fewer than 2 elements → 0.",
  "Like fence posts spread along a road: if the posts are packed into boxes of the right width, the widest gap can't hide inside one box, so only compare the ends of neighbouring boxes."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ nums[i] ≤ 10⁹.",
  "Must be O(n) time and O(n) space."
 ],
 "example": "Input:  [3, 6, 9, 1]\nOutput: 3   (sorted 1, 3, 6, 9)\n\nInput:  [10]\nOutput: 0",
 "exampleNote": "Gaps 2, 3 and 3; the largest is 3.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Sort Characters By Frequency",
  "url": "/notes/dsa/sorting/sort-characters-by-frequency/"
 },
 "next": {
  "title": "Contains Duplicate III",
  "url": "/notes/dsa/sorting/contains-duplicate-iii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort, then scan neighbours" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> sort and take the largest difference between adjacent values.</p>

<ol><li>Sort.</li><li>Max of a[i + 1] − a[i].</li></ol>

```swift
func maximumGap(_ nums: [Int]) -> Int {
    let a = nums.sorted()
    return zip(a, a.dropFirst()).map { $1 - $0 }.max() ?? 0
}
```

<p class="dsa-note">Correct, but breaks the O(n) rule.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Radix sort, then scan" time="O(d · n)" space="O(n)" >}}
<p><b>Idea.</b> values are non-negative and at most 10 digits, so sort digit by digit (least significant first) with a stable counting sort per digit.</p>

<ol><li>For each digit position: count, prefix-sum, place from the back (stable).</li><li>Scan neighbours.</li></ol>

```swift
func maximumGap(_ nums: [Int]) -> Int {
    guard nums.count >= 2 else { return 0 }
    var a = nums, exp = 1
    let hi = a.max()!
    while hi / exp > 0 {
        var count = [Int](repeating: 0, count: 10)
        for x in a { count[(x / exp) % 10] += 1 }
        for d in 1..<10 { count[d] += count[d - 1] }
        var out = a
        for x in a.reversed() {  // back to front: stable
            let d = (x / exp) % 10
            count[d] -= 1
            out[count[d]] = x
        }
        a = out
        exp *= 10
    }
    return zip(a, a.dropFirst()).map { $1 - $0 }.max()!
}
```

<p class="dsa-note">d = 10 passes for values up to 10⁹.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Buckets: the gap is between buckets" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> n values span hi − lo, so the maximum gap is at least (hi − lo) / (n − 1). Make buckets that wide or narrower: a gap inside a bucket is smaller, so the answer is between one bucket's max and the next non-empty bucket's min.</p>

<ol><li>size = max(1, (hi − lo) / (n − 1)).</li><li>Keep only the min and max of each bucket.</li><li>Walk buckets; gap = this min − previous max.</li></ol>

```swift
func maximumGap(_ nums: [Int]) -> Int {
    guard nums.count >= 2, let lo = nums.min(),
          let hi = nums.max(), hi > lo else { return 0 }
    let size = max(1, (hi - lo) / (nums.count - 1))
    let count = (hi - lo) / size + 1
    var bMin = [Int](repeating: .max, count: count)
    var bMax = [Int](repeating: .min, count: count)
    for x in nums {
        let b = (x - lo) / size
        bMin[b] = min(bMin[b], x)
        bMax[b] = max(bMax[b], x)
    }
    var best = 0, prev = lo  // max of the last non-empty bucket
    for b in 0..<count where bMin[b] != .max {
        best = max(best, bMin[b] - prev)
        prev = bMax[b]
    }
    return best
}
```

<p class="dsa-note">No sorting at all.</p><p class="dsa-why"><b>Why can't the answer hide in a bucket?</b> Pigeonhole: n − 1 gaps add up to hi − lo, so the largest is at least (hi − lo) / (n − 1) ≥ size. Inside one bucket two values differ by at most size − 1.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[3, 6, 9, 1]</code>: lo = 1, hi = 9, size = 8 / 3 = 2, 5 buckets · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Bucket</th><th>Range</th><th>min / max</th><th>Gap from previous max</th></tr></thead><tbody><tr><td>0</td><td class=mono>1–2</td><td class=mono>1 / 1</td><td class=mono>1 − 1 = 0</td></tr><tr><td>1</td><td class=mono>3–4</td><td class=mono>3 / 3</td><td class=mono>3 − 1 = 2</td></tr><tr><td>2</td><td class=mono>5–6</td><td class=mono>6 / 6</td><td class=mono>6 − 3 = 3</td></tr><tr><td>3</td><td class=mono>7–8</td><td class=mono>empty</td><td class=mono>skipped</td></tr><tr class="hit"><td>4</td><td class=mono>9–10</td><td class=mono>9 / 9</td><td class=mono>9 − 6 = 3 → best 3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The empty bucket 3 is where the big gap lives: it's measured across it.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort + scan</td><td>O(n log n)</td><td>O(n)</td><td>If O(n) isn't required</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Radix sort</td><td>O(d · n)</td><td>O(n)</td><td>Non-negative integers</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Buckets (pigeonhole)</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Need a property of the <b>sorted order</b> in O(n) → radix sort, or buckets where the answer must fall <b>between</b> buckets.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n &lt; 2 → 0 · all values equal → 0 · duplicates · values up to 10⁹ · empty buckets.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sorting/contains-duplicate-iii/">#220 Contains Duplicate III</a> · <a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a> · #2343 Query Kth Smallest Trimmed Number</p></div><div class="tk hue-green"><span class="num">In one line</span><p>size = max(1, (hi − lo) / (n − 1)); keep min / max per bucket; answer = max(next non-empty min − previous max). O(n).</p></div></div>
