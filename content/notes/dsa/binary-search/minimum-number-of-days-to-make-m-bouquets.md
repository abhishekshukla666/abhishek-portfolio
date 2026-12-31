---
{
 "title": "Minimum Number of Days to Make m Bouquets",
 "lc": 1482,
 "difficulty": "Medium",
 "tags": [
  "Search the answer",
  "Adjacent runs"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search on answer",
 "weight": 15,
 "technique": "Smallest day with m runs of k",
 "description": "Flower i blooms on bloomDay[i]. A bouquet needs k adjacent bloomed flowers. Return the minimum day by which you can make m bouquets, or −1 if impossible.",
 "problem": [
  "Flower i blooms on bloomDay[i]. A bouquet needs <b>k adjacent</b> bloomed flowers. Return the minimum day by which you can make <b>m</b> bouquets, or −1 if impossible.",
  "Waiting longer only makes more flowers bloom, so \"enough bouquets by day d\" is monotone: binary search the day."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 1 ≤ bloomDay[i] ≤ 10⁹; 1 ≤ m ≤ 10⁶; 1 ≤ k ≤ n."
 ],
 "example": "bloomDay = [1, 10, 3, 10, 2]\nm = 3, k = 1 → 3\nm = 3, k = 2 → -1\n\n[7,7,7,7,12,7,7], m = 2, k = 3 → 12",
 "exampleNote": "m · k &gt; n → −1 at once.",
 "approachCount": 2,
 "best": {
  "time": "O(n log max)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Capacity To Ship Packages Within D Days",
  "url": "/notes/dsa/binary-search/capacity-to-ship-packages-within-d-days/"
 },
 "next": {
  "title": "Magnetic Force Between Two Balls",
  "url": "/notes/dsa/binary-search/magnetic-force-between-two-balls/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try each bloom day in order" time="O(n · d)" space="O(d)" >}}
<p><b>Idea.</b> the answer is one of the bloom days. Try them from smallest to largest.</p>

<ol><li>m · k &gt; n → −1.</li><li>Sorted distinct days; first with bouquets(day) ≥ m.</li></ol>

```swift
func minDays(_ bloomDay: [Int], _ m: Int, _ k: Int) -> Int {
    guard m * k <= bloomDay.count else { return -1 }
    for day in Set(bloomDay).sorted()
    where bouquets(bloomDay, day, k) >= m {
        return day
    }
    return -1
}

private func bouquets(_ bloom: [Int], _ day: Int,
                      _ k: Int) -> Int {
    var made = 0, run = 0
    for d in bloom {
        run = d <= day ? run + 1 : 0
        if run == k { made += 1; run = 0 }
    }
    return made
}
```

<p class="dsa-note">Up to n distinct days, each check O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search on the day" time="O(n log max)" space="O(1)" >}}
<p><b>Idea.</b> search days in [min, max] for the first day with at least m bouquets. The check counts runs of k bloomed flowers.</p>

<ol><li>m · k &gt; n → −1.</li><li>bouquets(mid) ≥ m → hi = mid; else lo = mid + 1.</li></ol>

```swift
func minDays(_ bloomDay: [Int], _ m: Int, _ k: Int) -> Int {
    guard m * k <= bloomDay.count else { return -1 }
    var lo = bloomDay.min()!, hi = bloomDay.max()!
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if bouquets(bloomDay, mid, k) >= m { hi = mid }
        else { lo = mid + 1 }
    }
    return lo
}

private func bouquets(_ bloom: [Int], _ day: Int,
                      _ k: Int) -> Int {
    var made = 0, run = 0  // run = adjacent bloomed flowers
    for d in bloom {
        run = d <= day ? run + 1 : 0
        if run == k { made += 1; run = 0 }
    }
    return made
}
```

<p class="dsa-note">Same check, about 30 times.</p><p class="dsa-why"><b>Overflow:</b> m · k can reach 10¹¹, which overflows a 32-bit int but not Swift's 64-bit Int. Check feasibility before searching.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">bloomDay = <code>[1, 10, 3, 10, 2]</code>, m = 3, k = 1 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>Bouquets</th><th>Action</th></tr></thead><tbody><tr><td>1</td><td>10</td><td>5</td><td>3 (days 1, 3, 2)</td><td>hi = 5</td></tr><tr><td>1</td><td>5</td><td>3</td><td>3</td><td>hi = 3</td></tr><tr class="hit"><td>1</td><td>3</td><td>2</td><td>2</td><td>lo = 3 → 3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">By day 3, flowers 0, 2 and 4 have bloomed.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Each bloom day</td><td>O(n · d)</td><td>O(d)</td><td>Few distinct days</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Search the day</td><td>O(n log max)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Earliest time when enough X exist" and X only grows with time → binary search on time.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>m · k &gt; n → −1 · k = 1 · a late flower breaking a run.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/koko-eating-bananas/">#875 Koko Eating Bananas</a> · <a href="/notes/dsa/binary-search/capacity-to-ship-packages-within-d-days/">#1011 Capacity To Ship Packages Within D Days</a> · #2226 Maximum Candies Allocated to K Children</p></div><div class="tk hue-green"><span class="num">In one line</span><p>If m·k > n → −1. Search day in [min, max]: bouquets(day) ≥ m ? hi = mid : lo = mid + 1.</p></div></div>
