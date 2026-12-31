---
{
 "title": "Find in Mountain Array",
 "lc": 1095,
 "difficulty": "Hard",
 "tags": [
  "Interactive",
  "Three searches"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Modified binary search",
 "weight": 12,
 "technique": "Peak, then left, then right",
 "description": "A mountain array strictly rises to a peak, then strictly falls. Through the API MountainArray.get(i) / length(), return the smallest index of target, or −1",
 "problem": [
  "A mountain array strictly rises to a peak, then strictly falls. Through the API <code>MountainArray.get(i)</code> / <code>length()</code>, return the <b>smallest</b> index of target, or −1. At most 100 get calls.",
  "Like looking for an altitude on a single-peak trail: find the summit first, then search the ascent (which is sorted up) before the descent (sorted down)."
 ],
 "constraints": [
  "3 ≤ length ≤ 10⁴.",
  "More than 100 calls to get is a wrong answer."
 ],
 "example": "[1, 2, 3, 4, 5, 3, 1], 3 → 2\n[0, 1, 2, 4, 2, 1], 3     → -1",
 "exampleNote": "3 appears at 2 and 5; return the smaller index.",
 "approachCount": 2,
 "best": {
  "time": "O(log n) calls",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find Peak Element",
  "url": "/notes/dsa/binary-search/find-peak-element/"
 },
 "next": {
  "title": "Koko Eating Bananas",
  "url": "/notes/dsa/binary-search/koko-eating-bananas/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan with get" time="O(n) calls" space="O(1)" >}}
<p><b>Idea.</b> call get(i) left to right.</p>

<ol><li>First i with get(i) == target.</li></ol>

```swift
func findInMountainArray(_ target: Int,
                         _ mountainArr: MountainArray) -> Int {
    for i in 0..<mountainArr.length()
    where mountainArr.get(i) == target {
        return i
    }
    return -1
}
```

<p class="dsa-note">Fails the 100-call limit for long arrays.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Find the peak, then two binary searches" time="O(log n) calls" space="O(1)" >}}
<p><b>Idea.</b> 1) slope search for the peak (Find Peak Element). 2) ascending binary search on 0…peak; found → done (it's the smaller index). 3) else descending binary search on peak + 1…n − 1, with the comparisons flipped.</p>

<ol><li>Peak: get(mid) &lt; get(mid + 1) → lo = mid + 1, else hi = mid.</li><li>Search left side (ascending).</li><li>Search right side (descending).</li></ol>

```swift
func findInMountainArray(_ target: Int,
                         _ mountainArr: MountainArray) -> Int {
    let n = mountainArr.length()
    var lo = 0, hi = n - 1
    while lo < hi {  // 1) peak
        let mid = lo + (hi - lo) / 2
        if mountainArr.get(mid) < mountainArr.get(mid + 1) {
            lo = mid + 1
        } else { hi = mid }
    }
    let peak = lo
    func find(_ lo: Int, _ hi: Int, ascending: Bool) -> Int {
        var lo = lo, hi = hi
        while lo <= hi {
            let mid = lo + (hi - lo) / 2
            let v = mountainArr.get(mid)
            if v == target { return mid }
            if (v < target) == ascending { lo = mid + 1 }
            else { hi = mid - 1 }
        }
        return -1
    }
    let left = find(0, peak, ascending: true)  // 2) smaller index first
    return left != -1 ? left : find(peak + 1, n - 1, ascending: false)
}
```

<p class="dsa-note">About 3 · 14 ≈ 42 calls for n = 10⁴.</p><p class="dsa-why"><b>One helper for both directions:</b> on the descending side, "value &lt; target" means target is to the left. <code>(v &lt; target) == ascending</code> flips the rule in one expression.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 2, 3, 4, 5, 3, 1], target = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Phase</th><th>Range</th><th>Result</th></tr></thead><tbody><tr><td>Peak search</td><td>0…6</td><td>peak = 4 (value 5)</td></tr><tr class="hit"><td>Ascending search</td><td>0…4</td><td>mid 2 → 3 = target ✓</td></tr><tr><td>Descending search</td><td>—</td><td>skipped</td></tr></tbody></table></div>

<p class="dsa-note">Searching the ascent first guarantees the smaller index.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan with get</td><td>O(n) calls</td><td>O(1)</td><td>Breaks the limit</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Peak + two searches</td><td>O(log n) calls</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Bitonic (up then down) data → <b>find the turning point</b>, then binary search each monotone side.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Target is the peak · target only on the descent · target missing · prefer the smaller index.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/find-peak-element/">#162 Find Peak Element</a> · #852 Peak Index in a Mountain Array · <a href="/notes/dsa/binary-search/search-in-rotated-sorted-array/">#33 Search in Rotated Sorted Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Peak by slope search; ascending search on 0…peak; if not found, descending search on peak + 1…n − 1.</p></div></div>
