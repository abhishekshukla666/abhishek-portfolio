---
{
 "title": "Find K Pairs with Smallest Sums",
 "lc": 373,
 "difficulty": "Medium",
 "tags": [
  "K-way merge",
  "Min-heap"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "K-Way merge",
 "weight": 10,
 "technique": "Row i of pairs is sorted; merge the rows lazily",
 "description": "nums1 and nums2 are sorted ascending. Return the k pairs (u, v), u from nums1 and v from nums2, with the smallest sums.",
 "problem": [
  "nums1 and nums2 are sorted ascending. Return the k pairs (u, v), u from nums1 and v from nums2, with the smallest sums.",
  "Picture a grid where cell (i, j) holds nums1[i] + nums2[j]. Each row is sorted, so this is a k-way merge: start with column 0 of every row and, after popping (i, j), push (i, j + 1)."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 10⁵; 1 ≤ k ≤ 10⁴ (and k ≤ m · n).",
  "Pairs with equal sums may come in any order."
 ],
 "example": "[1, 7, 11], [2, 4, 6], k = 3\n→ [[1, 2], [1, 4], [1, 6]]\n[1, 1, 2], [1, 2, 3], k = 2\n→ [[1, 1], [1, 1]]",
 "exampleNote": "In the first, every row-0 pair beats 7 + 2 = 9.",
 "approachCount": 2,
 "best": {
  "time": "O(k log k)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Kth Smallest Element in a Sorted Matrix",
  "url": "/notes/dsa/heaps-and-priority-queues/kth-smallest-element-in-a-sorted-matrix/"
 },
 "next": {
  "title": "Merge k Sorted Lists",
  "url": "/notes/dsa/heaps-and-priority-queues/merge-k-sorted-lists/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every pair, sorted" time="O(m · n log(m · n))" space="O(m · n)" >}}
<p><b>Idea.</b> build all m · n pairs, sort by sum, take k.</p>

<ol><li>Double loop to build pairs.</li><li>Sort by u + v; prefix k.</li></ol>

```swift
func kSmallestPairs(_ nums1: [Int], _ nums2: [Int],
                    _ k: Int) -> [[Int]] {
    var all: [[Int]] = []
    for a in nums1 { for b in nums2 { all.append([a, b]) } }
    all.sort { $0[0] + $0[1] < $1[0] + $1[1] }
    return Array(all.prefix(k))
}
```

<p class="dsa-note">Up to 10¹⁰ pairs at full size.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Min-heap over row heads" time="O(k log k)" space="O(k)" >}}
<p><b>Idea.</b> seed the heap with (i, 0) for the first min(m, k) rows. Each pop is the next smallest sum; push its right neighbour (i, j + 1).</p>

<ol><li>Push (nums1[i] + nums2[0], i, 0) for i &lt; min(m, k).</li><li>Pop; append [nums1[i], nums2[j]].</li><li>j + 1 &lt; n → push (i, j + 1). Stop at k.</li></ol>

```swift
func kSmallestPairs(_ nums1: [Int], _ nums2: [Int],
                    _ k: Int) -> [[Int]] {
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (sum, i, j)
    for i in 0..<min(nums1.count, k) {
        h.push((nums1[i] + nums2[0], i, 0))
    }
    var out: [[Int]] = []
    while out.count < k, let t = h.pop() {
        let (i, j) = (t.1, t.2)
        out.append([nums1[i], nums2[j]])
        if j + 1 < nums2.count {
            h.push((nums1[i] + nums2[j + 1], i, j + 1))
        }
    }
    return out
}
```

<p class="dsa-note">Only moving right means no pair is pushed twice, so no visited set is needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 7, 11], [2, 4, 6], k = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Heap (sum i j)</th><th>Pop</th><th>Output</th><th>Push</th></tr></thead><tbody><tr><td>3·0·0, 9·1·0, 13·2·0</td><td>3</td><td>[1, 2]</td><td>5·0·1</td></tr><tr><td>5·0·1, 9, 13</td><td>5</td><td>[1, 4]</td><td>7·0·2</td></tr><tr class="hit"><td>7·0·2, 9, 13</td><td>7</td><td>[1, 6] ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(mn log mn)</td><td>O(mn)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Heap merge</td><td>O(k log k)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Smallest k combinations from sorted inputs → treat each row as a sorted list and <b>k-way merge</b> lazily.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k larger than m · n · duplicates · negative values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/kth-smallest-element-in-a-sorted-matrix/">#378 Kth Smallest Element in a Sorted Matrix</a> · <a href="/notes/dsa/heaps-and-priority-queues/merge-k-sorted-lists/">#23 Merge k Sorted Lists</a> · <a href="/notes/dsa/binary-search/find-k-th-smallest-pair-distance/">#719 Find K-th Smallest Pair Distance</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>seed (i, 0) for i &lt; min(m, k); pop → output, push (i, j + 1); stop at k.</p></div></div>
