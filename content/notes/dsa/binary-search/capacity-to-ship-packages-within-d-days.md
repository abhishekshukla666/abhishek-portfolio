---
{
 "title": "Capacity To Ship Packages Within D Days",
 "lc": 1011,
 "difficulty": "Medium",
 "tags": [
  "Search the answer",
  "Greedy check"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search on answer",
 "weight": 14,
 "technique": "Smallest capacity that fits in D days",
 "description": "Packages must ship in order; each day the ship carries a prefix of what's left without exceeding its capacity. Find the smallest capacity that ships everyt",
 "problem": [
  "Packages must ship <b>in order</b>; each day the ship carries a prefix of what's left without exceeding its capacity. Find the smallest capacity that ships everything within <b>days</b> days.",
  "Like packing boxes onto a truck in queue order: a bigger truck needs fewer trips. Find the smallest truck that needs at most D trips."
 ],
 "constraints": [
  "1 ≤ days ≤ n ≤ 5 × 10⁴; 1 ≤ weights[i] ≤ 500."
 ],
 "example": "weights = [1, 2, …, 10], days = 5 → 15\nweights = [3, 2, 2, 4, 1, 4], days = 3\n→ 6",
 "exampleNote": "Capacity 15: [1–5], [6, 7], [8], [9], [10].",
 "approachCount": 2,
 "best": {
  "time": "O(n log sum)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Koko Eating Bananas",
  "url": "/notes/dsa/binary-search/koko-eating-bananas/"
 },
 "next": {
  "title": "Minimum Number of Days to Make m Bouquets",
  "url": "/notes/dsa/binary-search/minimum-number-of-days-to-make-m-bouquets/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try capacities upward" time="O(n · sum)" space="O(1)" >}}
<p><b>Idea.</b> start at the heaviest package (anything smaller can't ship it) and increase until the day count fits.</p>

<ol><li>cap = max; while daysNeeded(cap) &gt; days: cap += 1.</li></ol>

```swift
func shipWithinDays(_ weights: [Int], _ days: Int) -> Int {
    var cap = weights.max()!
    while daysNeeded(weights, cap) > days { cap += 1 }
    return cap
}

// greedy: fill each day until the next package won't fit
private func daysNeeded(_ weights: [Int], _ cap: Int) -> Int {
    var d = 1, load = 0
    for w in weights {
        if load + w > cap { d += 1; load = 0 }
        load += w
    }
    return d
}
```

<p class="dsa-note">Up to 2.5 × 10⁷ capacities.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search on the capacity" time="O(n log sum)" space="O(1)" >}}
<p><b>Idea.</b> more capacity never needs more days, so binary search capacities in [max weight, total weight] for the first that fits.</p>

<ol><li>lo = max(weights), hi = sum(weights).</li><li>daysNeeded(mid) ≤ days → hi = mid; else lo = mid + 1.</li></ol>

```swift
func shipWithinDays(_ weights: [Int], _ days: Int) -> Int {
    var lo = weights.max()!, hi = weights.reduce(0, +)
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if daysNeeded(weights, mid) <= days { hi = mid }
        else { lo = mid + 1 }
    }
    return lo
}

private func daysNeeded(_ weights: [Int], _ cap: Int) -> Int {
    var d = 1, load = 0
    for w in weights {
        if load + w > cap { d += 1; load = 0 }  // start a new day
        load += w
    }
    return d
}
```

<p class="dsa-note">The greedy day count is the check.</p><p class="dsa-why"><b>Why is greedy filling right for the check?</b> Putting a package on today's ship when it fits can never force more days later, so the greedy count is the minimum for that capacity.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">weights = 1…10, days = 5 · approach 2 (lo = 10, hi = 55)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>Days needed</th><th>Action</th></tr></thead><tbody><tr><td>10</td><td>55</td><td>32</td><td>2</td><td>hi = 32</td></tr><tr><td>10</td><td>32</td><td>21</td><td>3</td><td>hi = 21</td></tr><tr><td>10</td><td>21</td><td>15</td><td>5</td><td>hi = 15</td></tr><tr><td>10</td><td>15</td><td>12</td><td>6</td><td>lo = 13</td></tr><tr class="hit"><td>13</td><td>15</td><td>14</td><td>6</td><td>lo = 15 → 15 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Capacity 14 needs 6 days; 15 is the first that fits.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Try capacities</td><td>O(n · sum)</td><td>O(1)</td><td>Tiny input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Search capacity</td><td>O(n log sum)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Split a sequence <b>in order</b> into ≤ D groups, minimise the largest group → binary search the limit, greedy check.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>days = 1 → total · days = n → max weight · one heavy package.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/split-array-largest-sum/">#410 Split Array Largest Sum</a> · <a href="/notes/dsa/binary-search/koko-eating-bananas/">#875 Koko Eating Bananas</a> · <a href="/notes/dsa/binary-search/minimum-number-of-days-to-make-m-bouquets/">#1482 Minimum Number of Days to Make m Bouquets</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = max, hi = sum; daysNeeded(mid) ≤ days ? hi = mid : lo = mid + 1. Greedy fill for daysNeeded.</p></div></div>
