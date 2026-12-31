---
{
 "title": "Maximum Population Year",
 "lc": 1854,
 "difficulty": "Easy",
 "tags": [
  "Difference array",
  "Sweep"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Difference array",
 "weight": 9,
 "technique": "+1 at birth, −1 at death",
 "description": "Each log is [birth, death]: the person is alive in years birth…death − 1. Return the earliest year with the most people alive.",
 "problem": [
  "Each log is [birth, death]: the person is alive in years birth…death − 1. Return the <b>earliest year</b> with the most people alive.",
  "Like counting people in a building from a door log: +1 when someone enters, −1 when they leave. A running total over the years gives the head count each year."
 ],
 "constraints": [
  "1 ≤ logs.count ≤ 100; 1950 ≤ birth &lt; death ≤ 2050."
 ],
 "example": "[[1993, 1999], [2000, 2010]] → 1993\n[[1950, 1961], [1960, 1971],\n [1970, 1981]]               → 1960",
 "exampleNote": "Death year doesn't count: in 1961 the first person is gone.",
 "approachCount": 3,
 "best": {
  "time": "O(n + Y)",
  "space": "O(Y)"
 },
 "prev": {
  "title": "Continuous Subarray Sum",
  "url": "/notes/dsa/prefix-sum/continuous-subarray-sum/"
 },
 "next": {
  "title": "Range Addition",
  "url": "/notes/dsa/prefix-sum/range-addition/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count the living for every year" time="O(Y · n)" space="O(1)" >}}
<p><b>Idea.</b> for each year 1950…2050, count people with birth ≤ year &lt; death.</p>

<ol><li>101 years × n logs.</li><li>Strictly greater keeps the earliest year.</li></ol>

```swift
func maximumPopulation(_ logs: [[Int]]) -> Int {
    var bestYear = 1950, best = 0
    for year in 1950...2050 {
        let alive = logs.filter { $0[0] <= year && year < $0[1] }.count
        if alive > best { best = alive; bestYear = year }
    }
    return bestYear
}
```

<p class="dsa-note">Fine here (101 × 100), but scales badly.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort events and sweep" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> turn logs into events (year, +1) and (year, −1); sort with deaths first on ties; keep a running count.</p>

<ol><li>Events sorted by (year, delta).</li><li>Running count; a new maximum records the year.</li></ol>

```swift
func maximumPopulation(_ logs: [[Int]]) -> Int {
    let events = (logs.map { ($0[0], 1) } + logs.map { ($0[1], -1) })
        .sorted { $0 < $1 }  // tuples: year, then −1 before +1
    var alive = 0, best = 0, bestYear = 1950
    for (year, delta) in events {
        alive += delta
        if alive > best { best = alive; bestYear = year }
    }
    return bestYear
}
```

<p class="dsa-note">Works for any range of years.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Difference array over the years" time="O(n + Y)" space="O(Y)" >}}
<p><b>Idea.</b> years are a small fixed range. Add +1 at birth and −1 at death in an array of 101 slots; its running sum is the population each year.</p>

<ol><li>diff[birth − 1950] += 1; diff[death − 1950] −= 1.</li><li>Prefix-sum the years; first maximum wins.</li></ol>

```swift
func maximumPopulation(_ logs: [[Int]]) -> Int {
    var diff = [Int](repeating: 0, count: 102)  // 1950…2051
    for log in logs {
        diff[log[0] - 1950] += 1
        diff[log[1] - 1950] -= 1
    }
    var alive = 0, best = 0, bestYear = 1950
    for i in 0...100 {
        alive += diff[i]
        if alive > best { best = alive; bestYear = 1950 + i }
    }
    return bestYear
}
```

<p class="dsa-note">No sorting.</p><p class="dsa-why"><b>Why −1 at death (not death + 1)?</b> The range is half-open: alive through death − 1. With an inclusive range [l, r] you'd subtract at r + 1 instead.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">logs = <code>[[1950, 1961], [1960, 1971], [1970, 1981]]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Year</th><th>diff</th><th>Alive</th><th>best (year)</th></tr></thead><tbody><tr><td>1950</td><td>+1</td><td>1</td><td>1 (1950)</td></tr><tr><td>1960</td><td>+1</td><td>2</td><td>2 (1960)</td></tr><tr><td>1961</td><td>−1</td><td>1</td><td>2</td></tr><tr><td>1970</td><td>+1</td><td>2</td><td>2 (tie: keep 1960)</td></tr><tr class="hit"><td>1971, 1981</td><td>−1, −1</td><td>1, 0</td><td>→ 1960 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Years with diff 0 are skipped in the table.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count per year</td><td>O(Y · n)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sorted events</td><td>O(n log n)</td><td>O(n)</td><td>Unbounded years</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Difference array</td><td>O(n + Y)</td><td>O(Y)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Intervals over a <b>small fixed range</b>, "busiest point" → difference array, then a running sum.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Half-open ranges (death year excluded) · ties → earliest year · one person.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/car-pooling/">#1094 Car Pooling</a> · <a href="/notes/dsa/prefix-sum/range-addition/">#370 Range Addition</a> · <a href="/notes/dsa/intervals/meeting-rooms-ii/">#253 Meeting Rooms II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>diff[birth] += 1, diff[death] −= 1; running sum over years; first strict maximum. O(n + Y).</p></div></div>
