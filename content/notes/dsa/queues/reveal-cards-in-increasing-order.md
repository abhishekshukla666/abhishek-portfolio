---
{
 "title": "Reveal Cards In Increasing Order",
 "lc": 950,
 "difficulty": "Medium",
 "tags": [
  "Queue",
  "Simulation",
  "Sorting"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Queue simulation and design",
 "weight": 4,
 "technique": "Simulate the positions, not the cards",
 "description": "You reveal the top card, then move the next top card to the bottom, and repeat. Order the deck so that the revealed cards come out in increasing order.",
 "problem": [
  "You reveal the top card, then move the next top card to the bottom, and repeat. Order the deck so that the revealed cards come out in increasing order.",
  "Run the reveal process on positions 0…n − 1 instead of cards: the order positions are revealed in is where the 1st, 2nd, 3rd… smallest cards must go."
 ],
 "constraints": [
  "1 ≤ n ≤ 1000; values distinct."
 ],
 "example": "[17,13,11,2,3,5,7]\n→ [2,13,3,11,5,17,7]",
 "exampleNote": "Revealing that deck gives 2, 3, 5, 7, 11, 13, 17.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Time Needed to Buy Tickets",
  "url": "/notes/dsa/queues/time-needed-to-buy-tickets/"
 },
 "next": {
  "title": "Find the Winner of the Circular Game",
  "url": "/notes/dsa/queues/find-the-winner-of-the-circular-game/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Run the process backwards" time="O(n²) with arrays" space="O(n)" >}}
<p><b>Idea.</b> start from the end (largest card alone) and undo each step: move the bottom card back to the top, then put the next smaller card on top.</p>

<ol><li>Cards in decreasing order.</li><li>Move last → front (undo "to the bottom").</li><li>Insert the card at the front (undo "reveal").</li></ol>

```swift
func deckRevealedIncreasing(_ deck: [Int]) -> [Int] {
    var d: [Int] = []
    for card in deck.sorted(by: >) {
        if let last = d.popLast() {
            d.insert(last, at: 0)  // undo "move to the bottom"
        }
        d.insert(card, at: 0)  // undo "reveal"
    }
    return d
}
```

<p class="dsa-note">insert(at: 0) is O(n) on an Array; a real deque makes this O(n log n).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Queue of positions" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> a queue holds positions 0…n − 1. Each reveal takes the front position (it gets the next smallest card); then the next front position goes to the back.</p>

<ol><li>q = 0…n − 1.</li><li>For each card in sorted order: result[q.front] = card; pop.</li><li>If positions remain: move the front to the back.</li></ol>

```swift
func deckRevealedIncreasing(_ deck: [Int]) -> [Int] {
    var q = Array(deck.indices), head = 0  // positions
    var result = deck
    for card in deck.sorted() {
        result[q[head]] = card; head += 1  // reveal
        if head < q.count {  // next one to the bottom
            q.append(q[head]); head += 1
        }
    }
    return result
}
```

<p class="dsa-note">The simulation is exact; the sort dominates.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">4 cards <code>[a &lt; b &lt; c &lt; d]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Card</th><th>Position</th><th>Queue after</th></tr></thead><tbody><tr><td>a</td><td>0</td><td>2 3 1</td></tr><tr><td>b</td><td>2</td><td>1 3</td></tr><tr><td>c</td><td>1</td><td>3</td></tr><tr class="hit"><td>d</td><td>3</td><td>→ deck [a, c, b, d] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Reverse process</td><td>O(n²) arrays</td><td>O(n)</td><td>Neat idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Position queue</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Arrange so a fixed process outputs X" → <b>simulate the process on positions</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · n = 2 · already sorted input.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/queues/find-the-winner-of-the-circular-game/">#1823 Find the Winner of the Circular Game</a> · <a href="/notes/dsa/queues/time-needed-to-buy-tickets/">#2073 Time Needed to Buy Tickets</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>q = positions; for sorted cards: result[pop] = card; move the next front to the back.</p></div></div>
