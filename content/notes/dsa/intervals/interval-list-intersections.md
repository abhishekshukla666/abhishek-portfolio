---
{
 "title": "Interval List Intersections",
 "lc": 986,
 "difficulty": "Medium",
 "tags": [
  "Two pointers"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Merge and intersect",
 "weight": 6,
 "technique": "Intersect the two current intervals; advance the one that ends first",
 "description": "Two lists of closed intervals, each sorted and pairwise disjoint. Return their intersection.",
 "problem": [
  "Two lists of closed intervals, each sorted and pairwise disjoint. Return their intersection.",
  "The overlap of [a, b] and [c, d] is [max(a, c), min(b, d)] when that is non-empty. After comparing the two current intervals, the one that ends first can't meet anything else in the other list, so move past it."
 ],
 "constraints": [
  "0 ≤ lengths ≤ 1000; closed intervals, so [5, 5] counts."
 ],
 "example": "A = [[0,2],[5,10],[13,23],[24,25]]\nB = [[1,5],[8,12],[15,24],[25,26]]\n→ [[1,2],[5,5],[8,10],\n   [15,23],[24,24],[25,25]]",
 "exampleNote": "[5, 10] and [1, 5] share the single point 5.",
 "approachCount": 2,
 "best": {
  "time": "O(m + n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Remove Covered Intervals",
  "url": "/notes/dsa/intervals/remove-covered-intervals/"
 },
 "next": {
  "title": "Non-overlapping Intervals",
  "url": "/notes/dsa/intervals/non-overlapping-intervals/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every pair" time="O(m · n)" space="O(1) extra" >}}
<p><b>Idea.</b> intersect every A interval with every B interval; keep the non-empty ones.</p>

<ol><li>lo = max starts; hi = min ends.</li><li>lo ≤ hi → append [lo, hi].</li></ol>

```swift
func intervalIntersection(_ a: [[Int]],
                          _ b: [[Int]]) -> [[Int]] {
    var out: [[Int]] = []
    for x in a {
        for y in b {
            let lo = max(x[0], y[0]), hi = min(x[1], y[1])
            if lo <= hi { out.append([lo, hi]) }
        }
    }
    return out
}
```

<p class="dsa-note">Output comes out sorted because both lists are sorted and disjoint.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two pointers" time="O(m + n)" space="O(1) extra" >}}
<p><b>Idea.</b> compare a[i] and b[j]; record their overlap if any; advance whichever ends first.</p>

<ol><li>lo = max starts, hi = min ends; lo ≤ hi → append.</li><li>a[i] ends first → i += 1; else j += 1.</li></ol>

```swift
func intervalIntersection(_ a: [[Int]],
                          _ b: [[Int]]) -> [[Int]] {
    var out: [[Int]] = [], i = 0, j = 0
    while i < a.count && j < b.count {
        let lo = max(a[i][0], b[j][0]), hi = min(a[i][1], b[j][1])
        if lo <= hi { out.append([lo, hi]) }
        if a[i][1] < b[j][1] { i += 1 } else { j += 1 }  // ends first
    }
    return out
}
```

<p class="dsa-note">Each step finishes with one interval for good.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>a[i]</th><th>b[j]</th><th>Overlap</th><th>Advance</th></tr></thead><tbody><tr><td>[0, 2]</td><td>[1, 5]</td><td>[1, 2]</td><td>i</td></tr><tr><td>[5, 10]</td><td>[1, 5]</td><td>[5, 5]</td><td>j</td></tr><tr><td>[5, 10]</td><td>[8, 12]</td><td>[8, 10]</td><td>i</td></tr><tr><td>[13, 23]</td><td>[8, 12]</td><td>none</td><td>j</td></tr><tr><td>[13, 23]</td><td>[15, 24]</td><td>[15, 23]</td><td>i</td></tr><tr><td>[24, 25]</td><td>[15, 24]</td><td>[24, 24]</td><td>j</td></tr><tr class="hit"><td>[24, 25]</td><td>[25, 26]</td><td>[25, 25] ✓</td><td>i → done</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(m · n)</td><td>O(1)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers</td><td>O(m + n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Two sorted interval lists → <b>two pointers</b>, overlap = [max starts, min ends], advance the earlier end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Either list empty · single-point overlaps · one interval spanning many.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a> · <a href="/notes/dsa/intervals/meeting-scheduler/">#1229 Meeting Scheduler</a> · <a href="/notes/dsa/intervals/employee-free-time/">#759 Employee Free Time</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = max starts, hi = min ends; lo ≤ hi → add; advance the one that ends first.</p></div></div>
