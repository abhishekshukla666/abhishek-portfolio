---
{
 "title": "Count of Smaller Numbers After Self",
 "lc": 315,
 "difficulty": "Hard",
 "tags": [
  "Fenwick tree",
  "Merge sort",
  "Coordinate compression"
 ],
 "chapter": "Advanced Data Structures",
 "chapterNum": "33",
 "chapterSlug": "advanced-data-structures",
 "hue": "blue",
 "subtopic": "Fenwick and segment trees",
 "weight": 3,
 "technique": "Scan right to left, count smaller values seen",
 "description": "Return counts where counts[i] is the number of elements to the right of nums[i] that are smaller than it.",
 "problem": [
  "Return counts where counts[i] is the number of elements to the right of nums[i] that are smaller than it.",
  "Scan from the right and keep a frequency table of values already seen. counts[i] is the number of seen values below nums[i]: a prefix sum over the value axis. With values compressed to ranks, a Fenwick tree gives that in O(log n)."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴."
 ],
 "example": "[5, 2, 6, 1] → [2, 1, 1, 0]\n[−1, −1] → [0, 0]",
 "exampleNote": "Right of 5: 2 and 1 are smaller.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Range Sum Query 2D - Mutable",
  "url": "/notes/dsa/advanced-data-structures/range-sum-query-2d-mutable/"
 },
 "next": {
  "title": "Falling Squares",
  "url": "/notes/dsa/advanced-data-structures/falling-squares/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every later element" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> for each i, count j &gt; i with nums[j] &lt; nums[i].</p>

<ol><li>Two loops.</li></ol>

```swift
func countSmaller(_ nums: [Int]) -> [Int] {
    nums.indices.map { i in
        nums[(i + 1)...].filter { $0 < nums[i] }.count
    }
}
```

<p class="dsa-note">5 · 10⁹ comparisons at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Merge sort" hue="blue" title="Merge sort on indices" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> while merging two sorted halves, when a left element is placed, the right elements already placed before it are exactly the smaller ones to its right.</p>

<ol><li>Sort an index array by value.</li><li>Merge: take left if ≤ right (ties: equal isn't smaller).</li><li>When taking left idx[i], counts += (j − mid).</li></ol>

```swift
func countSmaller(_ nums: [Int]) -> [Int] {
    var idx = Array(nums.indices), tmp = idx
    var counts = [Int](repeating: 0, count: nums.count)
    func sort(_ lo: Int, _ hi: Int) {   // idx[lo..<hi] by value
        if hi - lo < 2 { return }
        let mid = (lo + hi) / 2
        sort(lo, mid); sort(mid, hi)
        var i = lo, j = mid, k = lo
        while i < mid || j < hi {
            if j == hi || (i < mid && nums[idx[i]] <= nums[idx[j]]) {
                counts[idx[i]] += j - mid   // smaller ones from the right
                tmp[k] = idx[i]; i += 1
            } else {
                tmp[k] = idx[j]; j += 1
            }
            k += 1
        }
        for t in lo..<hi { idx[t] = tmp[t] }
    }
    sort(0, nums.count)
    return counts
}
```

<p class="dsa-note">Counting inversions per element.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Fenwick tree over value ranks" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> compress values to ranks 1…u. From the right: query how many seen ranks are below this one, then add this rank.</p>

<ol><li>rank[v] = position in sorted unique values (1-based).</li><li>i from right: out[i] = prefix(rank − 1); add(rank, 1).</li></ol>

```swift
func countSmaller(_ nums: [Int]) -> [Int] {
    let sorted = Array(Set(nums)).sorted()
    var rank: [Int: Int] = [:]
    for (i, v) in sorted.enumerated() { rank[v] = i + 1 }
    var tree = [Int](repeating: 0, count: sorted.count + 1)
    var out = [Int](repeating: 0, count: nums.count)
    for i in stride(from: nums.count - 1, through: 0, by: -1) {
        var j = rank[nums[i]]! - 1, s = 0   // seen ranks below
        while j > 0 { s += tree[j]; j -= j & -j }
        out[i] = s
        j = rank[nums[i]]!
        while j < tree.count { tree[j] += 1; j += j & -j }
    }
    return out
}
```

<p class="dsa-note">The same scan answers "how many greater", or counts in any value window.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[5, 2, 6, 1] · ranks 1 → 1, 2 → 2, 5 → 3, 6 → 4 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Value (rank)</th><th>Seen ranks below</th><th>out[i]</th></tr></thead><tbody><tr><td>3</td><td>1 (1)</td><td>none</td><td>0</td></tr><tr><td>2</td><td>6 (4)</td><td>{1}</td><td>1</td></tr><tr><td>1</td><td>2 (2)</td><td>{1}</td><td>1</td></tr><tr class="hit"><td>0</td><td>5 (3)</td><td>{1, 2}</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²)</td><td>O(1)</td><td>Tiny input</td></tr><tr><td><span class="dsa-dot hue-blue"></span>Merge sort</td><td>O(n log n)</td><td>O(n)</td><td>No tree</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Fenwick on ranks</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>For each element, <b>how many later (or earlier) elements are smaller</b> → scan and query a Fenwick tree over value ranks (or merge sort).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal values don't count · negative values need compression or an offset · last element → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/reverse-pairs/">#493 Reverse Pairs</a> · <a href="/notes/dsa/divide-and-conquer/count-of-range-sum/">#327 Count of Range Sum</a> · <a href="/notes/dsa/advanced-data-structures/number-of-pairs-satisfying-inequality/">#2426 Number of Pairs Satisfying Inequality</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Ranks; from the right: out[i] = prefix(rank − 1), then add(rank).</p></div></div>
