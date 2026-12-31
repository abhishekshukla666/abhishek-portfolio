---
{
 "title": "Falling Squares",
 "lc": 699,
 "difficulty": "Hard",
 "tags": [
  "Segment tree",
  "Lazy propagation",
  "Coordinates"
 ],
 "chapter": "Advanced Data Structures",
 "chapterNum": "33",
 "chapterSlug": "advanced-data-structures",
 "hue": "blue",
 "subtopic": "Fenwick and segment trees",
 "weight": 4,
 "technique": "Range max, then range assign",
 "description": "Squares [left, side] fall one by one onto a line and land on whatever they hit. After each drop, report the tallest stack so far.",
 "problem": [
  "Squares <code>[left, side]</code> fall one by one onto a line and land on whatever they hit. After each drop, report the tallest stack so far.",
  "A square covering [left, left + side) lands at the highest point under it, then raises that whole range to that height + side. That is a range-max query followed by a range assignment. Compress the endpoints, and a lazy segment tree does both in O(log n)."
 ],
 "constraints": [
  "1 ≤ positions.length ≤ 1000; 1 ≤ left ≤ 10⁸; 1 ≤ side ≤ 10⁶."
 ],
 "example": "[[1,2], [2,3], [6,1]] → [2, 5, 5]\n[[100,100], [200,100]] → [100, 100]",
 "exampleNote": "The second square overlaps the first at [2, 3) and lands on height 2.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Count of Smaller Numbers After Self",
  "url": "/notes/dsa/advanced-data-structures/count-of-smaller-numbers-after-self/"
 },
 "next": {
  "title": "Block Placement Queries",
  "url": "/notes/dsa/advanced-data-structures/block-placement-queries/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare with every earlier square" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> the new square's base is the tallest earlier square whose range overlaps it. Squares that only touch at an edge don't overlap.</p>

<ol><li>For each new [l, r): base = max height among earlier squares with a.l &lt; r and l &lt; a.r.</li><li>Store (l, r, base + side); track the running maximum.</li></ol>

```swift
func fallingSquares(_ positions: [[Int]]) -> [Int] {
    var tops: [(l: Int, r: Int, h: Int)] = []
    var best = 0, out: [Int] = []
    for p in positions {
        let l = p[0], r = p[0] + p[1]       // [l, r)
        var base = 0
        for t in tops where t.l < r && l < t.r { base = max(base, t.h) }
        tops.append((l, r, base + p[1]))
        best = max(best, base + p[1])
        out.append(best)
    }
    return out
}
```

<p class="dsa-note">10⁶ comparisons: fast enough at n = 1000.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Lazy segment tree on compressed coordinates" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> unit i stands for [xs[i], xs[i + 1]). Query the max over the square's units, then assign the new height to all of them; lazy tags hold pending assignments.</p>

<ol><li>Compress all left and right ends.</li><li>query(l…r) returns the max height.</li><li>assign(l…r, base + side); report the running maximum.</li></ol>

```swift
func fallingSquares(_ positions: [[Int]]) -> [Int] {
    let xs = Array(Set(positions.flatMap { [$0[0], $0[0] + $0[1]] }))
        .sorted()
    var at: [Int: Int] = [:]
    for (i, x) in xs.enumerated() { at[x] = i }
    let n = xs.count
    var mx = [Int](repeating: 0, count: 4 * n)
    var lazy = [Int](repeating: 0, count: 4 * n)  // 0 = no pending
    func push(_ node: Int) {
        guard lazy[node] > 0 else { return }
        for c in [2 * node, 2 * node + 1] {
            mx[c] = lazy[node]; lazy[c] = lazy[node]
        }
        lazy[node] = 0
    }
    func query(_ node: Int, _ lo: Int, _ hi: Int,
               _ l: Int, _ r: Int) -> Int {
        if r < lo || hi < l { return 0 }
        if l <= lo && hi <= r { return mx[node] }
        push(node)
        let mid = (lo + hi) / 2
        return max(query(2 * node, lo, mid, l, r),
                   query(2 * node + 1, mid + 1, hi, l, r))
    }
    func assign(_ node: Int, _ lo: Int, _ hi: Int,
                _ l: Int, _ r: Int, _ h: Int) {
        if r < lo || hi < l { return }
        if l <= lo && hi <= r { mx[node] = h; lazy[node] = h; return }
        push(node)
        let mid = (lo + hi) / 2
        assign(2 * node, lo, mid, l, r, h)
        assign(2 * node + 1, mid + 1, hi, l, r, h)
        mx[node] = max(mx[2 * node], mx[2 * node + 1])
    }
    var best = 0, out: [Int] = []
    for p in positions {
        let l = at[p[0]]!, r = at[p[0] + p[1]]! - 1   // units l...r
        let h = query(1, 0, n - 1, l, r) + p[1]
        assign(1, 0, n - 1, l, r, h)
        best = max(best, h)
        out.append(best)
    }
    return out
}
```

<p class="dsa-note">Assignment is safe: the new height is at least everything under it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[[1,2], [2,3], [6,1]] · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Square</th><th>Range</th><th>Overlaps</th><th>Lands at → top</th><th>Answer</th></tr></thead><tbody><tr><td>1</td><td class=mono>[1, 3)</td><td class=mono>—</td><td class=mono>0 → 2</td><td class=mono>2</td></tr><tr><td>2</td><td class=mono>[2, 5)</td><td class=mono>[1, 3) h 2</td><td class=mono>2 → 5</td><td class=mono>5</td></tr><tr class="hit"><td>3</td><td class=mono>[6, 7)</td><td class=mono>—</td><td class=mono>0 → 1</td><td class=mono>5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Compare all</td><td>O(n²)</td><td>O(n)</td><td>n ≤ a few thousand</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Lazy segment tree</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Intervals that <b>raise a whole range</b> to (max under it) + something → range-max query + range-assign, lazy segment tree on compressed ends.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Touching edges don't stack (half-open ranges) · huge coordinates → compress · report the overall max, not the last square's height.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-algorithms/the-skyline-problem/">#218 The Skyline Problem</a> · <a href="/notes/dsa/data-structure-design/range-module/">#715 Range Module</a> · #2407 Longest Increasing Subsequence II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Compress ends; h = query(l…r) + side; assign(l…r, h); best = max(best, h).</p></div></div>
