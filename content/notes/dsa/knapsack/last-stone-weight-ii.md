---
{
 "title": "Last Stone Weight II",
 "lc": 1049,
 "difficulty": "Medium",
 "tags": [
  "0/1 knapsack",
  "Subset sum"
 ],
 "chapter": "Knapsack",
 "chapterNum": "27",
 "chapterSlug": "knapsack",
 "hue": "coral",
 "subtopic": "0/1 knapsack",
 "weight": 3,
 "technique": "Smash results = two groups; minimise their difference",
 "description": "Smashing stones x ≤ y leaves y − x (or nothing if equal). Smash in any order until at most one stone is left. Return the smallest possible weight of that l",
 "problem": [
  "Smashing stones x ≤ y leaves y − x (or nothing if equal). Smash in any order until at most one stone is left. Return the smallest possible weight of that last stone.",
  "Every smashing order amounts to giving each stone a + or − sign, so the result is |sum(A) − sum(B)| for some split into groups A and B. Minimise it: find the reachable subset sum closest to total / 2 from below."
 ],
 "constraints": [
  "1 ≤ n ≤ 30; 1 ≤ stones[i] ≤ 100."
 ],
 "example": "[2, 7, 4, 1, 8, 1] → 1\n[31, 26, 33, 21, 40] → 5",
 "exampleNote": "First: {2, 4, 1, 4…} split 11 vs 12 → 1.",
 "approachCount": 2,
 "best": {
  "time": "O(n · total)",
  "space": "O(total)"
 },
 "prev": {
  "title": "Target Sum",
  "url": "/notes/dsa/knapsack/target-sum/"
 },
 "next": {
  "title": "Ones and Zeroes",
  "url": "/notes/dsa/knapsack/ones-and-zeroes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set of reachable signed sums" time="O(n · total)" space="O(total)" >}}
<p><b>Idea.</b> track every value Σ ±stone after each stone. The answer is the smallest absolute value.</p>

<ol><li>sums = {0}.</li><li>For each x: sums = {s + x} ∪ {s − x}.</li><li>Return min |s|.</li></ol>

```swift
func lastStoneWeightII(_ stones: [Int]) -> Int {
    var sums: Set<Int> = [0]
    for x in stones {
        sums = Set(sums.flatMap { [$0 + x, $0 - x] })
    }
    return sums.map(abs).min()!
}
```

<p class="dsa-note">Direct model of the sign view.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Best subset sum ≤ total / 2" time="O(n · total)" space="O(total)" >}}
<p><b>Idea.</b> if one group sums to s ≤ total / 2, the result is total − 2s. Make s as large as possible: boolean 0/1 knapsack up to half.</p>

<ol><li>half = total / 2; dp[0] = true.</li><li>Backwards fill for each stone.</li><li>Largest reachable s → total − 2s.</li></ol>

```swift
func lastStoneWeightII(_ stones: [Int]) -> Int {
    let total = stones.reduce(0, +), half = total / 2
    var dp = [Bool](repeating: false, count: half + 1)
    dp[0] = true
    for x in stones where x <= half {
        for j in stride(from: half, through: x, by: -1) {
            dp[j] = dp[j] || dp[j - x]
        }
    }
    let s = (0...half).last { dp[$0] }!  // largest sum ≤ half
    return total - 2 * s
}
```

<p class="dsa-note">Same table as Partition Equal Subset Sum.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[2, 7, 4, 1, 8, 1], total 23, half 11 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>After</th><th>Reachable sums ≤ 11</th></tr></thead><tbody><tr><td>2</td><td>0 2</td></tr><tr><td>7</td><td>0 2 7 9</td></tr><tr><td>4</td><td>0 2 4 6 7 9 11</td></tr><tr><td>1, 8, 1</td><td>… 11 still the largest</td></tr><tr class="hit"><td>answer</td><td>23 − 2 · 11 = 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Signed sums set</td><td>O(n·total)</td><td>O(total)</td><td>Direct model</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Subset ≤ half</td><td>O(n·total)</td><td>O(total)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Repeated pairwise subtraction / <b>minimum difference</b> of two groups → subset sum closest to half.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One stone → itself · all equal pairs → 0 · odd total → at least 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/partition-equal-subset-sum/">#416 Partition Equal Subset Sum</a> · <a href="/notes/dsa/knapsack/target-sum/">#494 Target Sum</a> · <a href="/notes/dsa/heaps-and-priority-queues/last-stone-weight/">#1046 Last Stone Weight</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>best s ≤ total / 2 reachable; answer total − 2s.</p></div></div>
