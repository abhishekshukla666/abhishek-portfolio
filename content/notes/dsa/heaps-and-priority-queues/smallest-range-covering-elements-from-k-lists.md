---
{
 "title": "Smallest Range Covering Elements from K Lists",
 "lc": 632,
 "difficulty": "Hard",
 "tags": [
  "K-way merge",
  "Sliding window"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "K-Way merge",
 "weight": 12,
 "technique": "One pointer per list; the heap gives the min, track the max",
 "description": "Given k sorted lists, find the smallest range [a, b] that includes at least one number from each list. A narrower range wins; for equal widths, the one wit",
 "problem": [
  "Given k sorted lists, find the smallest range [a, b] that includes at least one number from each list. A narrower range wins; for equal widths, the one with smaller a wins.",
  "Keep one current value from each list. The range they span is [min, max]. The only way to shrink it is to advance the list holding the minimum, so pop it from a min-heap and push that list's next value."
 ],
 "constraints": [
  "1 ≤ k ≤ 3500; 1 ≤ list length ≤ 50; −10⁵ ≤ values ≤ 10⁵."
 ],
 "example": "[[4, 10, 15, 24, 26],\n [0, 9, 12, 20],\n [5, 18, 22, 30]] → [20, 24]\n[[1, 2, 3], [1, 2, 3]] → [1, 1]",
 "exampleNote": "24, 20 and 22 come one from each list.",
 "approachCount": 2,
 "best": {
  "time": "O(N log k)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Merge k Sorted Lists",
  "url": "/notes/dsa/heaps-and-priority-queues/merge-k-sorted-lists/"
 },
 "next": {
  "title": "Task Scheduler",
  "url": "/notes/dsa/heaps-and-priority-queues/task-scheduler/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Merge everything, then a sliding window" time="O(N log N)" space="O(N)" >}}
<p><b>Idea.</b> sort all (value, list) pairs; find the shortest window of that array that contains every list, like Minimum Window Substring.</p>

<ol><li>Build and sort (value, list) pairs.</li><li>Expand right; count lists covered.</li><li>While all k covered: record, then shrink left.</li></ol>

```swift
func smallestRange(_ nums: [[Int]]) -> [Int] {
    var all: [(Int, Int)] = []  // (value, list)
    for (i, list) in nums.enumerated() {
        for v in list { all.append((v, i)) }
    }
    all.sort { $0.0 < $1.0 }
    var have = [Int](repeating: 0, count: nums.count)
    var covered = 0, left = 0
    var best = [all[0].0, all[all.count - 1].0]
    for (v, i) in all {
        if have[i] == 0 { covered += 1 }
        have[i] += 1
        while covered == nums.count {  // shrink from the left
            let (lv, li) = all[left]
            if v - lv < best[1] - best[0] { best = [lv, v] }
            have[li] -= 1
            if have[li] == 0 { covered -= 1 }
            left += 1
        }
    }
    return best
}
```

<p class="dsa-note">N = total numbers. Simple to reason about.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Min-heap of one value per list + running max" time="O(N log k)" space="O(k)" >}}
<p><b>Idea.</b> the heap holds each list's current value; hi is the largest of them. Pop the min to get the range [min, hi]; then advance that list. When any list runs out, no later range can cover it.</p>

<ol><li>Push each list's first value; hi = their max.</li><li>Pop (lo, i, j); record [lo, hi] if narrower.</li><li>j is the last of list i → stop; else push its next, hi = max(hi, next).</li></ol>

```swift
func smallestRange(_ nums: [[Int]]) -> [Int] {
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (v, list, j)
    var hi = Int.min
    for (i, list) in nums.enumerated() {
        h.push((list[0], i, 0)); hi = max(hi, list[0])
    }
    var best = [h.top!.0, hi]
    while true {
        let (lo, i, j) = h.pop()!
        if hi - lo < best[1] - best[0] { best = [lo, hi] }
        if j + 1 == nums[i].count { return best }  // list i is done
        let next = nums[i][j + 1]
        h.push((next, i, j + 1)); hi = max(hi, next)
    }
}
```

<p class="dsa-note">Strictly narrower only, so the first of equal widths (smaller a) is kept.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the first example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>List</th><th>Range [lo, hi]</th><th>Best</th><th>Push</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>[0, 5]</td><td>[0, 5]</td><td>9</td></tr><tr><td>4</td><td>0</td><td>[4, 9]</td><td>[0, 5]</td><td>10</td></tr><tr><td>5</td><td>2</td><td>[5, 10]</td><td>[0, 5]</td><td>18</td></tr><tr><td>9, 10, 12</td><td>1, 0, 1</td><td>widths 9, 8, 6</td><td>[0, 5]</td><td>12, 15, 20</td></tr><tr><td>15</td><td>0</td><td>[15, 20]</td><td>[0, 5] (tie)</td><td>24</td></tr><tr><td>18</td><td>2</td><td>[18, 24]</td><td>[0, 5]</td><td>22</td></tr><tr class="hit"><td>20</td><td>1</td><td>[20, 24]</td><td>[20, 24]</td><td>list 1 done ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Merge + window</td><td>O(N log N)</td><td>O(N)</td><td>Familiar pattern</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Heap + max</td><td>O(N log k)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pick one element from each of k sorted lists to minimise max − min → <b>heap of current elements + running max</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One list → [first, first] · identical lists · a list of length 1 ends things quickly.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/minimum-window-substring/">#76 Minimum Window Substring</a> · <a href="/notes/dsa/heaps-and-priority-queues/merge-k-sorted-lists/">#23 Merge k Sorted Lists</a> · <a href="/notes/dsa/heaps-and-priority-queues/kth-smallest-element-in-a-sorted-matrix/">#378 Kth Smallest Element in a Sorted Matrix</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>heap of (value, list, idx) + hi; pop lo → try [lo, hi]; stop when that list ends; push next, update hi.</p></div></div>
