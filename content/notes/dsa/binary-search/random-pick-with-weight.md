---
{
 "title": "Random Pick with Weight",
 "lc": 528,
 "difficulty": "Medium",
 "tags": [
  "Prefix sums",
  "Lower bound"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Binary search advanced",
 "weight": 20,
 "technique": "Random point on the prefix line",
 "description": "Given positive weights w, implement pickIndex() returning index i with probability w[i] / sum(w).",
 "problem": [
  "Given positive weights w, implement <code>pickIndex()</code> returning index i with probability w[i] / sum(w).",
  "Lay the weights end to end on a ruler: index 0 covers [1, w0], index 1 the next w1 units, and so on. Pick a random point on the ruler and find whose segment it lands in."
 ],
 "constraints": [
  "1 ≤ w.count ≤ 10⁴; 1 ≤ w[i] ≤ 10⁵; up to 10⁴ calls."
 ],
 "example": "w = [1, 3]\npickIndex() → 0 about 25% of the time\npickIndex() → 1 about 75% of the time",
 "exampleNote": "Prefix sums [1, 4]: a point 1 → index 0; 2, 3, 4 → index 1.",
 "approachCount": 3,
 "best": {
  "time": "O(log n) pick",
  "space": "O(n)"
 },
 "prev": {
  "title": "Search a 2D Matrix II",
  "url": "/notes/dsa/binary-search/search-a-2d-matrix-ii/"
 },
 "next": {
  "title": "Find K Closest Elements",
  "url": "/notes/dsa/binary-search/find-k-closest-elements/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Expand into a pool" time="O(1) pick, O(sum) build" space="O(sum)" >}}
<p><b>Idea.</b> put index i into a list w[i] times and pick a random element.</p>

<ol><li>pool = each i repeated w[i] times.</li><li>pool.randomElement().</li></ol>

```swift
class Solution {
    private var pool: [Int] = []
    init(_ w: [Int]) {
        for (i, weight) in w.enumerated() {
            pool += Array(repeating: i, count: weight)
        }
    }
    func pickIndex() -> Int { pool.randomElement()! }
}
```

<p class="dsa-note">Sum can reach 10⁹ entries: not practical.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix sums + linear scan" time="O(n) pick" space="O(n)" >}}
<p><b>Idea.</b> draw r in 1…total; walk the prefix sums to the first one ≥ r.</p>

<ol><li>prefix[i] = w[0] + … + w[i].</li><li>r = random 1…total; first i with prefix[i] ≥ r.</li></ol>

```swift
class Solution {
    private var prefix: [Int] = []
    init(_ w: [Int]) {
        var sum = 0
        for x in w { sum += x; prefix.append(sum) }
    }
    func pickIndex() -> Int {
        let r = Int.random(in: 1...prefix.last!)
        return prefix.firstIndex { $0 >= r }!
    }
}
```

<p class="dsa-note">10⁸ steps for 10⁴ calls.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Prefix sums + binary search" time="O(log n) pick" space="O(n)" >}}
<p><b>Idea.</b> the prefix sums are strictly increasing, so the first prefix ≥ r is a lower bound.</p>

<ol><li>Build prefix sums once.</li><li>r in 1…total.</li><li>Lower bound of r.</li></ol>

```swift
class Solution {
    private var prefix: [Int] = []
    init(_ w: [Int]) {
        var sum = 0
        for x in w { sum += x; prefix.append(sum) }
    }
    func pickIndex() -> Int {
        let r = Int.random(in: 1...prefix.last!)
        var lo = 0, hi = prefix.count - 1
        while lo < hi {  // first prefix >= r
            let mid = lo + (hi - lo) / 2
            if prefix[mid] < r { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
}
```

<p class="dsa-note">The standard answer.</p><p class="dsa-why"><b>Why 1…total, not 0..&lt;total?</b> Segments are (prefix[i − 1], prefix[i]], so r = 1 must land in index 0. With 0-based r, search for the first prefix &gt; r instead.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">w = [1, 3, 2] → prefix = [1, 4, 6] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>First prefix ≥ r</th><th>Index</th></tr></thead><tbody><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>2, 3, 4</td><td>4</td><td>1</td></tr><tr class="hit"><td>5, 6</td><td>6</td><td>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Index 1 owns 3 of the 6 points: probability 3 / 6.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Expanded pool</td><td>O(1) pick</td><td>O(sum)</td><td>Tiny weights</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Linear scan</td><td>O(n) pick</td><td>O(n)</td><td>Few picks</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Binary search</td><td>O(log n) pick</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Weighted random</b> choice → prefix sums + random point + lower bound.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One weight → always 0 · huge weights (sum up to 10⁹ fits Int) · 1-based vs 0-based random point.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#497 Random Point in Non-overlapping Rectangles · #710 Random Pick with Blacklist · <a href="/notes/dsa/prefix-sum/range-sum-query-immutable/">#303 Range Sum Query - Immutable</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>prefix sums; r = random(1...total); lower bound of r in prefix. O(log n) per pick.</p></div></div>
