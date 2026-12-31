---
{
 "title": "Heaters",
 "lc": 475,
 "difficulty": "Medium",
 "tags": [
  "Nearest neighbour",
  "Lower bound"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search advanced",
 "weight": 22,
 "technique": "Max over houses of distance to nearest heater",
 "description": "Houses and heaters sit on a line. All heaters share one radius. Return the minimum radius so every house is within range of some heater.",
 "problem": [
  "Houses and heaters sit on a line. All heaters share one radius. Return the <b>minimum radius</b> so every house is within range of some heater.",
  "Each house only cares about its nearest heater. The radius must cover the worst-off house, so it's the largest of those nearest distances."
 ],
 "constraints": [
  "1 ≤ houses, heaters ≤ 3 × 10⁴; positions 1…10⁹."
 ],
 "example": "houses = [1, 2, 3], heaters = [2] → 1\nhouses = [1, 2, 3, 4]\nheaters = [1, 4] → 1\nhouses = [1, 5], heaters = [2] → 3",
 "exampleNote": "The answer is max over houses of min distance to a heater.",
 "approachCount": 3,
 "best": {
  "time": "O(h log h + t log t)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Find K Closest Elements",
  "url": "/notes/dsa/binary-search/find-k-closest-elements/"
 },
 "next": {
  "title": "Median of Two Sorted Arrays",
  "url": "/notes/dsa/binary-search/median-of-two-sorted-arrays/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every house against every heater" time="O(h · t)" space="O(1)" >}}
<p><b>Idea.</b> for each house, scan all heaters for the nearest; take the maximum.</p>

<ol><li>nearest = min |house − heater|.</li><li>radius = max of nearest.</li></ol>

```swift
func findRadius(_ houses: [Int], _ heaters: [Int]) -> Int {
    houses.map { h in heaters.map { abs($0 - h) }.min()! }.max()!
}
```

<p class="dsa-note">9 × 10⁸ pairs at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort heaters, binary search each house" time="O((h + t) log t)" space="O(t)" >}}
<p><b>Idea.</b> in sorted heaters, the nearest one to a house is either the first heater ≥ house or the one just before it.</p>

<ol><li>Sort heaters.</li><li>i = lower bound of house.</li><li>nearest = min(heaters[i] − house, house − heaters[i − 1]).</li></ol>

```swift
func findRadius(_ houses: [Int], _ heaters: [Int]) -> Int {
    let hs = heaters.sorted()
    var radius = 0
    for house in houses {
        var lo = 0, hi = hs.count
        while lo < hi {  // first heater >= house
            let mid = lo + (hi - lo) / 2
            if hs[mid] < house { lo = mid + 1 } else { hi = mid }
        }
        let right = lo < hs.count ? hs[lo] - house : Int.max
        let left = lo > 0 ? house - hs[lo - 1] : Int.max
        radius = max(radius, min(left, right))
    }
    return radius
}
```

<p class="dsa-note">Handle i == 0 and i == t.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort both, sweep with one pointer" time="O(h log h + t log t)" space="O(1) extra" >}}
<p><b>Idea.</b> with houses sorted, the nearest heater never moves left. Advance the heater pointer while the next heater is at least as close.</p>

<ol><li>Sort houses and heaters.</li><li>While the next heater is no farther, j += 1.</li><li>radius = max(radius, |heaters[j] − house|).</li></ol>

```swift
func findRadius(_ houses: [Int], _ heaters: [Int]) -> Int {
    let hs = houses.sorted(), ht = heaters.sorted()
    var j = 0, radius = 0
    for house in hs {
        while j + 1 < ht.count
              && abs(ht[j + 1] - house) <= abs(ht[j] - house) {
            j += 1  // the next heater is at least as close
        }
        radius = max(radius, abs(ht[j] - house))
    }
    return radius
}
```

<p class="dsa-note">After sorting, the sweep is linear.</p><p class="dsa-why"><b>Why ≤ when advancing?</b> With equal distances, moving to the right heater is never worse for the houses still to come, which are further right.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">houses = [1, 2, 3, 4], heaters = [1, 4] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>House</th><th>Lower bound i</th><th>Left / right heater</th><th>Nearest</th><th>radius</th></tr></thead><tbody><tr><td>1</td><td>0</td><td>— / 1</td><td>0</td><td>0</td></tr><tr><td>2</td><td>1</td><td>1 / 4</td><td>1</td><td>1</td></tr><tr><td>3</td><td>1</td><td>1 / 4</td><td>1</td><td>1</td></tr><tr class="hit"><td>4</td><td>1</td><td>1 / 4</td><td>0</td><td>1 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Houses 2 and 3 are each 1 away from a heater.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(h · t)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Binary search per house</td><td>O((h + t) log t)</td><td>O(t)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two-pointer sweep</td><td>O(h log h + t log t)</td><td>O(1)</td><td>Both sorted</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Nearest X for each Y" on a line → sort X, <b>lower bound</b> for each Y, check both neighbours.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>House left of every heater · right of every heater · house on a heater · duplicate positions.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/find-k-closest-elements/">#658 Find K Closest Elements</a> · <a href="/notes/dsa/binary-search/search-insert-position/">#35 Search Insert Position</a> · #1300 Sum of Mutated Array Closest to Target</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort heaters; for each house: i = lowerBound; nearest = min(right, left); radius = max(nearest).</p></div></div>
