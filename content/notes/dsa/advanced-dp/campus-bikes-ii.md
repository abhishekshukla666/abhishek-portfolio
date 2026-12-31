---
{
 "title": "Campus Bikes II",
 "lc": 1066,
 "difficulty": "Medium",
 "tags": [
  "Bitmask DP",
  "Assignment"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Bitmask DP",
 "weight": 9,
 "technique": "dp[bikes used]; the next worker is popcount(mask)",
 "description": "Assign each worker a different bike to minimise the total Manhattan distance. Return that total.",
 "problem": [
  "Assign each worker a different bike to minimise the total Manhattan distance. Return that total.",
  "Workers can be handled in a fixed order. If mask is the set of bikes already taken, then popcount(mask) workers are done and the next one is worker popcount(mask). So the state is just the mask."
 ],
 "constraints": [
  "1 ≤ workers ≤ bikes ≤ 10; coordinates in [0, 1000)."
 ],
 "example": "workers = [[0,0], [2,1]], bikes = [[1,2], [3,3]] → 6\nworkers = [[0,0], [1,1], [2,0]], bikes = [[1,0], [2,2], [2,1]] → 4",
 "exampleNote": "First: worker 0 → bike 0 (3), worker 1 → bike 1 (3).",
 "approachCount": 2,
 "best": {
  "time": "O(2ᵐ · m)",
  "space": "O(2ᵐ)"
 },
 "prev": {
  "title": "Fair Distribution of Cookies",
  "url": "/notes/dsa/advanced-dp/fair-distribution-of-cookies/"
 },
 "next": {
  "title": "Optimal Account Balancing",
  "url": "/notes/dsa/advanced-dp/optimal-account-balancing/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking over bikes" time="O(m! / (m − n)!)" space="O(m)" >}}
<p><b>Idea.</b> give worker w each free bike in turn; stop when the running cost reaches the best total.</p>

<ol><li>assign(w, cost): prune at cost ≥ best.</li><li>w == n → best = cost.</li><li>Try each free bike.</li></ol>

```swift
func assignBikes(_ workers: [[Int]], _ bikes: [[Int]]) -> Int {
    func d(_ w: Int, _ b: Int) -> Int {
        abs(workers[w][0] - bikes[b][0]) + abs(workers[w][1] - bikes[b][1])
    }
    var used = [Bool](repeating: false, count: bikes.count)
    var best = Int.max
    func assign(_ w: Int, _ cost: Int) {
        if cost >= best { return }
        if w == workers.count { best = cost; return }
        for b in bikes.indices where !used[b] {
            used[b] = true; assign(w + 1, cost + d(w, b)); used[b] = false
        }
    }
    assign(0, 0)
    return best
}
```

<p class="dsa-note">10! = 3.6 · 10⁶ leaves in the worst case.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bitmask DP on used bikes" time="O(2ᵐ · m)" space="O(2ᵐ)" >}}
<p><b>Idea.</b> dp[mask] = least cost for the first popcount(mask) workers using exactly those bikes. Extend by giving the next worker any free bike.</p>

<ol><li>dp[0] = 0.</li><li>w = mask.nonzeroBitCount; if w == n, it's a candidate answer.</li><li>Else for each free bike b: relax dp[mask | bit].</li></ol>

```swift
func assignBikes(_ workers: [[Int]], _ bikes: [[Int]]) -> Int {
    let n = workers.count, m = bikes.count
    var dp = [Int](repeating: Int.max, count: 1 << m)
    dp[0] = 0
    var best = Int.max
    for mask in 0..<(1 << m) where dp[mask] != Int.max {
        let w = mask.nonzeroBitCount        // next worker
        if w == n { best = min(best, dp[mask]); continue }
        for b in 0..<m where mask & (1 << b) == 0 {
            let cost = dp[mask] + abs(workers[w][0] - bikes[b][0])
                                + abs(workers[w][1] - bikes[b][1])
            dp[mask | (1 << b)] = min(dp[mask | (1 << b)], cost)
        }
    }
    return best
}
```

<p class="dsa-note">Different masks with n bits are different ways of choosing bikes; take the minimum.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">workers (0,0), (2,1) · bikes (1,2), (3,3) · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>mask</th><th>dp</th><th>Worker</th><th>Moves</th></tr></thead><tbody><tr><td>00</td><td class=mono>0</td><td class=mono>0</td><td class=mono>bike 0: 3, bike 1: 6</td></tr><tr><td>01</td><td class=mono>3</td><td class=mono>1</td><td class=mono>bike 1: 3 + 3 = 6</td></tr><tr><td>10</td><td class=mono>6</td><td class=mono>1</td><td class=mono>bike 0: 6 + 2 = 8</td></tr><tr class="hit"><td>11</td><td class=mono>6</td><td class=mono>done</td><td class=mono>best 6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking</td><td>O(m!/(m−n)!)</td><td>O(m)</td><td>Tiny input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bitmask DP</td><td>O(2ᵐ·m)</td><td>O(2ᵐ)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>One-to-one <b>assignment</b> with ≤ ~15 on one side → bitmask of the used side; the other side's index is popcount.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>workers == bikes → a full permutation · ties don't matter, only the total · Manhattan distance, not Euclidean.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1057 Campus Bikes · #1947 Maximum Compatibility Score Sum · #1879 Minimum XOR Sum of Two Arrays</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[mask] over bikes; worker = popcount(mask); relax each free bike; answer min over masks with n bits.</p></div></div>
