---
{
 "title": "Contains Duplicate III",
 "lc": 220,
 "difficulty": "Hard",
 "tags": [
  "Bucketing",
  "Sliding window"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Counting and bucketing",
 "weight": 12,
 "technique": "Value buckets of width t + 1",
 "description": "Is there a pair i ≠ j with |i − j| ≤ indexDiff and |nums[i] − nums[j]| ≤ valueDiff?",
 "problem": [
  "Is there a pair i ≠ j with <code>|i − j| ≤ indexDiff</code> and <code>|nums[i] − nums[j]| ≤ valueDiff</code>?",
  "Like checking a parking log: did two cars of nearly the same length park within a few spots of each other? Sort cars into length bins as they arrive, and forget cars too far back."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; values in ±10⁹.",
  "1 ≤ indexDiff ≤ n; 0 ≤ valueDiff ≤ 10⁹."
 ],
 "example": "nums = [1, 2, 3, 1]\nindexDiff = 3, valueDiff = 0 → true\n\nnums = [1, 5, 9, 1, 5, 9]\nindexDiff = 2, valueDiff = 3 → false",
 "exampleNote": "In the second case equal values are 3 apart, and values 2 apart differ by 4.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Maximum Gap",
  "url": "/notes/dsa/sorting/maximum-gap/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check the next indexDiff values" time="O(n · k)" space="O(1)" >}}
<p><b>Idea.</b> for each i, compare with the following indexDiff elements.</p>

<ol><li>j from i + 1 to i + indexDiff.</li><li>|nums[i] − nums[j]| ≤ valueDiff → true.</li></ol>

```swift
func containsNearbyAlmostDuplicate(_ nums: [Int],
        _ indexDiff: Int, _ valueDiff: Int) -> Bool {
    for i in nums.indices {
        for j in (i + 1)..<min(nums.count, i + indexDiff + 1)
        where abs(nums[i] - nums[j]) <= valueDiff {
            return true
        }
    }
    return false
}
```

<p class="dsa-note">Up to 10¹⁰ checks when indexDiff is large.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sorted window + binary search" time="O(n log k) search" space="O(k)" >}}
<p><b>Idea.</b> keep the last indexDiff values sorted. For x, binary search the first value ≥ x − valueDiff; if it's ≤ x + valueDiff, there's a match.</p>

<ol><li>Find the first value ≥ x − valueDiff.</li><li>≤ x + valueDiff → true.</li><li>Insert x; drop nums[i − indexDiff].</li></ol>

```swift
func containsNearbyAlmostDuplicate(_ nums: [Int],
        _ indexDiff: Int, _ valueDiff: Int) -> Bool {
    var window: [Int] = []  // sorted, last indexDiff values
    for (i, x) in nums.enumerated() {
        let p = lowerBound(window, x - valueDiff)
        if p < window.count && window[p] <= x + valueDiff {
            return true
        }
        window.insert(x, at: lowerBound(window, x))
        if i >= indexDiff {
            let old = nums[i - indexDiff]
            window.remove(at: lowerBound(window, old))
        }
    }
    return false
}

private func lowerBound(_ a: [Int], _ x: Int) -> Int {
    var lo = 0, hi = a.count
    while lo < hi {
        let mid = (lo + hi) / 2
        if a[mid] < x { lo = mid + 1 } else { hi = mid }
    }
    return lo
}
```

<p class="dsa-note">With a balanced tree (Java's TreeSet) every step is O(log k). A Swift array's insert and remove shift elements, so O(k) each.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Buckets of width valueDiff + 1" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> put each value in bucket ⌊x / (valueDiff + 1)⌋. Two values in the same bucket always match; a match can otherwise only be in a neighbouring bucket. Keep only the last indexDiff values.</p>

<ol><li>Same bucket occupied → true.</li><li>Check bucket b − 1 and b + 1 by actual difference.</li><li>Store x; remove the value that left the window.</li></ol>

```swift
func containsNearbyAlmostDuplicate(_ nums: [Int],
        _ indexDiff: Int, _ valueDiff: Int) -> Bool {
    let w = valueDiff + 1
    func bucket(_ x: Int) -> Int {  // floor division
        x >= 0 ? x / w : (x + 1) / w - 1
    }
    var buckets: [Int: Int] = [:]  // bucket id → value
    for (i, x) in nums.enumerated() {
        let b = bucket(x)
        if buckets[b] != nil { return true }
        if let y = buckets[b - 1], x - y <= valueDiff {
            return true
        }
        if let y = buckets[b + 1], y - x <= valueDiff {
            return true
        }
        buckets[b] = x
        if i >= indexDiff {
            buckets[bucket(nums[i - indexDiff])] = nil
        }
    }
    return false
}
```

<p class="dsa-note">Each bucket holds at most one value, or we'd have returned already.</p><p class="dsa-why"><b>Swift trap:</b> <code>/</code> truncates toward zero, so −1 / 4 is 0, the same bucket as 1. The helper floors instead: −1 → bucket −1, keeping each bucket exactly w values wide.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 5, 9, 1, 5, 9]</code>, indexDiff = 2, valueDiff = 3 → w = 4 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>Bucket</th><th>Neighbour check</th><th>Window after</th></tr></thead><tbody><tr><td>0</td><td class=mono>1</td><td class=mono>0</td><td class=mono>—</td><td class=mono>{0: 1}</td></tr><tr><td>1</td><td class=mono>5</td><td class=mono>1</td><td class=mono>b0 = 1: 5 − 1 = 4 &gt; 3</td><td class=mono>{0: 1, 1: 5}</td></tr><tr><td>2</td><td class=mono>9</td><td class=mono>2</td><td class=mono>b1 = 5: 4 &gt; 3</td><td class=mono>{1: 5, 2: 9} (1 leaves)</td></tr><tr><td>3</td><td class=mono>1</td><td class=mono>0</td><td class=mono>b1 = 5: 4 &gt; 3</td><td class=mono>{2: 9, 0: 1} (5 leaves)</td></tr><tr><td>4</td><td class=mono>5</td><td class=mono>1</td><td class=mono>b0: 4, b2: 4</td><td class=mono>{0: 1, 1: 5} (9 leaves)</td></tr><tr class="hit"><td>5</td><td class=mono>9</td><td class=mono>2</td><td class=mono>b1 = 5: 4 &gt; 3</td><td class=mono>→ false ✓</td></tr></tbody></table></div>

<p class="dsa-note">Neighbouring buckets are checked by real difference: 4 is just over the limit every time.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when (* search only in Swift)</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Check next k values</td><td>O(n · k)</td><td>O(1)</td><td>Small indexDiff</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sorted window</td><td>O(n log k)*</td><td>O(k)</td><td>With a balanced tree</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Buckets</td><td>O(n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Values within t" plus "indices within k" → <b>buckets of width t + 1</b> over a sliding window of k.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>valueDiff = 0 (exact duplicates) · negative values (floor, don't truncate) · large differences (64-bit Int is safe) · indexDiff ≥ n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/contains-duplicate/">#217 Contains Duplicate</a> · <a href="/notes/dsa/hashing-and-frequency-counting/contains-duplicate-ii/">#219 Contains Duplicate II</a> · <a href="/notes/dsa/sorting/maximum-gap/">#164 Maximum Gap</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>w = t + 1; bucket = floor(x / w). Same bucket → true; neighbours → check |diff| ≤ t; store; evict nums[i − k]. O(n).</p></div></div>
