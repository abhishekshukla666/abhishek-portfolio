---
{
 "title": "Block Placement Queries",
 "lc": 3161,
 "difficulty": "Hard",
 "tags": [
  "Segment tree",
  "Offline",
  "Linked list"
 ],
 "chapter": "Advanced Data Structures",
 "chapterNum": "33",
 "chapterSlug": "advanced-data-structures",
 "hue": "blue",
 "subtopic": "Fenwick and segment trees",
 "weight": 5,
 "technique": "Answer in reverse: removing obstacles only merges gaps",
 "description": "On a number line from 0, query [1, x] builds an obstacle at x; query [2, x, sz] asks whether a block of length sz fits somewhere inside [0, x] without cros",
 "problem": [
  "On a number line from 0, query <code>[1, x]</code> builds an obstacle at x; query <code>[2, x, sz]</code> asks whether a block of length sz fits somewhere inside [0, x] without crossing an obstacle (touching is fine).",
  "The best spot inside [0, x] is either a full gap between two obstacles that both lie at or before x, or the last stretch from the last obstacle ≤ x up to x. Adding obstacles splits gaps, which needs an ordered set. Reversed, obstacles are only removed, which merges two gaps: a doubly linked list plus a max segment tree is enough."
 ],
 "constraints": [
  "1 ≤ queries ≤ 1.5 · 10⁵; 1 ≤ x, sz ≤ min(5 · 10⁴, 3 · queries).",
  "No obstacle is built twice at the same place."
 ],
 "example": "[[1,2], [2,3,3], [2,3,1], [2,2,2]] → [false, true, true]\n[[1,7], [2,7,6], [1,2], [2,7,5], [2,7,6]] → [true, true, false]",
 "exampleNote": "First: after an obstacle at 2, [0, 3] has gaps of 2 and 1, so a block of 3 doesn't fit.",
 "approachCount": 2,
 "best": {
  "time": "O((q + X) log X)",
  "space": "O(X)"
 },
 "prev": {
  "title": "Falling Squares",
  "url": "/notes/dsa/advanced-data-structures/falling-squares/"
 },
 "next": {
  "title": "Longest Balanced Subarray II",
  "url": "/notes/dsa/advanced-data-structures/longest-balanced-subarray-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sorted obstacle list, scan gaps" time="O(q²)" space="O(q)" >}}
<p><b>Idea.</b> keep obstacles sorted (with 0 as a start). For a query, look at every gap up to x and the stretch after the last obstacle ≤ x.</p>

<ol><li>Type 1: binary search the slot, insert.</li><li>Type 2: walk obstacles ≤ x, best = max gap; also x − last.</li><li>Fits if best ≥ sz.</li></ol>

```swift
func getResults(_ queries: [[Int]]) -> [Bool] {
    var obs = [0], out: [Bool] = []
    for q in queries {
        if q[0] == 1 {
            var lo = 0, hi = obs.count      // keep obs sorted
            while lo < hi {
                let m = (lo + hi) / 2
                if obs[m] < q[1] { lo = m + 1 } else { hi = m }
            }
            obs.insert(q[1], at: lo)
        } else {
            let x = q[1]
            var best = 0, last = 0
            for p in obs.dropFirst() where p <= x {
                best = max(best, p - last); last = p
            }
            out.append(max(best, x - last) >= q[2])
        }
    }
    return out
}
```

<p class="dsa-note">Insertion and scanning are linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Offline in reverse with two max segment trees" time="O((q + X) log X)" space="O(X)" >}}
<p><b>Idea.</b> place every obstacle first. gap[p] = distance from the previous obstacle to p; pos[p] = p for live obstacles. A query is max(gap over [0, x], x − max pos over [0, x]). Undo placements backwards: drop p's gap and give its successor the merged gap.</p>

<ol><li>Mark every obstacle; link them in order; fill both trees.</li><li>Walk queries backwards.</li><li>Type 1 (undo): clear p in both trees; next gets gap next − prev; relink.</li><li>Type 2: compare the formula with sz; reverse the answers at the end.</li></ol>

```swift
func getResults(_ queries: [[Int]]) -> [Bool] {
    let size = queries.map { $0[1] }.max()! + 1
    var isObs = [Bool](repeating: false, count: size)
    isObs[0] = true
    for q in queries where q[0] == 1 { isObs[q[1]] = true }
    var gap = [Int](repeating: 0, count: 2 * size)  // gap ending at p
    var pos = gap                                   // p if live
    func set(_ t: inout [Int], _ i: Int, _ v: Int) {
        var i = i + size
        t[i] = v
        while i > 1 { i /= 2; t[i] = max(t[2 * i], t[2 * i + 1]) }
    }
    func maxUpTo(_ t: [Int], _ x: Int) -> Int {     // over [0, x]
        var l = size, r = x + 1 + size, s = 0
        while l < r {
            if l & 1 == 1 { s = max(s, t[l]); l += 1 }
            if r & 1 == 1 { r -= 1; s = max(s, t[r]) }
            l /= 2; r /= 2
        }
        return s
    }
    var prev = [Int](repeating: -1, count: size), next = prev
    var last = 0
    for p in 1..<size where isObs[p] {
        prev[p] = last; next[last] = p
        set(&gap, p, p - last); set(&pos, p, p)
        last = p
    }
    var out: [Bool] = []
    for q in queries.reversed() {
        if q[0] == 1 {                      // undo obstacle q[1]
            let p = q[1], a = prev[p], b = next[p]
            set(&gap, p, 0); set(&pos, p, 0)
            if b != -1 { prev[b] = a; set(&gap, b, b - a) }
            next[a] = b
        } else {
            let x = q[1]
            let best = max(maxUpTo(gap, x), x - maxUpTo(pos, x))
            out.append(best >= q[2])
        }
    }
    return out.reversed()
}
```

<p class="dsa-note">Offline reversal turns "insert into a sorted set" into "delete from a linked list".</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">second example, read backwards · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Query</th><th>Live obstacles</th><th>Gaps (max ≤ 7)</th><th>Last ≤ 7</th><th>Answer</th></tr></thead><tbody><tr><td>[2,7,6]</td><td class=mono>0, 2, 7</td><td class=mono>2, 5 → 5</td><td class=mono>7 → 0</td><td class=mono>5 ≥ 6? false</td></tr><tr><td>[2,7,5]</td><td class=mono>0, 2, 7</td><td class=mono>5</td><td class=mono>0</td><td class=mono>true</td></tr><tr><td>undo [1,2]</td><td class=mono>0, 7</td><td class=mono>7</td><td class=mono>—</td><td class=mono>—</td></tr><tr><td>[2,7,6]</td><td class=mono>0, 7</td><td class=mono>7</td><td class=mono>0</td><td class=mono>true</td></tr><tr class="hit"><td>reversed</td><td class=mono>—</td><td class=mono>—</td><td class=mono>—</td><td class=mono>[true, true, false] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sorted list</td><td>O(q²)</td><td>O(q)</td><td>Small q</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Offline reverse</td><td>O((q+X) log X)</td><td>O(X)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Insertions that <b>split</b> ranges plus max-gap queries, all known upfront → process backwards so splits become merges.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>0 acts as an obstacle at the start · the gap after the last obstacle stops at x, not at the next obstacle · touching an obstacle is allowed.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#352 Data Stream as Disjoint Intervals · #2276 Count Integers in Intervals · #2382 Maximum Segment Sum After Removals</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Reverse; gap tree + pos tree; answer max(gap[0…x], x − pos[0…x]) ≥ sz; undo = merge with neighbours.</p></div></div>
