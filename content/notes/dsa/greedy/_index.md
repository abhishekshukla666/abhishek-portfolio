---
{
 "title": "Greedy",
 "layout": "dsa-chapter",
 "chapterNum": "21",
 "hue": "green",
 "lead": "A greedy algorithm makes the best-looking local choice and never revisits it. It is right only when an exchange argument holds: any optimal answer can be changed, step by step, into the greedy one without getting worse. The usual shapes are sorting and matching, tracking the farthest reach, a running balance that resets, and a local choice at each position.",
 "subtopics": [
  {
   "name": "Sort and match",
   "id": "sort-and-match",
   "count": 4
  },
  {
   "name": "Reachability",
   "id": "reachability",
   "count": 3
  },
  {
   "name": "Running balance and grouping",
   "id": "running-balance-and-grouping",
   "count": 3
  },
  {
   "name": "Local choice",
   "id": "local-choice",
   "count": 3
  },
  {
   "name": "Hard greedy",
   "id": "hard-greedy",
   "count": 3
  }
 ],
 "count": 16,
 "description": "A greedy algorithm makes the best-looking local choice and never revisits it. It is right only when an exchange argument holds: any optimal answer can be c",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Sort and match" id="sort-and-match" ids="assign-cookies,apple-redistribution-into-boxes,most-profit-assigning-work,queue-reconstruction-by-height" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>pair items with needs, take the biggest or best first, or place items in an order where earlier ones are not disturbed.</p></div><div><span class="t-label">Core move</span><p>sort one or both sides so the greedy pairing is a single sweep.</p></div></div>

```swift {title="Template"}
let a = items.sorted(), b = needs.sorted()
var j = 0
for x in a where j < b.count && x >= b[j] {
    j += 1                       // x covers need j
}
```
{{< /pattern >}}

{{< pattern n="2" name="Reachability" id="reachability" ids="jump-game,jump-game-ii,jump-game-vii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>jumps along an array: can you reach the end, how few jumps, or reach from a sliding range.</p></div><div><span class="t-label">Core move</span><p>reachable indices form a range; track the farthest index (or BFS levels as ranges).</p></div></div>

```swift {title="Template"}
var far = 0
for i in nums.indices {
    if i > far { return false }
    far = max(far, i + nums[i])
}
return true
```
{{< /pattern >}}

{{< pattern n="3" name="Running balance and grouping" id="running-balance-and-grouping" ids="gas-station,split-array-into-consecutive-subsequences,avoid-flood-in-the-city" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a balance that must stay non-negative, or items that must join groups as they arrive.</p></div><div><span class="t-label">Core move</span><p>one pass; reset the candidate when the balance fails, or attach each item to a waiting group before starting a new one.</p></div></div>

```swift {title="Template"}
var total = 0, tank = 0, start = 0
for i in a.indices {
    total += a[i]; tank += a[i]
    if tank < 0 { start = i + 1; tank = 0 }
}
return total >= 0 ? start : -1
```
{{< /pattern >}}

{{< pattern n="4" name="Local choice" id="local-choice" ids="maximum-swap,maximum-matrix-sum,maximum-score-from-removing-substrings" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>one swap, sign flips in pairs, or removals of pairs with different values.</p></div><div><span class="t-label">Core move</span><p>find the single choice that dominates: the leftmost improvable digit, the parity of negatives, the valuable pair first.</p></div></div>

```swift {title="Template"}
// best single improvement, found by one scan
var best = -1
for i in stride(from: n - 1, through: 0, by: -1) {
    if improves(i) { best = i }  // leftmost wins
}
```
{{< /pattern >}}

{{< pattern n="5" name="Hard greedy" id="hard-greedy" ids="candy,minimum-number-of-refueling-stops,set-intersection-size-at-least-two" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>constraints from both sides, choices you can postpone, or covering intervals with points.</p></div><div><span class="t-label">Core move</span><p>two passes combined with max, a max-heap of options already passed, or points placed as far right as possible.</p></div></div>

```swift {title="Template"}
var h = Heap<Int> { $0 > $1 }
while reach < target {
    while i < n && pos[i] <= reach { h.push(f[i]); i += 1 }
    guard let x = h.pop() else { return -1 }
    reach += x; stops += 1
}
```
{{< /pattern >}}
