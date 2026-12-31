---
{
 "title": "Koko Eating Bananas",
 "lc": 875,
 "difficulty": "Medium",
 "tags": [
  "Search the answer",
  "Monotone check"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search on answer",
 "weight": 13,
 "technique": "Smallest speed that fits in h hours",
 "description": "Koko eats from one pile per hour at speed k bananas/hour (a pile smaller than k takes a full hour). Find the minimum integer k that finishes all piles with",
 "problem": [
  "Koko eats from one pile per hour at speed k bananas/hour (a pile smaller than k takes a full hour). Find the minimum integer k that finishes all piles within <b>h</b> hours.",
  "Instead of searching an array, search the answer: try a speed, check whether it's fast enough, and halve the range of possible speeds."
 ],
 "constraints": [
  "1 ≤ piles.count ≤ h ≤ 10⁹; 1 ≤ piles[i] ≤ 10⁹."
 ],
 "example": "piles = [3, 6, 7, 11], h = 8 → 4\npiles = [30, 11, 23, 4, 20], h = 5\n→ 30",
 "exampleNote": "Hours at speed k = Σ ⌈pile / k⌉, which only falls as k grows.",
 "approachCount": 2,
 "best": {
  "time": "O(n log max)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find in Mountain Array",
  "url": "/notes/dsa/binary-search/find-in-mountain-array/"
 },
 "next": {
  "title": "Capacity To Ship Packages Within D Days",
  "url": "/notes/dsa/binary-search/capacity-to-ship-packages-within-d-days/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try speeds 1, 2, 3, …" time="O(max · n)" space="O(1)" >}}
<p><b>Idea.</b> the first speed whose total hours fits in h is the answer.</p>

<ol><li>k = 1; while hours(k) &gt; h: k += 1.</li></ol>

```swift
func minEatingSpeed(_ piles: [Int], _ h: Int) -> Int {
    var k = 1
    while hours(piles, k) > h { k += 1 }
    return k
}

// total hours at speed k: sum of ceil(pile / k)
private func hours(_ piles: [Int], _ k: Int) -> Int {
    piles.reduce(0) { $0 + ($1 + k - 1) / k }
}
```

<p class="dsa-note">Up to 10⁹ speeds.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search on the speed" time="O(n log max)" space="O(1)" >}}
<p><b>Idea.</b> "speed k is enough" is false…false, true…true as k grows. Binary search for the first true in 1…max(piles).</p>

<ol><li>lo = 1, hi = max(piles) (always enough).</li><li>hours(mid) ≤ h → hi = mid; else lo = mid + 1.</li><li>Return lo.</li></ol>

```swift
func minEatingSpeed(_ piles: [Int], _ h: Int) -> Int {
    var lo = 1, hi = piles.max()!
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if hours(piles, mid) <= h { hi = mid } else { lo = mid + 1 }
    }
    return lo
}

private func hours(_ piles: [Int], _ k: Int) -> Int {
    piles.reduce(0) { $0 + ($1 + k - 1) / k }  // ceil
}
```

<p class="dsa-note">About 30 checks of O(n) each.</p><p class="dsa-why"><b>Integer ceiling:</b> ⌈p / k⌉ = (p + k − 1) / k for positive integers, avoiding floating point. Totals can reach 10¹⁴, fine for a 64-bit Int.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">piles = <code>[3, 6, 7, 11]</code>, h = 8 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>Hours</th><th>Action</th></tr></thead><tbody><tr><td>1</td><td>11</td><td>6</td><td>1+1+2+2 = 6</td><td>≤ 8 → hi = 6</td></tr><tr><td>1</td><td>6</td><td>3</td><td>1+2+3+4 = 10</td><td>&gt; 8 → lo = 4</td></tr><tr><td>4</td><td>6</td><td>5</td><td>1+2+2+3 = 8</td><td>hi = 5</td></tr><tr class="hit"><td>4</td><td>5</td><td>4</td><td>1+2+2+3 = 8</td><td>hi = 4 → 4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Speed 3 needs 10 hours; speed 4 is the smallest that fits.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Try every speed</td><td>O(max · n)</td><td>O(1)</td><td>Small values</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Search the speed</td><td>O(n log max)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"<b>Minimum</b> value such that a check passes", and the check is monotone → binary search on the answer.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>h == piles.count → max pile · one pile · huge piles (use integer ceiling).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/capacity-to-ship-packages-within-d-days/">#1011 Capacity To Ship Packages Within D Days</a> · <a href="/notes/dsa/binary-search/minimum-number-of-days-to-make-m-bouquets/">#1482 Minimum Number of Days to Make m Bouquets</a> · <a href="/notes/dsa/binary-search/split-array-largest-sum/">#410 Split Array Largest Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = 1, hi = max; hours(mid) ≤ h ? hi = mid : lo = mid + 1. hours = Σ (p + k − 1) / k.</p></div></div>
