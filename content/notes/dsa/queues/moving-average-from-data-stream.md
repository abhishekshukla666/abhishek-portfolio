---
{
 "title": "Moving Average from Data Stream",
 "lc": 346,
 "difficulty": "Easy",
 "tags": [
  "Queue",
  "Running sum",
  "Premium"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Queue simulation and design",
 "weight": 2,
 "technique": "Running sum ± the value leaving",
 "description": "Given a window size, next(val) adds a number and returns the average of the last size numbers (or of all, while fewer have arrived).",
 "problem": [
  "Given a window size, next(val) adds a number and returns the average of the last size numbers (or of all, while fewer have arrived).",
  "Keep a running sum: add the new value, subtract the one that falls out of the window."
 ],
 "constraints": [
  "1 ≤ size ≤ 1000; up to 10⁴ calls.",
  "LeetCode Premium problem."
 ],
 "example": "size = 3\nnext(1)  → 1.0\nnext(10) → 5.5\nnext(3)  → 4.667\nnext(5)  → 6.0",
 "exampleNote": "The last call averages 10, 3 and 5.",
 "approachCount": 3,
 "best": {
  "time": "O(1)",
  "space": "O(size)"
 },
 "prev": {
  "title": "Number of Recent Calls",
  "url": "/notes/dsa/queues/number-of-recent-calls/"
 },
 "next": {
  "title": "Time Needed to Buy Tickets",
  "url": "/notes/dsa/queues/time-needed-to-buy-tickets/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Re-sum the last size values" time="O(size) per call" space="O(n)" >}}
<p><b>Idea.</b> store everything; average the suffix each time.</p>

<ol><li>Append; sum the last size values.</li></ol>

```swift
class MovingAverage {
    private var vals: [Int] = []
    private let size: Int
    init(_ size: Int) { self.size = size }
    func next(_ val: Int) -> Double {
        vals.append(val)
        let window = vals.suffix(size)
        return Double(window.reduce(0, +)) / Double(window.count)
    }
}
```

<p class="dsa-note">Repeats work the running sum avoids.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Queue + running sum" time="O(1)" space="O(n)" >}}
<p><b>Idea.</b> add val to the sum; if the window is over size, subtract the front value and drop it.</p>

<ol><li>q.append(val); sum += val.</li><li>Too big → sum −= q[head]; head += 1.</li><li>sum / window count.</li></ol>

```swift
class MovingAverage {
    private var q: [Int] = [], head = 0, sum = 0
    private let size: Int
    init(_ size: Int) { self.size = size }
    func next(_ val: Int) -> Double {
        q.append(val); sum += val
        if q.count - head > size {  // oldest leaves
            sum -= q[head]; head += 1
        }
        return Double(sum) / Double(q.count - head)
    }
}
```

<p class="dsa-note">The head-index queue keeps old slots allocated.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Circular buffer of size slots" time="O(1)" space="O(size)" >}}
<p><b>Idea.</b> a fixed ring of size slots: the slot being overwritten holds exactly the value leaving the window (0 while filling up).</p>

<ol><li>sum += val − buf[i]; buf[i] = val.</li><li>i = (i + 1) % size.</li><li>count = min(count + 1, size).</li></ol>

```swift
class MovingAverage {
    private var buf: [Int], i = 0, count = 0, sum = 0
    init(_ size: Int) {
        buf = [Int](repeating: 0, count: size)
    }
    func next(_ val: Int) -> Double {
        sum += val - buf[i]  // drop what this slot held
        buf[i] = val
        i = (i + 1) % buf.count
        count = min(count + 1, buf.count)
        return Double(sum) / Double(count)
    }
}
```

<p class="dsa-note">Memory stays at size, however long the stream runs.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">size = 3 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>val</th><th>buf</th><th>sum</th><th>Average</th></tr></thead><tbody><tr><td>1</td><td>1 0 0</td><td>1</td><td>1.0</td></tr><tr><td>10</td><td>1 10 0</td><td>11</td><td>5.5</td></tr><tr><td>3</td><td>1 10 3</td><td>14</td><td>4.667</td></tr><tr class="hit"><td>5</td><td>5 10 3</td><td>18</td><td>6.0 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Re-sum</td><td>O(size)</td><td>O(n)</td><td>Simplest</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Queue + sum</td><td>O(1)</td><td>O(n)</td><td>Clear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Ring buffer</td><td>O(1)</td><td>O(size)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fixed-size window over a stream → <b>running sum</b> + a queue or <b>ring buffer</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>size = 1 · fewer values than size · negatives.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/number-of-recent-calls/">#933 Number of Recent Calls</a> · <a href="/notes/dsa/sliding-window/maximum-average-subarray-i/">#643 Maximum Average Subarray I</a> · <a href="/notes/dsa/queues/design-circular-queue/">#622 Design Circular Queue</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sum += val − buf[i]; buf[i] = val; i = (i + 1) % size; average over min(count, size).</p></div></div>
