---
{
 "title": "Find the Kth Largest Integer in the Array",
 "lc": 1985,
 "difficulty": "Medium",
 "tags": [
  "Comparator",
  "Quickselect"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Custom comparators",
 "weight": 9,
 "technique": "Compare by length, then text",
 "description": "nums holds integers written as strings (up to 100 digits, no leading zeros). Return the k-th largest, as a string. Duplicates count separately.",
 "problem": [
  "<code>nums</code> holds integers written as <b>strings</b> (up to 100 digits, no leading zeros). Return the k-th largest, as a string. Duplicates count separately.",
  "Like ranking cheques by amount without a calculator: more digits means bigger; with the same number of digits, read left to right like a dictionary."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁴; 1 ≤ nums[i].length ≤ 100.",
  "Too long for Int, so compare as text."
 ],
 "example": "[\"3\", \"6\", \"7\", \"10\"], k = 4 → \"3\"\n[\"2\", \"21\", \"12\", \"1\"], k = 3 → \"2\"\n[\"0\", \"0\"], k = 2 → \"0\"",
 "exampleNote": "Plain string order would put \"10\" before \"3\"; length must come first.",
 "approachCount": 3,
 "best": {
  "time": "O(n · L) avg",
  "space": "O(n · L)"
 },
 "prev": {
  "title": "Tim Sort",
  "url": "/notes/dsa/sorting/tim-sort/"
 },
 "next": {
  "title": "Sort Characters By Frequency",
  "url": "/notes/dsa/sorting/sort-characters-by-frequency/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Remove the maximum k − 1 times" time="O(k · n · L)" space="O(n · L)" >}}
<p><b>Idea.</b> the k-th largest is what's left on top after removing the largest k − 1 times.</p>

<ol><li>Find the max with the comparator; remove it.</li><li>Repeat k − 1 times; return the max.</li></ol>

```swift
func kthLargestNumber(_ nums: [String], _ k: Int) -> String {
    var a = nums
    for _ in 1..<k {
        let i = a.indices.max { less(a[$0], a[$1]) }!
        a.remove(at: i)
    }
    return a.max(by: less)!
}

// numeric order for digit strings without leading zeros
private func less(_ x: String, _ y: String) -> Bool {
    let (m, n) = (x.utf8.count, y.utf8.count)
    return m != n ? m < n : x < y
}
```

<p class="dsa-note">Quadratic when k is close to n.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort with the custom comparator" time="O(n log n · L)" space="O(n · L)" >}}
<p><b>Idea.</b> sort descending with "longer is bigger, else compare text"; the answer is at index k − 1.</p>

<ol><li><code>sorted { less($1, $0) }</code> gives descending order.</li><li>Return element k − 1.</li></ol>

```swift
func kthLargestNumber(_ nums: [String], _ k: Int) -> String {
    nums.sorted { less($1, $0) }[k - 1]  // descending
}
```

<p class="dsa-note">Short and what most people write first.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Quickselect with a three-way partition" time="O(n · L) avg" space="O(n · L)" >}}
<p><b>Idea.</b> only the element at one sorted position matters. Partition around a random pivot into less / equal / greater and keep only the side containing that position.</p>

<ol><li>target = n − k (its index in ascending order).</li><li>Partition [lo, hi] into &lt; pivot, = pivot, &gt; pivot.</li><li>target inside the equal block → done; else narrow.</li></ol>

```swift
func kthLargestNumber(_ nums: [String], _ k: Int) -> String {
    var a = nums
    let target = a.count - k  // index in ascending order
    var lo = 0, hi = a.count - 1
    while true {
        let pivot = a[Int.random(in: lo...hi)]
        var lt = lo, i = lo, gt = hi
        while i <= gt {  // Dutch-flag partition
            if less(a[i], pivot) {
                a.swapAt(lt, i); lt += 1; i += 1
            } else if less(pivot, a[i]) {
                a.swapAt(i, gt); gt -= 1
            } else {
                i += 1
            }
        }
        if target < lt { hi = lt - 1 }
        else if target > gt { lo = gt + 1 }
        else { return a[target] }
    }
}
```

<p class="dsa-note">The three-way split keeps many duplicates (like ["0", "0", …]) linear.</p><p class="dsa-why"><b>Why <code>utf8.count</code>?</b> For native Swift strings it's O(1), while <code>count</code> walks every Character. <b>Alternative:</b> a min-heap of size k gives O(n log k), but Swift has no built-in heap.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">["2", "21", "12", "1"], k = 3 → target index 1 · approach 3 (pivots picked for the example)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Range</th><th>Pivot</th><th>After partition</th><th>lt … gt</th><th>Next</th></tr></thead><tbody><tr><td>0 … 3</td><td class=mono>"12"</td><td class=mono>[2, 1, 12, 21]</td><td class=mono>2 … 2</td><td class=mono>target 1 &lt; 2 → hi = 1</td></tr><tr class="hit"><td>0 … 1</td><td class=mono>"2"</td><td class=mono>[1, 2]</td><td class=mono>1 … 1</td><td class=mono>target 1 inside → "2" ✓</td></tr></tbody></table></div>

<p class="dsa-note">"2" &lt; "12" because it has fewer digits, even though "2" &gt; "12" as plain text.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Remove max k − 1 times</td><td>O(k · n · L)</td><td>O(n · L)</td><td>Tiny k</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort with comparator</td><td>O(n log n · L)</td><td>O(n · L)</td><td>Simple default</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Quickselect, 3-way</td><td>O(n · L) avg</td><td>O(n · L)</td><td>Best average time</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A non-standard order (numbers as strings, by frequency, by key) → write a <b>strict less-than</b> and give it to sort or quickselect.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Different lengths ("10" vs "3") · many duplicates · k = 1 or k = n · "0".</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element in an Array</a> · #179 Largest Number · <a href="/notes/dsa/heaps-and-priority-queues/k-closest-points-to-origin/">#973 K Closest Points to Origin</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>less = shorter, or same length and smaller text. Sort descending and take k − 1, or quickselect index n − k with a 3-way partition.</p></div></div>
