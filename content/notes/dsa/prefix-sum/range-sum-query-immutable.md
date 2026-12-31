---
{
 "title": "Range Sum Query - Immutable",
 "lc": 303,
 "difficulty": "Easy",
 "tags": [
  "Design",
  "Prefix sum"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Basic prefix sum",
 "weight": 2,
 "technique": "prefix[r + 1] − prefix[l]",
 "description": "Build NumArray(nums) answering many sumRange(left, right) queries: the sum of nums[left…right] inclusive. The array never changes.",
 "problem": [
  "Build <code>NumArray(nums)</code> answering many <code>sumRange(left, right)</code> queries: the sum of nums[left…right] inclusive. The array never changes.",
  "Like an odometer: to know the distance between two stops, subtract the readings instead of re-driving the road."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; up to 10⁴ queries.",
  "Pay once in init so each query is cheap."
 ],
 "example": "nums = [-2, 0, 3, -5, 2, -1]\nsumRange(0, 2) → 1\nsumRange(2, 5) → -1\nsumRange(0, 5) → -3",
 "exampleNote": "Inclusive on both ends.",
 "approachCount": 3,
 "best": {
  "time": "O(n) init, O(1) query",
  "space": "O(n)"
 },
 "prev": {
  "title": "Running Sum of 1d Array",
  "url": "/notes/dsa/prefix-sum/running-sum-of-1d-array/"
 },
 "next": {
  "title": "Find Pivot Index",
  "url": "/notes/dsa/prefix-sum/find-pivot-index/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Loop for every query" time="O(n) per query" space="O(1)" >}}
<p><b>Idea.</b> store the array; add up the range each time.</p>

<ol><li>sumRange: reduce nums[left...right].</li></ol>

```swift
class NumArray {
    private let nums: [Int]
    init(_ nums: [Int]) { self.nums = nums }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        nums[left...right].reduce(0, +)
    }
}
```

<p class="dsa-note">10⁴ queries × 10⁴ values = 10⁸.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Precompute every answer" time="O(n²) init, O(1) query" space="O(n²)" >}}
<p><b>Idea.</b> fill a table of all (i, j) sums once; queries are lookups.</p>

<ol><li>For each i, extend j and store the running sum.</li><li>sumRange: table[left][right].</li></ol>

```swift
class NumArray {
    private var table: [[Int]]
    init(_ nums: [Int]) {
        let n = nums.count
        table = Array(repeating: Array(repeating: 0, count: n),
                      count: n)
        for i in 0..<n {
            var sum = 0
            for j in i..<n { sum += nums[j]; table[i][j] = sum }
        }
    }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        table[left][right]
    }
}
```

<p class="dsa-note">10⁸ Ints of memory at n = 10⁴: impractical.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Prefix sums" time="O(n) init, O(1) query" space="O(n)" >}}
<p><b>Idea.</b> prefix[i] = sum of the first i values (prefix[0] = 0). The range is everything up to right minus everything before left.</p>

<ol><li>prefix has n + 1 entries.</li><li>sumRange = prefix[right + 1] − prefix[left].</li></ol>

```swift
class NumArray {
    private var prefix = [0]  // prefix[i] = sum of first i
    init(_ nums: [Int]) {
        for x in nums { prefix.append(prefix.last! + x) }
    }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        prefix[right + 1] - prefix[left]
    }
}
```

<p class="dsa-note">The extra leading 0 removes the left == 0 special case.</p><p class="dsa-why"><b>Follow-up, if values change:</b> prefix sums break (an update shifts O(n) entries). Use a Fenwick tree or segment tree: O(log n) for both updates and queries (#307).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[-2, 0, 3, -5, 2, -1]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Query</th><th>prefix[r + 1]</th><th>prefix[l]</th><th>Answer</th></tr></thead><tbody><tr><td>(0, 2)</td><td>prefix[3] = 1</td><td>prefix[0] = 0</td><td>1</td></tr><tr><td>(2, 5)</td><td>prefix[6] = −3</td><td>prefix[2] = −2</td><td>−1</td></tr><tr class="hit"><td>(0, 5)</td><td>prefix[6] = −3</td><td>prefix[0] = 0</td><td>−3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">prefix = [0, −2, −2, 1, −4, −2, −3].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Loop per query</td><td>O(n) / query</td><td>O(1)</td><td>Few queries</td></tr><tr><td><span class="dsa-dot hue-amber"></span>All answers</td><td>O(1) / query</td><td>O(n²)</td><td>Tiny n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix sums</td><td>O(1) / query</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Many range-sum queries</b> on a fixed array → prefix sums with a leading 0.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>left == right · left == 0 (the leading 0 handles it) · negatives · updates → Fenwick tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/range-sum-query-2d-immutable/">#304 Range Sum Query 2D - Immutable</a> · <a href="/notes/dsa/advanced-data-structures/range-sum-query-mutable/">#307 Range Sum Query - Mutable</a> · <a href="/notes/dsa/prefix-sum/subarray-sum-equals-k/">#560 Subarray Sum Equals K</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>prefix = [0] + running sums; sumRange(l, r) = prefix[r + 1] − prefix[l]. O(1) per query.</p></div></div>
