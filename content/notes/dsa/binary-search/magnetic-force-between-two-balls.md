---
{
 "title": "Magnetic Force Between Two Balls",
 "lc": 1552,
 "difficulty": "Medium",
 "tags": [
  "Maximise the minimum",
  "Greedy placement"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search on answer",
 "weight": 16,
 "technique": "Largest gap that still fits m balls",
 "description": "Place m balls in baskets at the given positions to maximise the minimum distance between any two balls.",
 "problem": [
  "Place <b>m</b> balls in baskets at the given positions to <b>maximise the minimum distance</b> between any two balls.",
  "Like seating people at a long bench as far apart as possible: pick a minimum gap, seat greedily from the left, and check whether everyone fits. Larger gaps fit fewer people."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; positions distinct, up to 10⁹; 2 ≤ m ≤ n."
 ],
 "example": "position = [1, 2, 3, 4, 7], m = 3 → 3\n  (balls at 1, 4, 7)\nposition = [5, 4, 3, 2, 1, 1000000000]\nm = 2 → 999999999",
 "exampleNote": "Sort the positions first.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n + n log span)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Minimum Number of Days to Make m Bouquets",
  "url": "/notes/dsa/binary-search/minimum-number-of-days-to-make-m-bouquets/"
 },
 "next": {
  "title": "Split Array Largest Sum",
  "url": "/notes/dsa/binary-search/split-array-largest-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every distance" time="O(n · span)" space="O(1)" >}}
<p><b>Idea.</b> test distances from 1 upward; the last one that fits is the answer.</p>

<ol><li>Sort.</li><li>For d = 1…: canPlace(d)? keep going; else stop.</li></ol>

```swift
func maxDistance(_ position: [Int], _ m: Int) -> Int {
    let pos = position.sorted()
    var d = 1
    while canPlace(pos, d + 1, m) { d += 1 }
    return d
}

private func canPlace(_ pos: [Int], _ gap: Int, _ m: Int) -> Bool {
    var count = 1, last = pos[0]
    for p in pos.dropFirst() where p - last >= gap {
        count += 1; last = p
    }
    return count >= m
}
```

<p class="dsa-note">Span up to 10⁹.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search the largest gap" time="O(n log n + n log span)" space="O(1)" >}}
<p><b>Idea.</b> "gap d fits" is true…true, false…false. Binary search for the <b>last</b> true; round mid up so the range always shrinks.</p>

<ol><li>Sort; lo = 1, hi = span / (m − 1).</li><li>canPlace(mid) → lo = mid; else hi = mid − 1.</li><li>mid = lo + (hi − lo + 1) / 2.</li></ol>

```swift
func maxDistance(_ position: [Int], _ m: Int) -> Int {
    let pos = position.sorted()
    var lo = 1, hi = (pos.last! - pos[0]) / (m - 1)
    while lo < hi {
        let mid = lo + (hi - lo + 1) / 2  // round up
        if canPlace(pos, mid, m) { lo = mid } else { hi = mid - 1 }
    }
    return lo
}

// greedy: place each ball at the first basket far enough
private func canPlace(_ pos: [Int], _ gap: Int, _ m: Int) -> Bool {
    var count = 1, last = pos[0]
    for p in pos.dropFirst() where p - last >= gap {
        count += 1; last = p
    }
    return count >= m
}
```

<p class="dsa-note">"Maximise the minimum" = last true.</p><p class="dsa-why"><b>Why round mid up?</b> With lo = mid on success, rounding down would leave lo == mid when hi = lo + 1, and the loop would never end.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">sorted positions <code>[1, 2, 3, 4, 7]</code>, m = 3 · approach 2 (lo = 1, hi = 6 / 2 = 3)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>Placement</th><th>Fits?</th></tr></thead><tbody><tr><td>1</td><td>3</td><td>2</td><td>1, 3, 7</td><td>yes → lo = 2</td></tr><tr class="hit"><td>2</td><td>3</td><td>3</td><td>1, 4, 7</td><td>yes → lo = 3 → 3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">hi starts at span / (m − 1): m balls can't all be further apart than that.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Try every distance</td><td>O(n · span)</td><td>O(1)</td><td>Small span</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Search the gap</td><td>O(n log n + n log span)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"<b>Maximise the minimum</b>" (or minimise the maximum) → binary search the answer with a greedy check.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>m = 2 → span · m = n → smallest neighbour gap · unsorted input.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#2517 Maximum Tastiness of Candy Basket · <a href="/notes/dsa/binary-search/capacity-to-ship-packages-within-d-days/">#1011 Capacity To Ship Packages Within D Days</a> · <a href="/notes/dsa/binary-search/split-array-largest-sum/">#410 Split Array Largest Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; lo = 1, hi = span / (m − 1); mid rounded up; canPlace ? lo = mid : hi = mid − 1.</p></div></div>
