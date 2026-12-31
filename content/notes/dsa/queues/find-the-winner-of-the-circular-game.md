---
{
 "title": "Find the Winner of the Circular Game",
 "lc": 1823,
 "difficulty": "Medium",
 "tags": [
  "Josephus",
  "Queue",
  "Recurrence"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Queue simulation and design",
 "weight": 5,
 "technique": "w(m) = (w(m − 1) + k) % m",
 "description": "n friends sit in a circle, numbered 1…n. Counting k clockwise from the current friend (inclusive), the k-th one leaves; counting restarts from the next fri",
 "problem": [
  "n friends sit in a circle, numbered 1…n. Counting k clockwise from the current friend (inclusive), the k-th one leaves; counting restarts from the next friend. Return the last one left.",
  "This is the Josephus problem. After one removal, the game is the same game with m − 1 people, just renumbered by an offset of k."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 500.",
  "Follow-up: O(n) time, O(1) space."
 ],
 "example": "n = 5, k = 2 → 3\n  leave: 2, 4, 1, 5\nn = 6, k = 5 → 1",
 "exampleNote": "Counting includes the friend you start on.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Reveal Cards In Increasing Order",
  "url": "/notes/dsa/queues/reveal-cards-in-increasing-order/"
 },
 "next": {
  "title": "First Unique Number",
  "url": "/notes/dsa/queues/first-unique-number/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Remove from an array" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> keep the remaining friends; the next to leave is k − 1 places after the current index, wrapping.</p>

<ol><li>i = (i + k − 1) % count.</li><li>remove(at: i); the next count starts at i.</li></ol>

```swift
func findTheWinner(_ n: Int, _ k: Int) -> Int {
    var friends = Array(1...n), i = 0
    while friends.count > 1 {
        i = (i + k - 1) % friends.count
        friends.remove(at: i)  // the next round starts at i
    }
    return friends[0]
}
```

<p class="dsa-note">remove(at:) shifts the array.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Queue: pass k − 1 to the back, drop the k-th" time="O(n · k)" space="O(n · k)" >}}
<p><b>Idea.</b> the front of the queue is the current friend. Move k − 1 friends to the back, then the front leaves.</p>

<ol><li>Repeat k − 1 times: move front to back.</li><li>Pop the front.</li><li>Until one remains.</li></ol>

```swift
func findTheWinner(_ n: Int, _ k: Int) -> Int {
    var q = Array(1...n), head = 0
    while q.count - head > 1 {
        for _ in 0..<(k - 1) {  // they survive this count
            q.append(q[head]); head += 1
        }
        head += 1  // the k-th friend leaves
    }
    return q[head]
}
```

<p class="dsa-note">Direct, but the head-index queue grows by k each round.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Josephus recurrence" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> with 1 person the (0-based) winner is 0. Adding a person shifts everyone by k: w(m) = (w(m − 1) + k) % m.</p>

<ol><li>w = 0.</li><li>For m in 2…n: w = (w + k) % m.</li><li>Return w + 1.</li></ol>

```swift
func findTheWinner(_ n: Int, _ k: Int) -> Int {
    var winner = 0  // 0-based winner with one friend
    for m in stride(from: 2, through: n, by: 1) {
        winner = (winner + k) % m
    }
    return winner + 1
}
```

<p class="dsa-note">No simulation: just renumbering.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 5, k = 2 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>m</th><th>w = (w + k) % m</th></tr></thead><tbody><tr><td>1</td><td>0</td></tr><tr><td>2</td><td>(0 + 2) % 2 = 0</td></tr><tr><td>3</td><td>(0 + 2) % 3 = 2</td></tr><tr><td>4</td><td>(2 + 2) % 4 = 0</td></tr><tr class="hit"><td>5</td><td>(0 + 2) % 5 = 2 → friend 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array removal</td><td>O(n²)</td><td>O(n)</td><td>Literal</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Queue</td><td>O(n · k)</td><td>O(n · k)</td><td>Queue practice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Recurrence</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Elimination every k-th around a circle → <b>Josephus</b>: w = (w + k) % m.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · k = 1 (last friend wins) · k ≥ n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#390 Elimination Game · <a href="/notes/dsa/queues/reveal-cards-in-increasing-order/">#950 Reveal Cards In Increasing Order</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>w = 0; for m in 2…n: w = (w + k) % m; answer w + 1.</p></div></div>
