---
{
 "title": "Maximum Performance of a Team",
 "lc": 1383,
 "difficulty": "Hard",
 "tags": [
  "Sort + min-heap",
  "Greedy"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Greedy + heap scheduling",
 "weight": 20,
 "technique": "Fix the minimum efficiency; keep the k fastest so far",
 "description": "Pick at most k engineers. A team's performance is (sum of speeds) × (minimum efficiency). Return the maximum performance modulo 10⁹ + 7.",
 "problem": [
  "Pick at most k engineers. A team's performance is (sum of speeds) × (minimum efficiency). Return the maximum performance modulo 10⁹ + 7.",
  "Try each engineer as the one with the lowest efficiency. Everyone allowed alongside them has efficiency ≥ theirs, and from those you want the fastest. Sorting by efficiency descending makes \"allowed\" a growing prefix."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵; speed up to 10⁵; efficiency up to 10⁸.",
  "Maximise first, then take the modulo (the product fits Int)."
 ],
 "example": "speed = [2, 10, 3, 1, 5, 8]\neff   = [5, 4, 3, 9, 7, 2]\nk = 2 → 60\nk = 3 → 68",
 "exampleNote": "k = 2: engineers 1 and 4, (10 + 5) × min(4, 7) = 60.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Furthest Building You Can Reach",
  "url": "/notes/dsa/heaps-and-priority-queues/furthest-building-you-can-reach/"
 },
 "next": {
  "title": "Minimum Cost to Hire K Workers",
  "url": "/notes/dsa/heaps-and-priority-queues/minimum-cost-to-hire-k-workers/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Each engineer as the minimum, sort the rest" time="O(n² log n)" space="O(n)" >}}
<p><b>Idea.</b> for engineer i as the minimum, take i plus the k − 1 fastest among those with efficiency ≥ theirs.</p>

<ol><li>Filter efficiency ≥ e[i], excluding i.</li><li>Sort speeds descending; take k − 1.</li><li>(speed[i] + sum) × e[i]; keep the best.</li></ol>

```swift
func maxPerformance(_ n: Int, _ speed: [Int],
                    _ efficiency: [Int], _ k: Int) -> Int {
    var best = 0
    for i in 0..<n {  // i has the team's minimum efficiency
        let others = (0..<n).filter {
            $0 != i && efficiency[$0] >= efficiency[i]
        }.map { speed[$0] }.sorted(by: >)
        let total = speed[i] + others.prefix(k - 1).reduce(0, +)
        best = max(best, total * efficiency[i])
    }
    return best % 1_000_000_007
}
```

<p class="dsa-note">Teams smaller than k are covered because prefix(k − 1) takes what exists.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort by efficiency desc + min-heap of k speeds" time="O(n log n)" space="O(k)" >}}
<p><b>Idea.</b> walk engineers from most to least efficient. The current one has the lowest efficiency so far. Keep the k fastest seen in a min-heap with a running sum; evict the slowest when over k.</p>

<ol><li>Sort indices by efficiency descending.</li><li>Push speed; sum += speed; count &gt; k → sum −= pop.</li><li>best = max(best, sum × efficiency[i]).</li></ol>

```swift
func maxPerformance(_ n: Int, _ speed: [Int],
                    _ efficiency: [Int], _ k: Int) -> Int {
    let order = (0..<n).sorted { efficiency[$0] > efficiency[$1] }
    var h = Heap<Int>(by: <)  // team speeds, slowest on top
    var sum = 0, best = 0
    for i in order {
        h.push(speed[i]); sum += speed[i]
        if h.count > k { sum -= h.pop()! }  // drop the slowest
        best = max(best, sum * efficiency[i])
    }
    return best % 1_000_000_007
}
```

<p class="dsa-note">If the newcomer itself gets evicted, the value computed is only an underestimate of a team already counted.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example, k = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Engineer (s, e)</th><th>Heap</th><th>sum</th><th>sum × e</th><th>Best</th></tr></thead><tbody><tr><td>3 (1, 9)</td><td>1</td><td>1</td><td>9</td><td>9</td></tr><tr><td>4 (5, 7)</td><td>1 5</td><td>6</td><td>42</td><td>42</td></tr><tr><td>0 (2, 5)</td><td>2 5 (drop 1)</td><td>7</td><td>35</td><td>42</td></tr><tr class="hit"><td>1 (10, 4)</td><td>5 10 (drop 2)</td><td>15</td><td>60</td><td>60</td></tr><tr><td>2 (3, 3)</td><td>5 10 (drop 3)</td><td>15</td><td>45</td><td>60</td></tr><tr><td>5 (8, 2)</td><td>8 10 (drop 5)</td><td>18</td><td>36</td><td>60 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Each as minimum</td><td>O(n² log n)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + heap</td><td>O(n log n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Score = (sum of one attribute) × (min of another), pick ≤ k → <b>sort by the min attribute desc + min-heap of size k</b> on the sum attribute.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 → max of speed × efficiency · equal efficiencies · modulo only at the end.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/minimum-cost-to-hire-k-workers/">#857 Minimum Cost to Hire K Workers</a> · #2542 Maximum Subsequence Score · <a href="/notes/dsa/heaps-and-priority-queues/ipo/">#502 IPO</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by efficiency desc; push speed, sum; over k → pop slowest; best = max(sum × e).</p></div></div>
