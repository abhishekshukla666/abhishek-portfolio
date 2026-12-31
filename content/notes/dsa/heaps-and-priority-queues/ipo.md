---
{
 "title": "IPO",
 "lc": 502,
 "difficulty": "Hard",
 "tags": [
  "Greedy",
  "Sort + max-heap"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Two heaps",
 "weight": 8,
 "technique": "Unlock projects by capital; always take the best unlocked profit",
 "description": "You start with capital w and can finish at most k distinct projects. Project i needs capital[i] to start and adds profits[i] to your capital. Return the fi",
 "problem": [
  "You start with capital w and can finish at most k distinct projects. Project i needs capital[i] to start and adds profits[i] to your capital. Return the final capital.",
  "Capital never goes down, so a project you can afford now stays affordable. Each round, unlock everything within budget into a max-heap of profits and take the best one."
 ],
 "constraints": [
  "1 ≤ k ≤ 10⁵; 1 ≤ n ≤ 10⁵; 0 ≤ profits[i] ≤ 10⁴; 0 ≤ capital[i] ≤ 10⁹."
 ],
 "example": "k = 2, w = 0\nprofits = [1, 2, 3]\ncapital = [0, 1, 1] → 4",
 "exampleNote": "Take project 0 (w = 1), then project 2 (w = 4).",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Sliding Window Median",
  "url": "/notes/dsa/heaps-and-priority-queues/sliding-window-median/"
 },
 "next": {
  "title": "Kth Smallest Element in a Sorted Matrix",
  "url": "/notes/dsa/heaps-and-priority-queues/kth-smallest-element-in-a-sorted-matrix/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Each round, scan for the best affordable project" time="O(k · n)" space="O(n)" >}}
<p><b>Idea.</b> every round, look through all unused projects you can afford and take the most profitable.</p>

<ol><li>Repeat k times: best = max profit with capital ≤ w, unused.</li><li>None → stop.</li><li>w += profit; mark used.</li></ol>

```swift
func findMaximizedCapital(
    _ k: Int, _ w: Int, _ profits: [Int], _ capital: [Int]
) -> Int {
    var w = w
    var used = [Bool](repeating: false, count: profits.count)
    for _ in 0..<k {
        var best = -1
        for i in profits.indices
        where !used[i] && capital[i] <= w {
            if best < 0 || profits[i] > profits[best] { best = i }
        }
        if best < 0 { break }  // nothing affordable
        used[best] = true
        w += profits[best]
    }
    return w
}
```

<p class="dsa-note">Rescans the same projects every round.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort by capital + max-heap of unlocked profits" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> walk the projects in order of capital with a pointer; everything within budget goes into the heap once. Pop the biggest profit each round.</p>

<ol><li>Sort indices by capital.</li><li>Round: push profits while capital[order[j]] ≤ w.</li><li>Heap empty → stop; else w += pop.</li></ol>

```swift
func findMaximizedCapital(
    _ k: Int, _ w: Int, _ profits: [Int], _ capital: [Int]
) -> Int {
    let order = capital.indices.sorted { capital[$0] < capital[$1] }
    var h = Heap<Int>(by: >)  // profits we can afford
    var w = w, j = 0
    for _ in 0..<k {
        while j < order.count && capital[order[j]] <= w {
            h.push(profits[order[j]]); j += 1
        }
        guard let p = h.pop() else { break }  // stuck
        w += p
    }
    return w
}
```

<p class="dsa-note">Each project enters and leaves the heap at most once.</p><p class="dsa-why"><b>Why greedy is safe:</b> taking the largest affordable profit gives the most capital after this round, and more capital only unlocks more projects. No other choice can leave you better placed for the next round.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Round</th><th>w before</th><th>Unlocked → heap</th><th>Take</th><th>w after</th></tr></thead><tbody><tr><td>1</td><td>0</td><td>p0 = 1</td><td>1</td><td>1</td></tr><tr class="hit"><td>2</td><td>1</td><td>p1 = 2, p2 = 3</td><td>3</td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan each round</td><td>O(k · n)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + max-heap</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Resources unlock options over time and you pick the best unlocked one → <b>sort by requirement + max-heap of value</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Nothing affordable at the start · k larger than n · zero profits.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/maximum-performance-of-a-team/">#1383 Maximum Performance of a Team</a> · <a href="/notes/dsa/heaps-and-priority-queues/minimum-cost-to-hire-k-workers/">#857 Minimum Cost to Hire K Workers</a> · #630 Course Schedule III</p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by capital; each round push affordable profits; w += maxHeap.pop() or stop.</p></div></div>
