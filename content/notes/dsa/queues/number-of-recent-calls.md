---
{
 "title": "Number of Recent Calls",
 "lc": 933,
 "difficulty": "Easy",
 "tags": [
  "Queue",
  "Sliding time window"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Queue simulation and design",
 "weight": 1,
 "technique": "Drop pings older than t − 3000",
 "description": "ping(t) records a request at time t (strictly increasing) and returns how many requests happened in [t − 3000, t].",
 "problem": [
  "ping(t) records a request at time t (strictly increasing) and returns how many requests happened in [t − 3000, t].",
  "Old pings never come back into range, so they can leave from the front of a queue: first in, first out."
 ],
 "constraints": [
  "1 ≤ t ≤ 10⁹; up to 10⁴ calls; t increases."
 ],
 "example": "ping(1)    → 1\nping(100)  → 2\nping(3001) → 3\nping(3002) → 3",
 "exampleNote": "At 3002 the range is [2, 3002], so the ping at 1 drops out.",
 "approachCount": 2,
 "best": {
  "time": "Amortised O(1)",
  "space": "O(window)"
 },
 "prev": null,
 "next": {
  "title": "Moving Average from Data Stream",
  "url": "/notes/dsa/queues/moving-average-from-data-stream/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Store everything, count each time" time="O(n) per call" space="O(n)" >}}
<p><b>Idea.</b> keep every ping and count the ones in range on each call.</p>

<ol><li>Append t.</li><li>Count pings ≥ t − 3000.</li></ol>

```swift
class RecentCounter {
    private var times: [Int] = []
    func ping(_ t: Int) -> Int {
        times.append(t)
        return times.filter { $0 >= t - 3000 }.count
    }
}
```

<p class="dsa-note">Recounts the whole history every time.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Queue: drop from the front" time="Amortised O(1)" space="O(window)" >}}
<p><b>Idea.</b> append t at the back; pop from the front while the oldest ping is out of range. What's left is the answer.</p>

<ol><li>q.append(t).</li><li>While q[head] &lt; t − 3000: head += 1.</li><li>Return count − head.</li></ol>

```swift
class RecentCounter {
    private var q: [Int] = [], head = 0  // q[head...] = live
    func ping(_ t: Int) -> Int {
        q.append(t)
        while q[head] < t - 3000 { head += 1 }  // too old
        return q.count - head
    }
}
```

<p class="dsa-note">Every ping is added once and dropped once.</p><p class="dsa-why"><b>Swift note:</b> <code>removeFirst()</code> on an Array is O(n). Moving a head index instead makes popping the front O(1); the old slots are simply never read again.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>t</th><th>Dropped</th><th>Live</th><th>Returns</th></tr></thead><tbody><tr><td>1</td><td></td><td>1</td><td>1</td></tr><tr><td>100</td><td></td><td>1 100</td><td>2</td></tr><tr><td>3001</td><td></td><td>1 100 3001</td><td>3</td></tr><tr class="hit"><td>3002</td><td>1</td><td>100 3001 3002</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count all</td><td>O(n) / call</td><td>O(n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Queue</td><td>O(1) amortised</td><td>O(window)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"How many events in the last T" with increasing times → <b>queue</b>, drop from the front.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Exactly t − 3000 counts · large gaps empty the queue.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/design-hit-counter/">#362 Design Hit Counter</a> · <a href="/notes/dsa/queues/moving-average-from-data-stream/">#346 Moving Average from Data Stream</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>append t; while front &lt; t − 3000 pop front; return size.</p></div></div>
