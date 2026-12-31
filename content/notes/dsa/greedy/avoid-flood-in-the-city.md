---
{
 "title": "Avoid Flood in The City",
 "lc": 1488,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Union-find",
  "Binary search"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Running balance and grouping",
 "weight": 10,
 "technique": "Dry the lake on the earliest free day after it filled",
 "description": "rains[i] > 0: lake rains[i] fills (a full lake floods). rains[i] == 0: you may dry one lake. Return a plan: −1 on rain days and the lake dried on each dry ",
 "problem": [
  "<code>rains[i] &gt; 0</code>: lake rains[i] fills (a full lake floods). <code>rains[i] == 0</code>: you may dry one lake. Return a plan: −1 on rain days and the lake dried on each dry day, or [] if a flood can't be avoided.",
  "A flood threat appears only when a lake rains a second time. Then you must have dried it on some dry day between its last fill and today. Pick the earliest such free day: later free days stay available for later threats."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ rains[i] ≤ 10⁹."
 ],
 "example": "[1, 2, 0, 0, 2, 1] → [−1, −1, 2, 1, −1, −1]\n[1, 2, 0, 1, 2] → []",
 "exampleNote": "Second: one dry day, but lakes 1 and 2 both need drying after it.",
 "approachCount": 2,
 "best": {
  "time": "O(n · α(n))",
  "space": "O(n)"
 },
 "prev": {
  "title": "Split Array into Consecutive Subsequences",
  "url": "/notes/dsa/greedy/split-array-into-consecutive-subsequences/"
 },
 "next": {
  "title": "Maximum Swap",
  "url": "/notes/dsa/greedy/maximum-swap/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="List of free dry days, scan for the first after the fill" time="O(n²) worst case" space="O(n)" >}}
<p><b>Idea.</b> keep unused dry days in order. When a full lake rains again, find the first free day after it filled and spend it on that lake.</p>

<ol><li>full[lake] = day it last filled.</li><li>Dry day: append to the free list (default answer 1).</li><li>Rain on a full lake: first free day &gt; full[lake], else []. Use it and remove it.</li></ol>

```swift
func avoidFlood(_ rains: [Int]) -> [Int] {
    var ans = [Int](repeating: -1, count: rains.count)
    var full: [Int: Int] = [:]      // lake -> day it filled
    var dry: [Int] = []             // free dry days, in order
    for (day, lake) in rains.enumerated() {
        if lake == 0 { dry.append(day); ans[day] = 1; continue }
        if let filled = full[lake] {
            guard let k = dry.firstIndex(where: { $0 > filled })
            else { return [] }      // no free day in between
            ans[dry[k]] = lake
            dry.remove(at: k)
        }
        full[lake] = day
    }
    return ans
}
```

<p class="dsa-note">Fine in practice; a sorted set or a skip pointer removes the linear search.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Next-free-day pointers (union-find)" time="O(n · α(n))" space="O(n)" >}}
<p><b>Idea.</b> <code>nxt[d]</code> points to the first free dry day at or after d. Rain days and used dry days point past themselves; path compression makes each lookup nearly O(1).</p>

<ol><li>nxt[d] = d for dry days, d + 1 for rain days.</li><li>Rain on a full lake: d = find(filled + 1); if d ≥ today → [].</li><li>Use d: ans[d] = lake, nxt[d] = d + 1.</li></ol>

```swift
func avoidFlood(_ rains: [Int]) -> [Int] {
    let n = rains.count
    var ans = [Int](repeating: -1, count: n)
    var nxt = Array(0...n)          // first free dry day >= d
    for d in 0..<n where rains[d] != 0 { nxt[d] = d + 1 }
    func find(_ d: Int) -> Int {
        var r = d
        while nxt[r] != r { r = nxt[r] }
        var d = d
        while nxt[d] != r {         // path compression
            let up = nxt[d]; nxt[d] = r; d = up
        }
        return r
    }
    var full: [Int: Int] = [:]
    for (day, lake) in rains.enumerated() {
        if lake == 0 { ans[day] = 1; continue }
        if let filled = full[lake] {
            let d = find(filled + 1)
            if d >= day { return [] }
            ans[d] = lake
            nxt[d] = d + 1          // that day is used now
        }
        full[lake] = day
    }
    return ans
}
```

<p class="dsa-note">The same skip-pointer trick appears in "next free slot" problems.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 2, 0, 0, 2, 1] · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Day</th><th>rains</th><th>Free dry days</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>—</td><td>lake 1 full</td></tr><tr><td>1</td><td>2</td><td>—</td><td>lake 2 full</td></tr><tr><td>2</td><td>0</td><td>[2]</td><td>—</td></tr><tr><td>3</td><td>0</td><td>[2, 3]</td><td>—</td></tr><tr><td>4</td><td>2</td><td>[2, 3]</td><td>lake 2 filled day 1 → dry it on day 2</td></tr><tr class="hit"><td>5</td><td>1</td><td>[3]</td><td>lake 1 filled day 0 → dry on day 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan free days</td><td>O(n²)</td><td>O(n)</td><td>Few dry days</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Skip pointers</td><td>O(n·α)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Use a resource from a pool <b>after a given time</b>, earliest first → find the next free slot ≥ t (sorted set or skip pointers).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Unused dry days can dry any lake (1 is fine) · a lake raining twice with no dry day in between → [] · lake ids are large: use a dictionary.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/intervals/maximum-number-of-events-that-can-be-attended/">#1353 Maximum Number of Events That Can Be Attended</a> · <a href="/notes/dsa/heaps-and-priority-queues/single-threaded-cpu/">#1834 Single-Threaded CPU</a> · <a href="/notes/dsa/intervals/meeting-rooms-iii/">#2402 Meeting Rooms III</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>On a repeat rain, take the first free dry day after the lake last filled; none → [].</p></div></div>
