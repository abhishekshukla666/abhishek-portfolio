---
{
 "title": "Range Addition",
 "lc": 370,
 "difficulty": "Medium",
 "tags": [
  "Difference array",
  "Range updates"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Difference array",
 "weight": 10,
 "technique": "+v at start, −v after end",
 "description": "Start with length zeros. Each update [start, end, inc] adds inc to every index start…end (inclusive). Return the final array.",
 "problem": [
  "Start with <code>length</code> zeros. Each update [start, end, inc] adds inc to every index start…end (inclusive). Return the final array.",
  "Like marking on a ruler where a change begins and where it stops, then reading the ruler once from left to right."
 ],
 "constraints": [
  "1 ≤ length ≤ 10⁵; up to 10⁴ updates.",
  "LeetCode Premium."
 ],
 "example": "length = 5\nupdates = [[1, 3, 2], [2, 4, 3],\n           [0, 2, -2]]\n→ [-2, 0, 3, 5, 3]",
 "exampleNote": "Each update touches a whole range; the trick touches two cells.",
 "approachCount": 2,
 "best": {
  "time": "O(n + q)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Maximum Population Year",
  "url": "/notes/dsa/prefix-sum/maximum-population-year/"
 },
 "next": {
  "title": "Car Pooling",
  "url": "/notes/dsa/prefix-sum/car-pooling/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Apply every update to its range" time="O(n · q)" space="O(1) extra" >}}
<p><b>Idea.</b> loop over each update's range and add.</p>

<ol><li>For each update: a[start...end] += inc.</li></ol>

```swift
func getModifiedArray(_ length: Int,
                      _ updates: [[Int]]) -> [Int] {
    var a = [Int](repeating: 0, count: length)
    for u in updates {
        for i in u[0]...u[1] { a[i] += u[2] }
    }
    return a
}
```

<p class="dsa-note">10⁹ steps in the worst case.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Difference array" time="O(n + q)" space="O(n)" >}}
<p><b>Idea.</b> record each update as +inc at start and −inc at end + 1. A running sum spreads every update over exactly its range.</p>

<ol><li>diff[start] += inc; diff[end + 1] −= inc.</li><li>Running sum over 0…length − 1.</li></ol>

```swift
func getModifiedArray(_ length: Int,
                      _ updates: [[Int]]) -> [Int] {
    var diff = [Int](repeating: 0, count: length + 1)
    for u in updates {
        diff[u[0]] += u[2]
        diff[u[1] + 1] -= u[2]  // stop after end
    }
    var result: [Int] = [], running = 0
    for i in 0..<length {
        running += diff[i]
        result.append(running)
    }
    return result
}
```

<p class="dsa-note">One extra slot so end + 1 never goes out of bounds.</p><p class="dsa-why"><b>Difference vs prefix:</b> they're inverses. Prefix sums make range <i>queries</i> O(1); a difference array makes range <i>updates</i> O(1). Use a Fenwick tree when you need both, interleaved.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">length = 5, updates = [[1, 3, 2], [2, 4, 3], [0, 2, −2]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Stage</th><th>Array</th></tr></thead><tbody><tr><td>diff after updates</td><td class=mono>[−2, 2, 3, 2, −2, −3]</td></tr><tr class="hit"><td>running sum</td><td class=mono>[−2, 0, 3, 5, 3] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Index 3 gets +2 and +3 = 5; index 0 only −2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Apply each update</td><td>O(n · q)</td><td>O(1)</td><td>Few short ranges</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Difference array</td><td>O(n + q)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Many range updates</b>, then one read → difference array: +v at l, −v at r + 1.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>end = length − 1 (needs the extra slot) · negative increments · no updates → zeros.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/car-pooling/">#1094 Car Pooling</a> · #1109 Corporate Flight Bookings · #598 Range Addition II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>diff[s] += v; diff[e + 1] −= v; result = running sum of diff. O(n + q).</p></div></div>
