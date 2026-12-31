---
{
 "title": "Minimum Cost to Hire K Workers",
 "lc": 857,
 "difficulty": "Hard",
 "tags": [
  "Sort + max-heap",
  "Greedy",
  "Ratios"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Greedy + heap scheduling",
 "weight": 21,
 "technique": "The highest wage/quality ratio sets everyone's pay rate",
 "description": "Hire exactly k workers. Pay is proportional to quality within the group, and nobody may get less than their minimum wage. Return the least total cost.",
 "problem": [
  "Hire exactly k workers. Pay is proportional to quality within the group, and nobody may get less than their minimum wage. Return the least total cost.",
  "In a group, everyone is paid r × quality where r is the largest wage/quality ratio in the group (the \"captain\"). Cost = r × (sum of qualities). Fix the captain by walking ratios in increasing order and keep the k smallest qualities seen."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁴; quality and wage up to 10⁴.",
  "Answers within 10⁻⁵ are accepted."
 ],
 "example": "quality = [10, 20, 5]\nwage    = [70, 50, 30], k = 2\n→ 105.0",
 "exampleNote": "Hire 0 and 2: ratio 7 → 70 + 35.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Maximum Performance of a Team",
  "url": "/notes/dsa/heaps-and-priority-queues/maximum-performance-of-a-team/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Each worker as captain" time="O(n² log n)" space="O(n)" >}}
<p><b>Idea.</b> for captain c with ratio r, anyone with ratio ≤ r can join at rate r. Take the k smallest qualities among them.</p>

<ol><li>r = wage[c] / quality[c].</li><li>Qualities of workers with ratio ≤ r, sorted.</li><li>At least k → r × (sum of the first k); keep the minimum.</li></ol>

```swift
func mincostToHireWorkers(_ quality: [Int], _ wage: [Int],
                          _ k: Int) -> Double {
    let n = quality.count
    let ratio = (0..<n).map { Double(wage[$0]) / Double(quality[$0]) }
    var best = Double.infinity
    for c in 0..<n {
        let qs = (0..<n).filter { ratio[$0] <= ratio[c] }
            .map { quality[$0] }.sorted()
        guard qs.count >= k else { continue }
        best = min(best, ratio[c] * Double(qs.prefix(k).reduce(0, +)))
    }
    return best
}
```

<p class="dsa-note">If the captain isn't among the k picked, a cheaper captain covers that group anyway.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort by ratio + max-heap of qualities" time="O(n log n)" space="O(k)" >}}
<p><b>Idea.</b> walk workers by increasing ratio; the current one is the captain. Keep the k smallest qualities so far in a max-heap with a running sum; with exactly k, cost = ratio × sum.</p>

<ol><li>Sort by wage/quality (cross-multiply to avoid division).</li><li>Push quality; sum += q; over k → sum −= pop (largest).</li><li>count == k → best = min(best, ratio × sum).</li></ol>

```swift
func mincostToHireWorkers(_ quality: [Int], _ wage: [Int],
                          _ k: Int) -> Double {
    let order = quality.indices.sorted {  // by wage / quality
        wage[$0] * quality[$1] < wage[$1] * quality[$0]
    }
    var h = Heap<Int>(by: >)  // group qualities, largest on top
    var sumQ = 0, best = Double.infinity
    for i in order {
        h.push(quality[i]); sumQ += quality[i]
        if h.count > k { sumQ -= h.pop()! }
        if h.count == k {
            let r = Double(wage[i]) / Double(quality[i])
            best = min(best, r * Double(sumQ))
        }
    }
    return best
}
```

<p class="dsa-note">The same pattern as #1383, with min and max swapped.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Worker (q, ratio)</th><th>Heap</th><th>sumQ</th><th>Cost</th><th>Best</th></tr></thead><tbody><tr><td>1 (20, 2.5)</td><td>20</td><td>20</td><td></td><td></td></tr><tr><td>2 (5, 6)</td><td>20 5</td><td>25</td><td>6 × 25 = 150</td><td>150</td></tr><tr class="hit"><td>0 (10, 7)</td><td>10 5 (drop 20)</td><td>15</td><td>7 × 15 = 105</td><td>105 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Each as captain</td><td>O(n² log n)</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + max-heap</td><td>O(n log n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Cost = (max of one value) × (sum of another) over exactly k → <b>sort by the max value + max-heap</b> keeping the smallest sums.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 → the cheapest single wage · equal ratios · k = n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/maximum-performance-of-a-team/">#1383 Maximum Performance of a Team</a> · #2542 Maximum Subsequence Score · <a href="/notes/dsa/heaps-and-priority-queues/ipo/">#502 IPO</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by wage/quality; push quality; over k → pop largest; at k → best = min(ratio × sumQ).</p></div></div>
