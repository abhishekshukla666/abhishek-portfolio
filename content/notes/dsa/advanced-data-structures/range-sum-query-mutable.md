---
{
 "title": "Range Sum Query - Mutable",
 "lc": 307,
 "difficulty": "Medium",
 "tags": [
  "Fenwick tree",
  "Segment tree"
 ],
 "chapter": "Advanced Data Structures",
 "chapterNum": "33",
 "chapterSlug": "advanced-data-structures",
 "hue": "blue",
 "subtopic": "Fenwick and segment trees",
 "weight": 1,
 "technique": "Point update, prefix query in O(log n)",
 "description": "Build NumArray(nums) with update(index, val) and sumRange(left, right), many times each.",
 "problem": [
  "Build <code>NumArray(nums)</code> with <code>update(index, val)</code> and <code>sumRange(left, right)</code>, many times each.",
  "A prefix-sum array answers sums in O(1) but an update must rewrite O(n) prefixes. A Fenwick tree (binary indexed tree) or a segment tree stores partial sums over power-of-two blocks, so both operations touch only O(log n) blocks."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 · 10⁴; at most 3 · 10⁴ calls; −100 ≤ values ≤ 100."
 ],
 "example": "NumArray([1, 3, 5])\nsumRange(0, 2) → 9\nupdate(1, 2)\nsumRange(0, 2) → 8",
 "exampleNote": "After the update the array is [1, 2, 5].",
 "approachCount": 3,
 "best": {
  "time": "O(log n) both",
  "space": "O(n)"
 },
 "prev": null,
 "next": {
  "title": "Range Sum Query 2D - Mutable",
  "url": "/notes/dsa/advanced-data-structures/range-sum-query-2d-mutable/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Plain array" time="update O(1), sum O(n)" space="O(n)" >}}
<p><b>Idea.</b> store the values and add up the range on every query.</p>

<ol><li>update: overwrite.</li><li>sumRange: loop from left to right.</li></ol>

```swift
class NumArray {
    private var a: [Int]

    init(_ nums: [Int]) { a = nums }

    func update(_ index: Int, _ val: Int) { a[index] = val }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        a[left...right].reduce(0, +)
    }
}
```

<p class="dsa-note">9 · 10⁸ additions in the worst case.</p>
{{< /approach >}}

{{< approach n="2" kind="Segment tree" hue="blue" title="Iterative segment tree" time="O(log n) both" space="O(2n)" >}}
<p><b>Idea.</b> leaves at t[n…2n − 1], each parent holds the sum of its two children. An update walks up from the leaf; a query walks two boundaries up and adds the nodes that fall inside.</p>

<ol><li>Build: leaves, then t[i] = t[2i] + t[2i + 1] for i = n − 1 down to 1.</li><li>update: set the leaf, recompute parents.</li><li>sumRange over [l, r + 1): odd l → take t[l], l += 1; odd r → r −= 1, take t[r]; halve both.</li></ol>

```swift
class NumArray {
    private var t: [Int]
    private let n: Int

    init(_ nums: [Int]) {
        n = nums.count
        t = [Int](repeating: 0, count: 2 * n)
        for i in 0..<n { t[n + i] = nums[i] }          // leaves
        for i in stride(from: n - 1, to: 0, by: -1) {
            t[i] = t[2 * i] + t[2 * i + 1]
        }
    }

    func update(_ index: Int, _ val: Int) {
        var i = index + n
        t[i] = val
        while i > 1 { i /= 2; t[i] = t[2 * i] + t[2 * i + 1] }
    }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        var l = left + n, r = right + n + 1, s = 0     // [l, r)
        while l < r {
            if l & 1 == 1 { s += t[l]; l += 1 }
            if r & 1 == 1 { r -= 1; s += t[r] }
            l /= 2; r /= 2
        }
        return s
    }
}
```

<p class="dsa-note">The same shape handles min, max or gcd by changing the combine.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Fenwick tree" time="O(log n) both" space="O(n)" >}}
<p><b>Idea.</b> tree[i] holds the sum of the block that ends at i and has length <code>i &amp; −i</code> (the lowest set bit). Adding walks up by adding that bit; a prefix sum walks down by removing it.</p>

<ol><li>1-based; build by adding each value.</li><li>update: add (val − old) at index + 1.</li><li>sumRange = prefix(right + 1) − prefix(left).</li></ol>

```swift
class NumArray {
    private var tree: [Int]
    private var nums: [Int]

    init(_ nums: [Int]) {
        self.nums = nums
        tree = [Int](repeating: 0, count: nums.count + 1)
        for (i, x) in nums.enumerated() { add(i + 1, x) }
    }

    private func add(_ i: Int, _ delta: Int) {
        var i = i
        while i < tree.count { tree[i] += delta; i += i & -i }
    }

    private func prefix(_ i: Int) -> Int {     // first i values
        var i = i, s = 0
        while i > 0 { s += tree[i]; i -= i & -i }
        return s
    }

    func update(_ index: Int, _ val: Int) {
        add(index + 1, val - nums[index])
        nums[index] = val
    }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        prefix(right + 1) - prefix(left)
    }
}
```

<p class="dsa-note">The shortest correct structure for point update + prefix sum.</p><p class="dsa-why"><b>Why i &amp; −i?</b> In two's complement, −i flips every bit above the lowest 1, so the AND keeps only that bit: the length of the block tree[i] covers.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">Fenwick over [1, 3, 5] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Touches</th><th>Result</th></tr></thead><tbody><tr><td>build</td><td class=mono>tree = [_, 1, 4, 5]</td><td class=mono>—</td></tr><tr><td>prefix(3)</td><td class=mono>tree[3] + tree[2] = 5 + 4</td><td class=mono>9</td></tr><tr><td>update(1, 2)</td><td class=mono>add −1 at 2, then 4 (stop)</td><td class=mono>tree = [_, 1, 3, 5]</td></tr><tr class="hit"><td>prefix(3)</td><td class=mono>5 + 3</td><td class=mono>8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Plain array</td><td>O(n) query</td><td>O(n)</td><td>Few queries</td></tr><tr><td><span class="dsa-dot hue-blue"></span>Segment tree</td><td>O(log n)</td><td>O(2n)</td><td>Other combine ops</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Fenwick</td><td>O(log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Sums over ranges with <b>updates in between</b> → Fenwick tree (sums) or segment tree (any associative combine).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>left == right → one element · update to the same value adds 0 · use 1-based indices inside the Fenwick.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/range-sum-query-immutable/">#303 Range Sum Query - Immutable</a> · <a href="/notes/dsa/advanced-data-structures/range-sum-query-2d-mutable/">#308 Range Sum Query 2D - Mutable</a> · <a href="/notes/dsa/advanced-data-structures/count-of-smaller-numbers-after-self/">#315 Count of Smaller Numbers After Self</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>add: i += i &amp; −i; prefix: i −= i &amp; −i; sum(l, r) = prefix(r + 1) − prefix(l).</p></div></div>
