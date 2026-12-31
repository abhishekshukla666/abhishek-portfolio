---
{
 "title": "Design Hit Counter",
 "lc": 362,
 "difficulty": "Medium",
 "tags": [
  "Queue",
  "Ring buffer",
  "Premium"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Rate limiting and counters",
 "weight": 2,
 "technique": "Count hits in (t − 300, t]",
 "description": "hit(timestamp) records a hit; getHits(timestamp) returns the hits in the past 300 seconds, that is, with time > timestamp − 300. Timestamps never decrease;",
 "problem": [
  "hit(timestamp) records a hit; getHits(timestamp) returns the hits in the past 300 seconds, that is, with time &gt; timestamp − 300. Timestamps never decrease; several hits can share one.",
  "A queue of timestamps lets old hits fall off the front. If hits arrive in huge bursts, 300 buckets indexed by t % 300 make memory constant: each bucket remembers which second it holds."
 ],
 "constraints": [
  "1 ≤ timestamp ≤ 2 · 10⁹; up to 300 calls in the original.",
  "Follow-up: many hits per second.",
  "LeetCode Premium problem."
 ],
 "example": "hit(1); hit(2); hit(3)\ngetHits(4)   → 3\nhit(300)\ngetHits(300) → 4\ngetHits(301) → 3",
 "exampleNote": "At 301 the hit at 1 has expired.",
 "approachCount": 3,
 "best": {
  "time": "hit O(1), get O(300)",
  "space": "O(300)"
 },
 "prev": {
  "title": "Logger Rate Limiter",
  "url": "/notes/dsa/data-structure-design/logger-rate-limiter/"
 },
 "next": {
  "title": "Time Based Key-Value Store",
  "url": "/notes/dsa/data-structure-design/time-based-key-value-store/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Store every hit, count on demand" time="hit O(1), get O(n)" space="O(n)" >}}
<p><b>Idea.</b> append each timestamp; count those inside the window when asked.</p>

<ol><li>hit: append.</li><li>getHits: count t &gt; timestamp − 300.</li></ol>

```swift
class HitCounter {
    private var hits: [Int] = []
    func hit(_ timestamp: Int) { hits.append(timestamp) }
    func getHits(_ timestamp: Int) -> Int {
        hits.filter { $0 > timestamp - 300 }.count
    }
}
```

<p class="dsa-note">Recounts the whole history every time.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Queue: drop expired hits from the front" time="O(1) amortised" space="O(hits in window)" >}}
<p><b>Idea.</b> timestamps arrive in order, so expired hits are always at the front.</p>

<ol><li>hit: append.</li><li>getHits: advance head while q[head] ≤ timestamp − 300.</li><li>Return count − head.</li></ol>

```swift
class HitCounter {
    private var q: [Int] = [], head = 0
    func hit(_ timestamp: Int) { q.append(timestamp) }
    func getHits(_ timestamp: Int) -> Int {
        while head < q.count && q[head] <= timestamp - 300 {
            head += 1  // expired
        }
        return q.count - head
    }
}
```

<p class="dsa-note">Same idea as Number of Recent Calls.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="300 buckets" time="hit O(1), get O(300)" space="O(300)" >}}
<p><b>Idea.</b> bucket i = t % 300 stores (time, count). A bucket holding an older second is reset on the next hit; getHits sums buckets whose time is still inside the window.</p>

<ol><li>hit: times[i] ≠ t → reset to (t, 0); count += 1.</li><li>getHits: sum counts with timestamp − times[i] &lt; 300.</li></ol>

```swift
class HitCounter {
    private var times = [Int](repeating: 0, count: 300)
    private var hits = [Int](repeating: 0, count: 300)
    func hit(_ timestamp: Int) {
        let i = timestamp % 300
        if times[i] != timestamp {  // slot holds an old second
            times[i] = timestamp; hits[i] = 0
        }
        hits[i] += 1
    }
    func getHits(_ timestamp: Int) -> Int {
        (0..<300).filter { timestamp - times[$0] < 300 }
            .reduce(0) { $0 + hits[$1] }
    }
}
```

<p class="dsa-note">Constant memory however many hits arrive per second.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Slot</th><th>Slot holds</th><th>Answer</th></tr></thead><tbody><tr><td>hit 1, 2, 3</td><td>1, 2, 3</td><td>(1,1) (2,1) (3,1)</td><td></td></tr><tr><td>getHits(4)</td><td></td><td>all within 300</td><td>3</td></tr><tr><td>hit(300)</td><td>0</td><td>(300, 1)</td><td></td></tr><tr><td>getHits(300)</td><td></td><td>4 slots</td><td>4</td></tr><tr class="hit"><td>getHits(301)</td><td></td><td>slot 1 is 300 old</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Store all</td><td>O(n) get</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Queue</td><td>O(1) amortised</td><td>O(window hits)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>300 buckets</td><td>O(300) get</td><td>O(300)</td><td>Burst follow-up</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count events in a trailing time window → <b>queue</b>; fixed resolution and bursts → <b>ring of buckets</b> tagged with their time.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Many hits at one timestamp · exactly 300 s old is expired · long silences.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/number-of-recent-calls/">#933 Number of Recent Calls</a> · <a href="/notes/dsa/data-structure-design/logger-rate-limiter/">#359 Logger Rate Limiter</a> · <a href="/notes/dsa/queues/moving-average-from-data-stream/">#346 Moving Average from Data Stream</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>queue: drop ≤ t − 300 from the front; or bucket t % 300 with its time tag.</p></div></div>
