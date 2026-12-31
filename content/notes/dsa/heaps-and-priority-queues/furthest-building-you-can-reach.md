---
{
 "title": "Furthest Building You Can Reach",
 "lc": 1642,
 "difficulty": "Medium",
 "tags": [
  "Min-heap",
  "Greedy",
  "Binary search"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Greedy + heap scheduling",
 "weight": 19,
 "technique": "Ladders go to the biggest climbs seen so far",
 "description": "Walk from building 0 to the right. Going down or level is free; climbing h needs h bricks or one ladder. Return the furthest index you can reach.",
 "problem": [
  "Walk from building 0 to the right. Going down or level is free; climbing h needs h bricks or one ladder. Return the furthest index you can reach.",
  "A ladder is worth most on the tallest climb. Tentatively give every climb a ladder, keeping those climbs in a min-heap. When you run out of ladders, the smallest laddered climb switches to bricks."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ bricks ≤ 10⁹; 0 ≤ ladders ≤ n."
 ],
 "example": "[4, 2, 7, 6, 9, 14, 12]\nbricks = 5, ladders = 1 → 4\n[4, 12, 2, 7, 3, 18, 20, 3, 19]\nbricks = 10, ladders = 2 → 7",
 "exampleNote": "First: bricks for 6 → 9 (3); the climb 9 → 14 can't be paid.",
 "approachCount": 2,
 "best": {
  "time": "O(n log L)",
  "space": "O(L)"
 },
 "prev": {
  "title": "Minimum Cost to Connect Sticks",
  "url": "/notes/dsa/heaps-and-priority-queues/minimum-cost-to-connect-sticks/"
 },
 "next": {
  "title": "Maximum Performance of a Team",
  "url": "/notes/dsa/heaps-and-priority-queues/maximum-performance-of-a-team/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Binary search on the answer" time="O(n log² n)" space="O(n)" >}}
<p><b>Idea.</b> reaching index t is possible if, giving ladders to the largest climbs before t, the rest cost at most bricks. Reachability is monotonic in t, so binary-search the furthest t.</p>

<ol><li>canReach(t): sort climbs in 0…t, drop the ladders largest, sum the rest ≤ bricks?</li><li>Binary-search the largest t with canReach(t).</li></ol>

```swift
func furthestBuilding(
    _ heights: [Int], _ bricks: Int, _ ladders: Int
) -> Int {
    func canReach(_ t: Int) -> Bool {
        let climbs = (0..<t).map { heights[$0 + 1] - heights[$0] }
            .filter { $0 > 0 }.sorted()
        // ladders take the biggest climbs; bricks pay the rest
        return climbs.dropLast(ladders).reduce(0, +) <= bricks
    }
    var lo = 0, hi = heights.count - 1
    while lo < hi {
        let mid = (lo + hi + 1) / 2
        if canReach(mid) { lo = mid } else { hi = mid - 1 }
    }
    return lo
}
```

<p class="dsa-note">Re-sorts the climbs for every probe.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Min-heap of laddered climbs" time="O(n log L)" space="O(L)" >}}
<p><b>Idea.</b> push every climb as if it used a ladder. If the heap holds more climbs than ladders, the smallest one pays in bricks instead. When bricks go negative, the current building is as far as you get.</p>

<ol><li>d = next − current; skip if ≤ 0.</li><li>Push d.</li><li>count &gt; ladders → bricks −= pop; bricks &lt; 0 → return i.</li></ol>

```swift
func furthestBuilding(
    _ heights: [Int], _ bricks: Int, _ ladders: Int
) -> Int {
    var h = Heap<Int>(by: <)  // climbs currently on ladders
    var bricks = bricks
    for i in 0..<heights.count - 1 {
        let d = heights[i + 1] - heights[i]
        guard d > 0 else { continue }
        h.push(d)
        if h.count > ladders {  // smallest climb pays in bricks
            bricks -= h.pop()!
            if bricks < 0 { return i }
        }
    }
    return heights.count - 1
}
```

<p class="dsa-note">L = number of ladders; the heap never holds more than L + 1 climbs.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[4, 2, 7, 6, 9, 14, 12], bricks 5, ladders 1 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i → i + 1</th><th>Climb</th><th>Heap</th><th>Bricks pay</th><th>Bricks left</th></tr></thead><tbody><tr><td>0 → 1</td><td>down</td><td></td><td></td><td>5</td></tr><tr><td>1 → 2</td><td>5</td><td>5</td><td></td><td>5</td></tr><tr><td>2 → 3</td><td>down</td><td>5</td><td></td><td>5</td></tr><tr><td>3 → 4</td><td>3</td><td>3 5 → keep 5</td><td>3</td><td>2</td></tr><tr class="hit"><td>4 → 5</td><td>5</td><td>5 5 → keep 5</td><td>5</td><td>−3 → stop at 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Binary search</td><td>O(n log² n)</td><td>O(n)</td><td>Monotonic check</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Min-heap</td><td>O(n log L)</td><td>O(L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A few "free passes" (ladders) should cover the biggest costs → <b>min-heap of size passes</b>, overflow pays.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No climbs · ladders ≥ climbs · bricks = 0 · equal climbs.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/greedy/minimum-number-of-refueling-stops/">#871 Minimum Number of Refueling Stops</a> · #630 Course Schedule III · <a href="/notes/dsa/heaps-and-priority-queues/maximum-performance-of-a-team/">#1383 Maximum Performance of a Team</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>push climb; if count &gt; ladders, bricks −= pop; bricks &lt; 0 → return i.</p></div></div>
