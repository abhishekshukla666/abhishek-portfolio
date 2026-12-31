---
{
 "title": "Partition to K Equal Sum Subsets",
 "lc": 698,
 "difficulty": "Medium",
 "tags": [
  "Bitmask DP",
  "Backtracking"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Bitmask DP",
 "weight": 6,
 "technique": "dp[mask] = fill of the bucket being built",
 "description": "Can nums be split into k non-empty subsets with equal sums?",
 "problem": [
  "Can <code>nums</code> be split into k non-empty subsets with equal sums?",
  "Each subset must sum to target = total / k. Fill buckets one after another: if the numbers in mask can fill whole buckets plus a partial one, all that matters is how full the partial bucket is, <code>sum(mask) % target</code>. So one value per mask is enough."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 16; 1 ≤ nums[i] ≤ 10⁴; each value appears at most 4 times."
 ],
 "example": "nums = [4, 3, 2, 3, 5, 2, 1], k = 4 → true\nnums = [1, 2, 3, 4], k = 3 → false",
 "exampleNote": "First: (5), (1, 4), (2, 3), (2, 3).",
 "approachCount": 2,
 "best": {
  "time": "O(2ⁿ · n)",
  "space": "O(2ⁿ)"
 },
 "prev": {
  "title": "Sum of Distances in Tree",
  "url": "/notes/dsa/advanced-dp/sum-of-distances-in-tree/"
 },
 "next": {
  "title": "Minimum Number of Work Sessions to Finish the Tasks",
  "url": "/notes/dsa/advanced-dp/minimum-number-of-work-sessions-to-finish-the-tasks/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking into k buckets" time="O(kⁿ) worst, fast with pruning" space="O(n + k)" >}}
<p><b>Idea.</b> place numbers, largest first, into buckets that still have room. If a number fails in an empty bucket, it fails in every empty bucket.</p>

<ol><li>Sort descending; any number &gt; target → false.</li><li>place(i): try each bucket with room.</li><li>Undo; stop trying once an empty bucket failed.</li></ol>

```swift
func canPartitionKSubsets(_ nums: [Int], _ k: Int) -> Bool {
    let total = nums.reduce(0, +)
    if total % k != 0 { return false }
    let target = total / k, a = nums.sorted(by: >)
    if a[0] > target { return false }
    var bucket = [Int](repeating: 0, count: k)
    func place(_ i: Int) -> Bool {
        if i == a.count { return true }
        for b in 0..<k where bucket[b] + a[i] <= target {
            bucket[b] += a[i]
            if place(i + 1) { return true }
            bucket[b] -= a[i]
            if bucket[b] == 0 { break }  // empty buckets are alike
        }
        return false
    }
    return place(0)
}
```

<p class="dsa-note">Largest first fails early; the empty-bucket break removes symmetric work.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bitmask DP on the current bucket's fill" time="O(2ⁿ · n)" space="O(2ⁿ)" >}}
<p><b>Idea.</b> fill[mask] = how full the current bucket is after using mask, or −1 if mask can't be arranged. Adding number i is allowed if it fits in the current bucket.</p>

<ol><li>fill[0] = 0.</li><li>For reachable mask and unused i with fill + nums[i] ≤ target: fill[mask | bit] = (fill + nums[i]) % target.</li><li>Answer: fill[all] == 0.</li></ol>

```swift
func canPartitionKSubsets(_ nums: [Int], _ k: Int) -> Bool {
    let total = nums.reduce(0, +), n = nums.count
    if total % k != 0 { return false }
    let target = total / k
    // fill of the bucket being built; -1 = mask impossible
    var fill = [Int](repeating: -1, count: 1 << n)
    fill[0] = 0
    for mask in 0..<(1 << n) where fill[mask] >= 0 {
        for i in 0..<n where mask & (1 << i) == 0
            && fill[mask] + nums[i] <= target {
            fill[mask | (1 << i)] = (fill[mask] + nums[i]) % target
        }
    }
    return fill[(1 << n) - 1] == 0
}
```

<p class="dsa-note">Masks only grow, so increasing order visits each before its supersets.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 2, 3, 4], k = 2 (target 5) · approach 2, selected masks</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>mask (items)</th><th>fill</th><th>Add</th><th>New mask → fill</th></tr></thead><tbody><tr><td>{}</td><td class=mono>0</td><td class=mono>4</td><td class=mono>{4} → 4</td></tr><tr><td>{4}</td><td class=mono>4</td><td class=mono>1</td><td class=mono>{1,4} → 0 (bucket done)</td></tr><tr><td>{1,4}</td><td class=mono>0</td><td class=mono>2</td><td class=mono>{1,2,4} → 2</td></tr><tr class="hit"><td>{1,2,4}</td><td class=mono>2</td><td class=mono>3</td><td class=mono>all → 0 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking</td><td>O(kⁿ) worst</td><td>O(n + k)</td><td>Usually fast</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bitmask DP</td><td>O(2ⁿ·n)</td><td>O(2ⁿ)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Split up to ~16 items into <b>groups with a fixed sum</b> → bitmask over used items; store only the current group's fill.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>total % k ≠ 0 → false · an item bigger than target → false · k = 1 → true.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/partition-equal-subset-sum/">#416 Partition Equal Subset Sum</a> · #473 Matchsticks to Square · <a href="/notes/dsa/advanced-dp/minimum-number-of-work-sessions-to-finish-the-tasks/">#1986 Minimum Number of Work Sessions to Finish the Tasks</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>fill[0] = 0; add i if fill + nums[i] ≤ target; new fill = (fill + nums[i]) % target; answer fill[all] == 0.</p></div></div>
