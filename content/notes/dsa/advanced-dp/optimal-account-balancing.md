---
{
 "title": "Optimal Account Balancing",
 "lc": 465,
 "difficulty": "Hard",
 "tags": [
  "Bitmask DP",
  "Backtracking"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Bitmask DP",
 "weight": 10,
 "technique": "Most groups that sum to zero",
 "description": "Given transactions [from, to, amount], return the fewest transfers that settle all debts.",
 "problem": [
  "Given transactions <code>[from, to, amount]</code>, return the fewest transfers that settle all debts.",
  "Only each person's net balance matters. A group of people whose balances sum to zero can be settled with (group size − 1) transfers. So the answer is n − (the most disjoint zero-sum groups the balances split into)."
 ],
 "constraints": [
  "1 ≤ transactions ≤ 8; at most 12 people; 1 ≤ amount ≤ 100."
 ],
 "example": "[[0,1,10], [2,0,5]] → 2\n[[0,1,10], [1,0,1], [1,2,5], [2,0,5]] → 1",
 "exampleNote": "Second: balances 0: −4, 1: +4, 2: 0 → one transfer.",
 "approachCount": 2,
 "best": {
  "time": "O(2ⁿ · n)",
  "space": "O(2ⁿ)"
 },
 "prev": {
  "title": "Campus Bikes II",
  "url": "/notes/dsa/advanced-dp/campus-bikes-ii/"
 },
 "next": {
  "title": "Painting a Grid With Three Different Colors",
  "url": "/notes/dsa/advanced-dp/painting-a-grid-with-three-different-colors/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking: settle the first open balance" time="O(n!) worst" space="O(n)" >}}
<p><b>Idea.</b> take the first person with a non-zero balance and let them settle fully with some later person of the opposite sign; recurse.</p>

<ol><li>Net balances, zeros dropped.</li><li>settle(i): skip zeros; if done → 0.</li><li>For j &gt; i with opposite sign: debt[j] += debt[i], 1 + settle(i + 1), undo.</li></ol>

```swift
func minTransfers(_ transactions: [[Int]]) -> Int {
    var bal: [Int: Int] = [:]
    for t in transactions {
        bal[t[0], default: 0] -= t[2]; bal[t[1], default: 0] += t[2]
    }
    var debt = bal.values.filter { $0 != 0 }
    func settle(_ i: Int) -> Int {
        var i = i
        while i < debt.count && debt[i] == 0 { i += 1 }
        if i == debt.count { return 0 }
        var best = Int.max
        for j in (i + 1)..<debt.count where debt[i] * debt[j] < 0 {
            debt[j] += debt[i]              // i settles with j
            best = min(best, 1 + settle(i + 1))
            debt[j] -= debt[i]
        }
        return best
    }
    return settle(0)
}
```

<p class="dsa-note">The classic accepted solution for these small sizes.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bitmask DP: most zero-sum groups" time="O(2ⁿ · n)" space="O(2ⁿ)" >}}
<p><b>Idea.</b> groups[mask] = the most zero-sum groups that mask can be split into. Removing any one person gives the best of the smaller mask; if mask itself sums to zero, one more group closes.</p>

<ol><li>sum[mask] from mask without its lowest bit.</li><li>groups[mask] = max over i in mask of groups[mask ^ bit], + 1 if sum[mask] == 0.</li><li>Answer: n − groups[all].</li></ol>

```swift
func minTransfers(_ transactions: [[Int]]) -> Int {
    var bal: [Int: Int] = [:]
    for t in transactions {
        bal[t[0], default: 0] -= t[2]; bal[t[1], default: 0] += t[2]
    }
    let debt = bal.values.filter { $0 != 0 }
    let n = debt.count, full = 1 << n
    var sum = [Int](repeating: 0, count: full)
    var groups = [Int](repeating: 0, count: full)
    for mask in 1..<full {
        sum[mask] = sum[mask & (mask - 1)] + debt[mask.trailingZeroBitCount]
        var best = 0
        for i in 0..<n where mask & (1 << i) != 0 {
            best = max(best, groups[mask ^ (1 << i)])
        }
        groups[mask] = best + (sum[mask] == 0 ? 1 : 0)
    }
    return n - groups[full - 1]
}
```

<p class="dsa-note">Adding people one at a time, a group closes exactly when the running sum hits zero.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">balances [−4, +4] from the second example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>mask</th><th>sum</th><th>groups</th><th>Why</th></tr></thead><tbody><tr><td>{a}</td><td class=mono>−4</td><td class=mono>0</td><td class=mono>not zero</td></tr><tr><td>{b}</td><td class=mono>+4</td><td class=mono>0</td><td class=mono>not zero</td></tr><tr><td>{a, b}</td><td class=mono>0</td><td class=mono>0 + 1 = 1</td><td class=mono>closes a group</td></tr><tr class="hit"><td>answer</td><td class=mono>—</td><td class=mono>n − 1 = 1</td><td class=mono>1 transfer ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking</td><td>O(n!) worst</td><td>O(n)</td><td>Usual answer</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Zero-sum groups DP</td><td>O(2ⁿ·n)</td><td>O(2ⁿ)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fewest transfers to <b>settle balances</b> → net balances; answer n − max number of zero-sum groups.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Everyone already even → 0 · two people → 1 · drop zero balances first.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/minimum-number-of-work-sessions-to-finish-the-tasks/">#1986 Minimum Number of Work Sessions to Finish the Tasks</a> · <a href="/notes/dsa/advanced-dp/partition-to-k-equal-sum-subsets/">#698 Partition to K Equal Sum Subsets</a> · <a href="/notes/dsa/advanced-dp/fair-distribution-of-cookies/">#2305 Fair Distribution of Cookies</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>groups[mask] = max groups[mask − i] + (sum[mask] == 0); answer n − groups[all].</p></div></div>
