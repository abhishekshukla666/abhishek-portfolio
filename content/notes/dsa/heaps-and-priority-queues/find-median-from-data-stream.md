---
{
 "title": "Find Median from Data Stream",
 "lc": 295,
 "difficulty": "Hard",
 "tags": [
  "Two heaps",
  "Design"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Two heaps",
 "weight": 6,
 "technique": "Max-heap for the lower half, min-heap for the upper half",
 "description": "Design addNum(num) and findMedian(). The median is the middle value, or the mean of the two middle values when the count is even.",
 "problem": [
  "Design addNum(num) and findMedian(). The median is the middle value, or the mean of the two middle values when the count is even.",
  "Split the numbers at the middle: the lower half in a max-heap, the upper half in a min-heap. Their two tops are the values on either side of the middle, readable in O(1)."
 ],
 "constraints": [
  "−10⁵ ≤ num ≤ 10⁵; up to 5 · 10⁴ calls.",
  "findMedian is only called after at least one addNum."
 ],
 "example": "addNum(1)\naddNum(2)\nfindMedian() → 1.5\naddNum(3)\nfindMedian() → 2.0",
 "exampleNote": "Invariant: low has the same count as high, or one more.",
 "approachCount": 2,
 "best": {
  "time": "add O(log n), median O(1)",
  "space": "O(n)"
 },
 "prev": {
  "title": "K Closest Points to Origin",
  "url": "/notes/dsa/heaps-and-priority-queues/k-closest-points-to-origin/"
 },
 "next": {
  "title": "Sliding Window Median",
  "url": "/notes/dsa/heaps-and-priority-queues/sliding-window-median/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sorted array, binary-search insert" time="add O(n), median O(1)" space="O(n)" >}}
<p><b>Idea.</b> keep the values sorted and read the middle.</p>

<ol><li>Find the insert index by binary search.</li><li>insert(at:) shifts elements.</li><li>Median from index n / 2 (and n / 2 − 1).</li></ol>

```swift
class MedianFinder {
    private var a: [Int] = []  // kept sorted
    func addNum(_ num: Int) {
        var lo = 0, hi = a.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if a[mid] < num { lo = mid + 1 } else { hi = mid }
        }
        a.insert(num, at: lo)
    }
    func findMedian() -> Double {
        let n = a.count
        return n % 2 == 1 ? Double(a[n / 2])
            : Double(a[n / 2 - 1] + a[n / 2]) / 2
    }
}
```

<p class="dsa-note">Fine for a few thousand values; the shifting dominates.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two heaps" time="add O(log n), median O(1)" space="O(n)" >}}
<p><b>Idea.</b> push into low, then move low's largest to high so every value in low ≤ every value in high. If high became bigger, move its smallest back.</p>

<ol><li>low.push(num); high.push(low.pop()).</li><li>high.count &gt; low.count → low.push(high.pop()).</li><li>Odd count: low.top. Even: average of the two tops.</li></ol>

```swift
class MedianFinder {
    private var low = Heap<Int>(by: >)   // lower half, max on top
    private var high = Heap<Int>(by: <)  // upper half, min on top
    func addNum(_ num: Int) {
        low.push(num)
        high.push(low.pop()!)  // low's largest moves up
        if high.count > low.count { low.push(high.pop()!) }
    }
    func findMedian() -> Double {
        low.count > high.count ? Double(low.top!)
            : Double(low.top! + high.top!) / 2
    }
}
```

<p class="dsa-note">The detour through low keeps the halves ordered without comparing num to anything.</p><p class="dsa-why"><b>Follow-ups:</b> if every number is in 0…100, use 101 counters and walk them (O(100) per median). If 99% are in that range, keep counters plus two plain counts for the values below and above.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>low (max first)</th><th>high (min first)</th><th>Median</th></tr></thead><tbody><tr><td>addNum(1)</td><td>1</td><td></td><td></td></tr><tr><td>addNum(2)</td><td>1</td><td>2</td><td></td></tr><tr><td>findMedian</td><td>1</td><td>2</td><td>1.5</td></tr><tr><td>addNum(3)</td><td>2 1</td><td>3</td><td></td></tr><tr class="hit"><td>findMedian</td><td>2 1</td><td>3</td><td>2.0 ✓</td></tr></tbody></table></div>

<p class="dsa-note">addNum(3): 3 enters low, moves to high (now 2 3); high is bigger, so 2 moves back down.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sorted array</td><td>O(n) add</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two heaps</td><td>O(log n) add</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Running median, or anything that needs "the middle" of a changing set → <b>two heaps</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One value · all equal · negatives · even count averages two tops.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/sliding-window-median/">#480 Sliding Window Median</a> · <a href="/notes/dsa/heaps-and-priority-queues/ipo/">#502 IPO</a> · <a href="/notes/dsa/binary-search/median-of-two-sorted-arrays/">#4 Median of Two Sorted Arrays</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>low.push(x); high.push(low.pop()); if high bigger, low.push(high.pop()); median from tops.</p></div></div>
