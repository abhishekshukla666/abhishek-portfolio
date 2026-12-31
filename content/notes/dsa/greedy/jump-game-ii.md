---
{
 "title": "Jump Game II",
 "lc": 45,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "BFS levels"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Reachability",
 "weight": 6,
 "technique": "One jump = one BFS level of indices",
 "description": "Same jumps as Jump Game, and the end is always reachable. Return the minimum number of jumps to reach the last index.",
 "problem": [
  "Same jumps as Jump Game, and the end is always reachable. Return the minimum number of jumps to reach the last index.",
  "Think in BFS levels: the indices reachable with 0 jumps are [0, 0]; with one more jump, everything up to the farthest point reached from that range. Each level is a contiguous range, so a single scan counts the levels."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; 0 ≤ nums[i] ≤ 1000; the last index is reachable."
 ],
 "example": "[2, 3, 1, 1, 4] → 2\n[2, 3, 0, 1, 4] → 2",
 "exampleNote": "0 → 1 → 4.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Jump Game",
  "url": "/notes/dsa/greedy/jump-game/"
 },
 "next": {
  "title": "Jump Game VII",
  "url": "/notes/dsa/greedy/jump-game-vii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DP: fewest jumps to each index" time="O(n · max jump)" space="O(n)" >}}
<p><b>Idea.</b> dp[j] = fewest jumps to reach j. From each i, every j within range can be reached with dp[i] + 1.</p>

<ol><li>dp[0] = 0, others ∞.</li><li>For each i, relax i + 1 … i + nums[i].</li><li>Return dp[n − 1].</li></ol>

```swift
func jump(_ nums: [Int]) -> Int {
    let n = nums.count
    var dp = [Int](repeating: Int.max, count: n)
    dp[0] = 0
    for i in 0..<n where dp[i] != Int.max {
        let end = min(i + nums[i], n - 1)
        if i < end {
            for j in (i + 1)...end { dp[j] = min(dp[j], dp[i] + 1) }
        }
    }
    return dp[n - 1]
}
```

<p class="dsa-note">Correct, but repeats work across overlapping ranges.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Greedy BFS levels" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> <code>end</code> is the last index reachable with the current number of jumps; <code>far</code> is how far one more jump can go. Passing <code>end</code> means one more jump is needed.</p>

<ol><li>jumps = 0, end = 0, far = 0.</li><li>For i in 0 ..&lt; n − 1: far = max(far, i + nums[i]).</li><li>If i == end: jumps += 1, end = far.</li></ol>

```swift
func jump(_ nums: [Int]) -> Int {
    var jumps = 0, end = 0, far = 0
    for i in 0..<(nums.count - 1) {
        far = max(far, i + nums[i])
        if i == end {                   // this level is used up
            jumps += 1
            end = far
        }
    }
    return jumps
}
```

<p class="dsa-note">Stop the loop before the last index, or an extra jump is counted when end lands exactly on it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[2, 3, 1, 1, 4] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>far</th><th>i == end?</th><th>jumps / end</th></tr></thead><tbody><tr><td>0</td><td>2</td><td>yes</td><td>1 / 2</td></tr><tr><td>1</td><td>4</td><td>no</td><td>1 / 2</td></tr><tr><td>2</td><td>4</td><td>yes</td><td>2 / 4</td></tr><tr class="hit"><td>3</td><td>4</td><td>no</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DP</td><td>O(n·k)</td><td>O(n)</td><td>Small jumps</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>BFS levels</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Fewest jumps</b> with jump lengths → BFS where each level is a contiguous range; track end and far.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 0 jumps · big first jump → 1 · loop must stop at n − 2.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/greedy/jump-game/">#55 Jump Game</a> · #1306 Jump Game III · #1326 Minimum Number of Taps to Open to Water a Garden</p></div><div class="tk hue-green"><span class="num">In one line</span><p>for i &lt; n − 1: far = max(far, i + nums[i]); if i == end { jumps += 1; end = far }.</p></div></div>
