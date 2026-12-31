---
{
 "title": "Logger Rate Limiter",
 "lc": 359,
 "difficulty": "Easy",
 "tags": [
  "Hash map",
  "Design",
  "Premium"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Rate limiting and counters",
 "weight": 1,
 "technique": "Remember when each message may print again",
 "description": "shouldPrintMessage(timestamp, message) returns true if the message hasn't printed in the last 10 seconds, and records it as printed. A message printed at t",
 "problem": [
  "shouldPrintMessage(timestamp, message) returns true if the message hasn't printed in the last 10 seconds, and records it as printed. A message printed at t may print again at t + 10. Timestamps never decrease.",
  "All you need per message is the earliest time it's allowed again. A dictionary answers that in O(1). If memory matters, keep only the last 10 seconds of messages in a queue plus a set."
 ],
 "constraints": [
  "0 ≤ timestamp ≤ 10⁹; up to 10⁴ calls.",
  "LeetCode Premium problem."
 ],
 "example": "(1, \"foo\")  → true\n(2, \"bar\")  → true\n(3, \"foo\")  → false\n(8, \"bar\")  → false\n(10, \"foo\") → false\n(11, \"foo\") → true",
 "exampleNote": "\"foo\" printed at 1 is blocked until 11.",
 "approachCount": 2,
 "best": {
  "time": "O(1) amortised",
  "space": "O(messages in 10 s)"
 },
 "prev": null,
 "next": {
  "title": "Design Hit Counter",
  "url": "/notes/dsa/data-structure-design/design-hit-counter/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dictionary of next allowed time" time="O(1)" space="O(distinct messages)" >}}
<p><b>Idea.</b> nextOK[message] = last print time + 10. Print when the timestamp has reached it.</p>

<ol><li>timestamp &lt; nextOK[message] → false.</li><li>Else nextOK = timestamp + 10; true.</li></ol>

```swift
class Logger {
    private var nextOK: [String: Int] = [:]  // earliest next print
    func shouldPrintMessage(_ timestamp: Int,
                            _ message: String) -> Bool {
        if let t = nextOK[message], timestamp < t { return false }
        nextOK[message] = timestamp + 10
        return true
    }
}
```

<p class="dsa-note">Memory grows with every distinct message ever seen.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Queue + set of the last 10 seconds" time="O(1) amortised" space="O(messages in 10 s)" >}}
<p><b>Idea.</b> only messages printed in the last 10 seconds can block anything. Drop older entries from the front of a queue (and from the set), then check the set.</p>

<ol><li>Pop front while its time ≤ timestamp − 10; remove from the set.</li><li>In the set → false.</li><li>Else append, insert; true.</li></ol>

```swift
class Logger {
    private var q: [(time: Int, msg: String)] = [], head = 0
    private var recent: Set<String> = []  // printed in last 10 s
    func shouldPrintMessage(_ timestamp: Int,
                            _ message: String) -> Bool {
        while head < q.count && q[head].time <= timestamp - 10 {
            recent.remove(q[head].msg); head += 1
        }
        guard !recent.contains(message) else { return false }
        q.append((timestamp, message)); recent.insert(message)
        return true
    }
}
```

<p class="dsa-note">Bounded live memory; the head-index queue keeps old slots until you compact it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>nextOK before</th><th>Prints?</th><th>nextOK after</th></tr></thead><tbody><tr><td>(1, foo)</td><td></td><td>true</td><td>foo 11</td></tr><tr><td>(2, bar)</td><td></td><td>true</td><td>bar 12</td></tr><tr><td>(3, foo)</td><td>11</td><td>false</td><td></td></tr><tr><td>(8, bar)</td><td>12</td><td>false</td><td></td></tr><tr><td>(10, foo)</td><td>11</td><td>false</td><td></td></tr><tr class="hit"><td>(11, foo)</td><td>11</td><td>true</td><td>foo 21 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Dictionary</td><td>O(1)</td><td>O(all messages)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Queue + set</td><td>O(1) amortised</td><td>O(last 10 s)</td><td>Bounded memory</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Allow once per T seconds per key" → <b>key → next allowed time</b>; bound memory with a time-window queue.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Exactly 10 s later is allowed · same timestamp, different messages · huge gaps.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/design-hit-counter/">#362 Design Hit Counter</a> · <a href="/notes/dsa/queues/number-of-recent-calls/">#933 Number of Recent Calls</a> · #1797 Design Authentication Manager</p></div><div class="tk hue-green"><span class="num">In one line</span><p>if t &lt; nextOK[m] → false; else nextOK[m] = t + 10, true.</p></div></div>
