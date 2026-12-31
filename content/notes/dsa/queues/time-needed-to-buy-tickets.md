---
{
 "title": "Time Needed to Buy Tickets",
 "lc": 2073,
 "difficulty": "Easy",
 "tags": [
  "Queue",
  "Simulation",
  "Counting"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Queue simulation and design",
 "weight": 3,
 "technique": "People ahead buy up to t[k], behind up to t[k] − 1",
 "description": "People in a line want tickets[i] tickets. Each second, the front person buys one and, if they want more, goes to the back. Return when person k finishes.",
 "problem": [
  "People in a line want tickets[i] tickets. Each second, the front person buys one and, if they want more, goes to the back. Return when person k finishes.",
  "By the time k buys their last ticket, everyone ahead of k has had t[k] turns and everyone behind has had t[k] − 1, each capped at what they wanted."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; 1 ≤ tickets[i] ≤ 100."
 ],
 "example": "[2, 3, 2], k = 2 → 6\n[5, 1, 1, 1], k = 0 → 8",
 "exampleNote": "In the second, the three 1s leave early.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Moving Average from Data Stream",
  "url": "/notes/dsa/queues/moving-average-from-data-stream/"
 },
 "next": {
  "title": "Reveal Cards In Increasing Order",
  "url": "/notes/dsa/queues/reveal-cards-in-increasing-order/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Simulate the line" time="O(n · t[k])" space="O(n)" >}}
<p><b>Idea.</b> go around the line, giving one ticket per turn to anyone who still needs one, until k is done.</p>

<ol><li>Loop over people with tickets left.</li><li>One ticket each; time += 1.</li><li>Stop when k reaches 0.</li></ol>

```swift
func timeRequiredToBuy(_ tickets: [Int], _ k: Int) -> Int {
    var t = tickets, time = 0
    while true {
        for i in t.indices where t[i] > 0 {
            t[i] -= 1; time += 1
            if i == k && t[i] == 0 { return time }
        }
    }
}
```

<p class="dsa-note">Walking the array in rounds is the same as rotating a queue.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Count each person's turns" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> person i ≤ k buys min(t[i], t[k]) times before k finishes; person i &gt; k buys min(t[i], t[k] − 1).</p>

<ol><li>Sum the capped counts.</li></ol>

```swift
func timeRequiredToBuy(_ tickets: [Int], _ k: Int) -> Int {
    tickets.indices.reduce(0) { total, i in
        let cap = i <= k ? tickets[k] : tickets[k] - 1
        return total + min(tickets[i], cap)
    }
}
```

<p class="dsa-note">No simulation at all.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[5, 1, 1, 1]</code>, k = 0 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>t[i]</th><th>cap</th><th>Adds</th></tr></thead><tbody><tr><td>0</td><td>5</td><td>5</td><td>5</td></tr><tr><td>1</td><td>1</td><td>4</td><td>1</td></tr><tr><td>2</td><td>1</td><td>4</td><td>1</td></tr><tr class="hit"><td>3</td><td>1</td><td>4</td><td>1 → 8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Simulate</td><td>O(n · t[k])</td><td>O(n)</td><td>Literal</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Count turns</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Round-robin queue, "when does X finish?" → count <b>how many turns each person gets</b> before X's last.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k first or last · t[k] = 1 · everyone wants 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/find-the-winner-of-the-circular-game/">#1823 Find the Winner of the Circular Game</a> · <a href="/notes/dsa/queues/reveal-cards-in-increasing-order/">#950 Reveal Cards In Increasing Order</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Σ min(t[i], i ≤ k ? t[k] : t[k] − 1).</p></div></div>
