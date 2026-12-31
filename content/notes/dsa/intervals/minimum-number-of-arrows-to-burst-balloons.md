---
{
 "title": "Minimum Number of Arrows to Burst Balloons",
 "lc": 452,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Sort by end"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Greedy selection",
 "weight": 8,
 "technique": "Shoot at the end of the earliest-ending balloon",
 "description": "Each balloon spans [xstart, xend] on the x-axis. A vertical arrow at x bursts every balloon with xstart ≤ x ≤ xend. Return the fewest arrows that burst the",
 "problem": [
  "Each balloon spans [xstart, xend] on the x-axis. A vertical arrow at x bursts every balloon with xstart ≤ x ≤ xend. Return the fewest arrows that burst them all.",
  "The balloon that ends first must be hit by some arrow at or before its end. Shooting exactly at that end bursts it and as many others as possible. Repeat for the first balloon still intact."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; coordinates span the full 32-bit range.",
  "Touching balloons share an arrow (closed intervals)."
 ],
 "example": "[[10,16],[2,8],[1,6],[7,12]] → 2\n[[1,2],[3,4],[5,6],[7,8]] → 4\n[[1,2],[2,3],[3,4],[4,5]] → 2",
 "exampleNote": "First: arrows at 6 and 12.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Non-overlapping Intervals",
  "url": "/notes/dsa/intervals/non-overlapping-intervals/"
 },
 "next": {
  "title": "Maximum Number of Events That Can Be Attended",
  "url": "/notes/dsa/intervals/maximum-number-of-events-that-can-be-attended/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort by start, shrink the shared window" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> an arrow can hit a group as long as their common overlap is non-empty. Track that overlap's right edge; a balloon starting beyond it needs a new arrow.</p>

<ol><li>Sort by start; arrows = 1; end = first end.</li><li>start &gt; end → arrows += 1; end = its end.</li><li>Else end = min(end, its end).</li></ol>

```swift
func findMinArrowShots(_ points: [[Int]]) -> Int {
    let s = points.sorted { $0[0] < $1[0] }
    var arrows = 1, end = s[0][1]
    for p in s.dropFirst() {
        if p[0] > end {  // outside the shared window
            arrows += 1; end = p[1]
        } else {
            end = min(end, p[1])
        }
    }
    return arrows
}
```

<p class="dsa-note">Works, but you have to remember to shrink with min.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort by end, shoot at each end" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> walk by increasing end. If a balloon starts after the last arrow, shoot a new arrow at its end.</p>

<ol><li>Sort by end.</li><li>start &gt; arrow → arrows += 1; arrow = end.</li><li>Else it's already burst.</li></ol>

```swift
func findMinArrowShots(_ points: [[Int]]) -> Int {
    var arrows = 0, arrow = Int.min
    for p in points.sorted(by: { $0[1] < $1[1] })
    where arrows == 0 || p[0] > arrow {
        arrows += 1
        arrow = p[1]  // shoot at this balloon's end
    }
    return arrows
}
```

<p class="dsa-note">Strict &gt; because touching counts as a hit.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[10, 16], [2, 8], [1, 6], [7, 12]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>By end</th><th>Last arrow</th><th>New arrow?</th><th>arrows</th></tr></thead><tbody><tr><td>[1, 6]</td><td>none</td><td>yes, at 6</td><td>1</td></tr><tr><td>[2, 8]</td><td>6</td><td>no (2 ≤ 6)</td><td>1</td></tr><tr><td>[7, 12]</td><td>6</td><td>yes, at 12</td><td>2</td></tr><tr class="hit"><td>[10, 16]</td><td>12</td><td>no</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort by start</td><td>O(n log n)</td><td>O(n)</td><td>Shrinking window</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort by end</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fewest points that stab every interval → <b>sort by end</b>, stab at the end of the first unstabbed one.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Touching balloons share an arrow · Int32 extremes (Swift Int is safe) · one balloon.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/non-overlapping-intervals/">#435 Non-overlapping Intervals</a> · <a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a> · <a href="/notes/dsa/greedy/set-intersection-size-at-least-two/">#757 Set Intersection Size At Least Two</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by end; start &gt; arrow → new arrow at end.</p></div></div>
