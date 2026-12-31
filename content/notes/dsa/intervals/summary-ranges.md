---
{
 "title": "Summary Ranges",
 "lc": 228,
 "difficulty": "Easy",
 "tags": [
  "Runs",
  "Two pointers"
 ],
 "chapter": "Intervals",
 "chapterNum": "20",
 "chapterSlug": "intervals",
 "hue": "green",
 "subtopic": "Interval basics",
 "weight": 1,
 "technique": "A run ends where the next number isn't +1",
 "description": "nums is sorted and has no duplicates. Return the smallest list of ranges that covers every number exactly: \"a->b\" for a run a…b, or \"a\" for a single number",
 "problem": [
  "nums is sorted and has no duplicates. Return the smallest list of ranges that covers every number exactly: \"a->b\" for a run a…b, or \"a\" for a single number.",
  "Walk the numbers and break wherever the next one isn't exactly one more. Each piece between breaks becomes one range."
 ],
 "constraints": [
  "0 ≤ n ≤ 20; values fit in 32 bits (Swift's Int is 64-bit, so + 1 can't overflow)."
 ],
 "example": "[0, 1, 2, 4, 5, 7]\n→ [\"0->2\", \"4->5\", \"7\"]\n[0, 2, 3, 4, 6, 8, 9]\n→ [\"0\", \"2->4\", \"6\", \"8->9\"]",
 "exampleNote": "An empty array gives an empty list.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra"
 },
 "prev": null,
 "next": {
  "title": "Meeting Rooms",
  "url": "/notes/dsa/intervals/meeting-rooms/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Extend the last run or start a new one" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep runs as (start, end). If x continues the last run, extend it; otherwise open a new run. Format at the end.</p>

<ol><li>last.end + 1 == x → last.end = x.</li><li>Else append (x, x).</li><li>Map: start == end ? "a" : "a->b".</li></ol>

```swift
func summaryRanges(_ nums: [Int]) -> [String] {
    var runs: [(start: Int, end: Int)] = []
    for x in nums {
        if let last = runs.last, last.end + 1 == x {
            runs[runs.count - 1].end = x  // extend the run
        } else {
            runs.append((x, x))
        }
    }
    return runs.map {
        $0.start == $0.end ? "\($0.start)" : "\($0.start)->\($0.end)"
    }
}
```

<p class="dsa-note">Separates finding the runs from formatting them.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two pointers over each run" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> i marks a run's start; move j while the next number is nums[j] + 1. Emit, then jump i past the run.</p>

<ol><li>j = i; while nums[j + 1] == nums[j] + 1: j += 1.</li><li>Emit nums[i] or nums[i]->nums[j].</li><li>i = j + 1.</li></ol>

```swift
func summaryRanges(_ nums: [Int]) -> [String] {
    var out: [String] = [], i = 0
    while i < nums.count {
        var j = i
        while j + 1 < nums.count && nums[j + 1] == nums[j] + 1 {
            j += 1
        }
        out.append(i == j ? "\(nums[i])" : "\(nums[i])->\(nums[j])")
        i = j + 1
    }
    return out
}
```

<p class="dsa-note">The same work, written as a scan; no tuple array.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[0, 1, 2, 4, 5, 7] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>j stops at</th><th>Emit</th></tr></thead><tbody><tr><td>0</td><td class=mono>2</td><td class=mono>0->2</td></tr><tr><td>3</td><td class=mono>4</td><td class=mono>4->5</td></tr><tr class="hit"><td>5</td><td class=mono>5</td><td class=mono>7 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Runs as tuples</td><td>O(n)</td><td>O(n)</td><td>Easy to extend</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers</td><td>O(n)</td><td>O(1) extra</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Compress a sorted list into consecutive blocks → scan for <b>breaks</b> (next ≠ current + 1).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty input · one number · negative numbers · Int32 extremes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/missing-ranges/">#163 Missing Ranges</a> · #352 Data Stream as Disjoint Intervals · <a href="/notes/dsa/intervals/merge-intervals/">#56 Merge Intervals</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>i = start; j runs while next = +1; emit "a" or "a->b"; i = j + 1.</p></div></div>
