---
{
 "title": "Sliding Window Median",
 "lc": 480,
 "difficulty": "Hard",
 "tags": [
  "Two heaps",
  "Lazy deletion",
  "Sliding window"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Two heaps",
 "weight": 7,
 "technique": "Mark the leaving value; remove it only when it reaches a top",
 "description": "Return the median of every window of size k as it slides one step at a time across nums.",
 "problem": [
  "Return the median of every window of size k as it slides one step at a time across nums.",
  "Two heaps again, but now values must also leave. A heap can't delete from the middle, so remember the departed value in a <b>gone</b> count and throw it away when it surfaces at a top. A balance counter keeps the live halves even."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵; values span the full 32-bit range.",
  "Average the two middles as Double, so the sum can't overflow."
 ],
 "example": "[1, 3, -1, -3, 5, 3, 6, 7], k = 3\n→ [1, -1, -1, 3, 5, 6]",
 "exampleNote": "The windows are [1 3 −1], [3 −1 −3], [−1 −3 5], …",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Find Median from Data Stream",
  "url": "/notes/dsa/heaps-and-priority-queues/find-median-from-data-stream/"
 },
 "next": {
  "title": "IPO",
  "url": "/notes/dsa/heaps-and-priority-queues/ipo/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort every window" time="O(n · k log k)" space="O(k)" >}}
<p><b>Idea.</b> slice, sort and read the middle, for each of the n − k + 1 windows.</p>

<ol><li>For each start i: sort nums[i..&lt;i + k].</li><li>Odd k: w[k / 2]; even: average the middles.</li></ol>

```swift
func medianSlidingWindow(_ nums: [Int], _ k: Int) -> [Double] {
    (0...nums.count - k).map { i in
        let w = nums[i..<i + k].sorted()
        return k % 2 == 1 ? Double(w[k / 2])
            : (Double(w[k / 2 - 1]) + Double(w[k / 2])) / 2
    }
}
```

<p class="dsa-note">Too slow for k near n.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sorted window, binary-search remove and insert" time="O(n · k)" space="O(k)" >}}
<p><b>Idea.</b> keep the window sorted: binary-search the leaving value and remove it, binary-search the entering value and insert it.</p>

<ol><li>w = first k sorted.</li><li>Each step: remove at lowerBound(old), insert at lowerBound(new).</li><li>Read the middle.</li></ol>

```swift
func medianSlidingWindow(_ nums: [Int], _ k: Int) -> [Double] {
    var w = nums[0..<k].sorted()
    func lowerBound(_ x: Int) -> Int {
        var lo = 0, hi = w.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if w[mid] < x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
    func median() -> Double {
        k % 2 == 1 ? Double(w[k / 2])
            : (Double(w[k / 2 - 1]) + Double(w[k / 2])) / 2
    }
    var out = [median()]
    for i in k..<nums.count {
        w.remove(at: lowerBound(nums[i - k]))
        w.insert(nums[i], at: lowerBound(nums[i]))
        out.append(median())
    }
    return out
}
```

<p class="dsa-note">Memory moves make this fast in practice despite O(k) per step.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two heaps with lazy deletion" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> low holds the lower half (max on top), high the upper half. The leaving value is only counted in gone; balance records which side lost and gained a live value, and one move fixes it. Then pop dead values off both tops.</p>

<ol><li>balance = old ≤ low.top ? −1 : +1; gone[old] += 1.</li><li>Push new into low (+1) or high (−1).</li><li>balance &lt; 0 → move high → low; &gt; 0 → move low → high.</li><li>Prune gone values from both tops; record the median.</li></ol>

```swift
func medianSlidingWindow(_ nums: [Int], _ k: Int) -> [Double] {
    var low = Heap<Int>(by: >), high = Heap<Int>(by: <)
    var gone: [Int: Int] = [:]  // value → dead copies in a heap
    for x in nums[0..<k] { low.push(x) }
    for _ in 0..<k / 2 { high.push(low.pop()!) }
    func median() -> Double {
        k % 2 == 1 ? Double(low.top!)
            : (Double(low.top!) + Double(high.top!)) / 2
    }
    var out = [median()]
    for i in k..<nums.count {
        let old = nums[i - k], add = nums[i]
        var balance = old <= low.top! ? -1 : 1  // side that lost
        gone[old, default: 0] += 1
        if add <= low.top! { low.push(add); balance += 1 }
        else { high.push(add); balance -= 1 }
        if balance < 0 { low.push(high.pop()!) }  // low is short
        if balance > 0 { high.push(low.pop()!) }  // high is short
        while let t = low.top, gone[t, default: 0] > 0 {
            gone[t]! -= 1; low.pop()
        }
        while let t = high.top, gone[t, default: 0] > 0 {
            gone[t]! -= 1; high.pop()
        }
        out.append(median())
    }
    return out
}
```

<p class="dsa-note">Dead values stay in the heaps until they surface, so the heaps can hold up to n items.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 3 (live values only)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Out, in</th><th>balance</th><th>low</th><th>high</th><th>Median</th></tr></thead><tbody><tr><td>start</td><td></td><td>1 −1</td><td>3</td><td>1</td></tr><tr><td>1, −3</td><td>0</td><td>−1 −3</td><td>3</td><td>−1</td></tr><tr><td>3, 5</td><td>0</td><td>−1 −3</td><td>5</td><td>−1</td></tr><tr><td>−1, 3</td><td>−2 → move 5 down? no: 3 up</td><td>3 −3</td><td>5</td><td>3</td></tr><tr><td>−3, 6</td><td>−2</td><td>5 3</td><td>6</td><td>5</td></tr><tr class="hit"><td>5, 7</td><td>−2</td><td>6 3</td><td>7</td><td>6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort each window</td><td>O(n · k log k)</td><td>O(k)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sorted window</td><td>O(n · k)</td><td>O(k)</td><td>Short, fast in practice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two heaps, lazy</td><td>O(n log n)</td><td>O(n)</td><td>Large k</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Median (or any rank) of a <b>sliding</b> window → two heaps + <b>lazy deletion</b>, or a sorted window.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 · k = n · duplicates of the leaving value · large values (average as Double).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/find-median-from-data-stream/">#295 Find Median from Data Stream</a> · <a href="/notes/dsa/queues/sliding-window-maximum/">#239 Sliding Window Maximum</a> · #1825 Finding MK Average</p></div><div class="tk hue-green"><span class="num">In one line</span><p>balance by side; gone[old] += 1; push new; one move fixes balance; prune both tops.</p></div></div>
