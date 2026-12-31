---
{
 "title": "Most Profit Assigning Work",
 "lc": 826,
 "difficulty": "Medium",
 "tags": [
  "Sorting",
  "Two pointers",
  "Prefix max"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Sort and match",
 "weight": 3,
 "technique": "Best profit among jobs I can do, as ability grows",
 "description": "Job i has difficulty[i] and profit[i]. Each worker can do one job with difficulty at most their ability; jobs can be done many times. Return the most total",
 "problem": [
  "Job i has <code>difficulty[i]</code> and <code>profit[i]</code>. Each worker can do one job with difficulty at most their ability; jobs can be done many times. Return the most total profit.",
  "Each worker independently takes the most profitable job they can do. So the question per worker is \"best profit among jobs with difficulty ≤ ability\". That best value only grows as ability grows: sort both and sweep once."
 ],
 "constraints": [
  "1 ≤ n, m ≤ 10⁴; 1 ≤ difficulty, profit, ability ≤ 10⁵."
 ],
 "example": "difficulty = [2, 4, 6, 8, 10], profit = [10, 20, 30, 40, 50]\nworker = [4, 5, 6, 7] → 100",
 "exampleNote": "Workers earn 20, 20, 30, 30.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n + m log m)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Apple Redistribution into Boxes",
  "url": "/notes/dsa/greedy/apple-redistribution-into-boxes/"
 },
 "next": {
  "title": "Queue Reconstruction by Height",
  "url": "/notes/dsa/greedy/queue-reconstruction-by-height/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan every job per worker" time="O(n · m)" space="O(1)" >}}
<p><b>Idea.</b> for each worker, the maximum profit over jobs they are able to do.</p>

<ol><li>For each worker: max profit with difficulty ≤ ability (0 if none).</li><li>Sum them.</li></ol>

```swift
func maxProfitAssignment(_ difficulty: [Int], _ profit: [Int],
                         _ worker: [Int]) -> Int {
    var total = 0
    for w in worker {
        var best = 0
        for j in difficulty.indices where difficulty[j] <= w {
            best = max(best, profit[j])
        }
        total += best
    }
    return total
}
```

<p class="dsa-note">10⁸ checks at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Best profit per difficulty, prefix maximum" time="O(n + m + D)" space="O(D)" >}}
<p><b>Idea.</b> <code>best[d]</code> = most profit for a job of difficulty exactly d; a running maximum turns it into "at most d".</p>

<ol><li>D = largest difficulty or ability.</li><li>best[d] = max profit at difficulty d; then best[d] = max(best[d], best[d − 1]).</li><li>Sum best[ability].</li></ol>

```swift
func maxProfitAssignment(_ difficulty: [Int], _ profit: [Int],
                         _ worker: [Int]) -> Int {
    let D = max(difficulty.max()!, worker.max()!)
    var best = [Int](repeating: 0, count: D + 1)
    for (d, p) in zip(difficulty, profit) { best[d] = max(best[d], p) }
    for d in stride(from: 1, through: D, by: 1) {
        best[d] = max(best[d], best[d - 1])   // at most d
    }
    return worker.reduce(0) { $0 + best[$1] }
}
```

<p class="dsa-note">Trades sorting for an array of size 10⁵.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort jobs and workers, one sweep" time="O(n log n + m log m)" space="O(n)" >}}
<p><b>Idea.</b> visit workers from weakest to strongest. Each new worker unlocks the jobs up to their ability; keep the best profit unlocked so far.</p>

<ol><li>Sort jobs by difficulty, workers by ability.</li><li>Pointer i over jobs: while jobs[i].difficulty ≤ ability, update best.</li><li>Add best for this worker.</li></ol>

```swift
func maxProfitAssignment(_ difficulty: [Int], _ profit: [Int],
                         _ worker: [Int]) -> Int {
    let jobs = zip(difficulty, profit).sorted { $0.0 < $1.0 }
    var i = 0, best = 0, total = 0
    for w in worker.sorted() {
        while i < jobs.count && jobs[i].0 <= w {
            best = max(best, jobs[i].1); i += 1
        }
        total += best                   // best job this worker can do
    }
    return total
}
```

<p class="dsa-note">Independent of the value range.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">jobs (2,10) (4,20) (6,30) (8,40) (10,50) · workers [4, 5, 6, 7] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Worker</th><th>Jobs unlocked</th><th>best</th><th>total</th></tr></thead><tbody><tr><td>4</td><td>d 2, 4</td><td>20</td><td>20</td></tr><tr><td>5</td><td>—</td><td>20</td><td>40</td></tr><tr><td>6</td><td>d 6</td><td>30</td><td>70</td></tr><tr class="hit"><td>7</td><td>—</td><td>30</td><td>100 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan per worker</td><td>O(n·m)</td><td>O(1)</td><td>Tiny input</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix max</td><td>O(n + m + D)</td><td>O(D)</td><td>Small values</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + sweep</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Each person takes the <b>best option under their limit</b> → sort options and people, sweep with a running maximum.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>A worker weaker than every job → 0 · a harder job can pay less than an easier one (that's why it's a running max).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/greedy/assign-cookies/">#455 Assign Cookies</a> · #2070 Most Beautiful Item for Each Query · #1847 Closest Room</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort jobs and workers; unlock jobs ≤ ability, keep the best profit, add it per worker.</p></div></div>
