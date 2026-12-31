---
{
 "title": "Set Intersection Size At Least Two",
 "lc": 757,
 "difficulty": "Hard",
 "tags": [
  "Greedy",
  "Sorting",
  "Intervals"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Hard greedy",
 "weight": 16,
 "technique": "Sort by end, add the two largest points when needed",
 "description": "Find the smallest set of integers that contains at least two points from every interval [start, end].",
 "problem": [
  "Find the smallest set of integers that contains at least two points from every interval <code>[start, end]</code>.",
  "Handle intervals by end. Points chosen near an interval's end are the most useful for later intervals, which end later. So when an interval needs points, add the largest ones possible: end, then end − 1."
 ],
 "constraints": [
  "1 ≤ intervals.length ≤ 3000; 0 ≤ start &lt; end ≤ 10⁸."
 ],
 "example": "[[1,3], [3,7], [8,9]] → 5\n[[1,3], [1,4], [2,5], [3,5]] → 3",
 "exampleNote": "Second: {2, 3, 4} hits every interval twice.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Minimum Number of Refueling Stops",
  "url": "/notes/dsa/greedy/minimum-number-of-refueling-stops/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Simple" hue="blue" title="Keep the chosen points, fill from the end" time="O(n · |S|)" space="O(|S|)" >}}
<p><b>Idea.</b> sort by end (equal ends: larger start first). For each interval, count chosen points inside; while fewer than two, add the largest free points.</p>

<ol><li>Sort.</li><li>have = chosen points in [start, end].</li><li>Add end, end − 1, … (skipping chosen ones) until have = 2.</li></ol>

```swift
func intersectionSizeTwo(_ intervals: [[Int]]) -> Int {
    let sorted = intervals.sorted {
        $0[1] != $1[1] ? $0[1] < $1[1] : $0[0] > $1[0]
    }
    var chosen: [Int] = []
    for iv in sorted {
        var have = chosen.filter { $0 >= iv[0] && $0 <= iv[1] }.count
        var p = iv[1]
        while have < 2 {                // largest free points
            if !chosen.contains(p) { chosen.append(p); have += 1 }
            p -= 1
        }
    }
    return chosen.count
}
```

<p class="dsa-note">Counting inside the set is linear per interval.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Track only the two largest points" time="O(n log n)" space="O(1)" >}}
<p><b>Idea.</b> with that sort order, only the two largest chosen points (a &lt; b) can fall inside a later interval's start. Three cases: both inside, only b inside, none.</p>

<ol><li>Sort by end ascending, start descending.</li><li>start &gt; b: add end − 1 and end (+2).</li><li>start &gt; a: add end (+1), a = b, b = end. Otherwise both already inside.</li></ol>

```swift
func intersectionSizeTwo(_ intervals: [[Int]]) -> Int {
    let sorted = intervals.sorted {
        $0[1] != $1[1] ? $0[1] < $1[1] : $0[0] > $1[0]
    }
    var a = -1, b = -1, count = 0   // two largest chosen, a < b
    for iv in sorted {
        let (s, e) = (iv[0], iv[1])
        if s > b {                      // neither inside
            count += 2; a = e - 1; b = e
        } else if s > a {               // only b inside
            count += 1; a = b; b = e
        }
    }
    return count
}
```

<p class="dsa-note">Larger starts first on equal ends puts the tighter interval first.</p><p class="dsa-why"><b>Why are a and b enough?</b> Every chosen point is ≤ b ≤ current end, and the largest ones are the most likely to be ≥ start. If b and a aren't inside, no smaller point is.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1,3], [1,4], [2,5], [3,5]] → sorted [1,3] [1,4] [3,5] [2,5] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Interval</th><th>a, b before</th><th>Case</th><th>count / a, b</th></tr></thead><tbody><tr><td>[1,3]</td><td class=mono>−1, −1</td><td class=mono>none inside</td><td class=mono>2 / 2, 3</td></tr><tr><td>[1,4]</td><td class=mono>2, 3</td><td class=mono>both inside</td><td class=mono>2 / 2, 3</td></tr><tr><td>[3,5]</td><td class=mono>2, 3</td><td class=mono>only b</td><td class=mono>3 / 3, 5</td></tr><tr class="hit"><td>[2,5]</td><td class=mono>3, 5</td><td class=mono>both inside</td><td class=mono>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Explicit set</td><td>O(n·|S|)</td><td>O(|S|)</td><td>To see the greedy</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two largest points</td><td>O(n log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Cover every interval with <b>at least k points</b>, fewest points → sort by end, add points as far right as possible.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal ends: tighter (larger start) first · disjoint intervals need 2 each · nested intervals share points.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/minimum-number-of-arrows-to-burst-balloons/">#452 Minimum Number of Arrows to Burst Balloons</a> · <a href="/notes/dsa/intervals/non-overlapping-intervals/">#435 Non-overlapping Intervals</a> · #2589 Minimum Time to Complete All Tasks</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort (end ↑, start ↓); s &gt; b → +2 (e − 1, e); s &gt; a → +1 (a = b, b = e).</p></div></div>
