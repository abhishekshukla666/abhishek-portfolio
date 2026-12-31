---
{
 "title": "Minimum Number of Work Sessions to Finish the Tasks",
 "lc": 1986,
 "difficulty": "Medium",
 "tags": [
  "Bitmask DP",
  "Bin packing"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Bitmask DP",
 "weight": 7,
 "technique": "dp[mask] = (sessions, time used in the last one)",
 "description": "Each task takes tasks[i] hours and must be finished inside one work session of at most sessionTime hours. Return the fewest sessions for all tasks.",
 "problem": [
  "Each task takes <code>tasks[i]</code> hours and must be finished inside one work session of at most <code>sessionTime</code> hours. Return the fewest sessions for all tasks.",
  "This is bin packing with n ≤ 14. For a set of done tasks, the best state is the fewest sessions, and among those the least time used in the current session. Comparing (sessions, used) as a pair picks exactly that."
 ],
 "constraints": [
  "1 ≤ n ≤ 14; 1 ≤ tasks[i] ≤ 10; max(tasks) ≤ sessionTime ≤ 15."
 ],
 "example": "tasks = [1, 2, 3], sessionTime = 3 → 2\ntasks = [3, 1, 3, 1, 1], sessionTime = 8 → 2",
 "exampleNote": "First: (1, 2) and (3).",
 "approachCount": 2,
 "best": {
  "time": "O(2ⁿ · n)",
  "space": "O(2ⁿ)"
 },
 "prev": {
  "title": "Partition to K Equal Sum Subsets",
  "url": "/notes/dsa/advanced-dp/partition-to-k-equal-sum-subsets/"
 },
 "next": {
  "title": "Fair Distribution of Cookies",
  "url": "/notes/dsa/advanced-dp/fair-distribution-of-cookies/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking into sessions" time="exponential, pruned" space="O(n)" >}}
<p><b>Idea.</b> place tasks (longest first) into an existing session with room or a new one; stop any branch that already uses as many sessions as the best found.</p>

<ol><li>Sort descending; best = n.</li><li>place(i): try each open session with room, then a new session.</li><li>Prune when sessions ≥ best.</li></ol>

```swift
func minSessions(_ tasks: [Int], _ sessionTime: Int) -> Int {
    let t = tasks.sorted(by: >)
    var sessions: [Int] = [], best = t.count
    func place(_ i: Int) {
        if sessions.count >= best { return }    // can't improve
        if i == t.count { best = sessions.count; return }
        for s in sessions.indices
        where sessions[s] + t[i] <= sessionTime {
            sessions[s] += t[i]; place(i + 1); sessions[s] -= t[i]
        }
        sessions.append(t[i]); place(i + 1); sessions.removeLast()
    }
    place(0)
    return best
}
```

<p class="dsa-note">Works well in practice for n ≤ 14.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bitmask DP with (sessions, used) pairs" time="O(2ⁿ · n)" space="O(2ⁿ)" >}}
<p><b>Idea.</b> from each state, add one more task: into the current session if it fits, otherwise into a new one. Keep the smallest pair for each mask.</p>

<ol><li>dp[0] = (1, 0).</li><li>For each mask and unused i: fits → (s, used + t), else (s + 1, t).</li><li>Keep the smaller tuple; answer dp[all].0.</li></ol>

```swift
func minSessions(_ tasks: [Int], _ sessionTime: Int) -> Int {
    let n = tasks.count, full = 1 << n
    // (sessions used, hours in the current session)
    var dp = [(Int, Int)](repeating: (Int.max, 0), count: full)
    dp[0] = (1, 0)
    for mask in 0..<full where dp[mask].0 != Int.max {
        let (s, used) = dp[mask]
        for i in 0..<n where mask & (1 << i) == 0 {
            let next = used + tasks[i] <= sessionTime
                ? (s, used + tasks[i]) : (s + 1, tasks[i])
            let m = mask | (1 << i)
            if next < dp[m] { dp[m] = next }
        }
    }
    return dp[full - 1].0
}
```

<p class="dsa-note">Swift compares tuples left to right, so <code>&lt;</code> does the right thing.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">tasks [1, 2, 3], sessionTime 3 · approach 2, selected masks</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>mask</th><th>dp</th><th>Add</th><th>Result</th></tr></thead><tbody><tr><td>{}</td><td class=mono>(1, 0)</td><td class=mono>1</td><td class=mono>{1} = (1, 1)</td></tr><tr><td>{1}</td><td class=mono>(1, 1)</td><td class=mono>2</td><td class=mono>{1,2} = (1, 3)</td></tr><tr><td>{1,2}</td><td class=mono>(1, 3)</td><td class=mono>3</td><td class=mono>all = (2, 3)</td></tr><tr class="hit"><td>all</td><td class=mono>(2, 3)</td><td class=mono>—</td><td class=mono>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking</td><td>pruned exponential</td><td>O(n)</td><td>Often fast</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bitmask (s, used)</td><td>O(2ⁿ·n)</td><td>O(2ⁿ)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pack ≤ ~15 items into the <b>fewest bins</b> of a capacity → bitmask DP with (bins used, fill of the last bin).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One task → 1 · all tasks fit in one session → 1 · every task needs its own → n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/partition-to-k-equal-sum-subsets/">#698 Partition to K Equal Sum Subsets</a> · <a href="/notes/dsa/advanced-dp/fair-distribution-of-cookies/">#2305 Fair Distribution of Cookies</a> · #1723 Find Minimum Time to Finish All Jobs</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[0] = (1, 0); add task: fits → (s, used + t) else (s + 1, t); keep the min tuple.</p></div></div>
