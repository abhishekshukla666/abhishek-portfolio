---
{
 "title": "Fair Distribution of Cookies",
 "lc": 2305,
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
 "weight": 8,
 "technique": "Give each child a submask; minimise the maximum",
 "description": "Give every bag of cookies to one of k children. The unfairness is the largest total any child gets. Return the minimum unfairness.",
 "problem": [
  "Give every bag of cookies to one of k children. The unfairness is the largest total any child gets. Return the minimum unfairness.",
  "With n ≤ 8 bags, think in subsets: the first j children get some set of bags. dp[j][mask] = best unfairness when j children share exactly mask. The next child takes any submask of what is left."
 ],
 "constraints": [
  "2 ≤ n ≤ 8; 2 ≤ k ≤ n; 1 ≤ cookies[i] ≤ 10⁵."
 ],
 "example": "cookies = [8, 15, 10, 20, 8], k = 2 → 31\ncookies = [6, 1, 3, 2, 2, 4, 1, 2], k = 3 → 7",
 "exampleNote": "First: [8, 15, 8] and [10, 20].",
 "approachCount": 2,
 "best": {
  "time": "O(k · 3ⁿ)",
  "space": "O(2ⁿ)"
 },
 "prev": {
  "title": "Minimum Number of Work Sessions to Finish the Tasks",
  "url": "/notes/dsa/advanced-dp/minimum-number-of-work-sessions-to-finish-the-tasks/"
 },
 "next": {
  "title": "Campus Bikes II",
  "url": "/notes/dsa/advanced-dp/campus-bikes-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking with pruning" time="O(kⁿ) worst" space="O(k)" >}}
<p><b>Idea.</b> give each bag to each child in turn; stop a branch once some child already has at least the best answer.</p>

<ol><li>give(i): try every child.</li><li>Recurse only if that child stays below best.</li><li>An empty child that failed means every empty child fails.</li></ol>

```swift
func distributeCookies(_ cookies: [Int], _ k: Int) -> Int {
    var child = [Int](repeating: 0, count: k), best = Int.max
    func give(_ i: Int) {
        if i == cookies.count { best = min(best, child.max()!); return }
        for c in 0..<k {
            child[c] += cookies[i]
            if child[c] < best { give(i + 1) }  // prune
            child[c] -= cookies[i]
            if child[c] == 0 { break }          // empty children are alike
        }
    }
    give(0)
    return best
}
```

<p class="dsa-note">8⁸ = 1.6 · 10⁷ before pruning; pruning cuts most of it.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bitmask DP over submasks" time="O(k · 3ⁿ)" space="O(2ⁿ)" >}}
<p><b>Idea.</b> sum[mask] is precomputed. With one child, dp = sum. Each extra child splits mask into what earlier children got and a submask for the new one: new[mask] = min over sub of max(dp[mask ^ sub], sum[sub]).</p>

<ol><li>sum[mask] from mask without its lowest bit.</li><li>dp = sum.</li><li>k − 1 times: enumerate submasks with <code>sub = (sub − 1) &amp; mask</code>.</li></ol>

```swift
func distributeCookies(_ cookies: [Int], _ k: Int) -> Int {
    let n = cookies.count, full = 1 << n
    var sum = [Int](repeating: 0, count: full)
    for mask in 1..<full {
        let low = mask.trailingZeroBitCount
        sum[mask] = sum[mask & (mask - 1)] + cookies[low]
    }
    var dp = sum                        // one child takes all of mask
    for _ in 1..<k {
        var next = [Int](repeating: Int.max, count: full)
        for mask in 0..<full {
            var sub = mask
            while true {                // the new child takes sub
                next[mask] = min(next[mask], max(dp[mask ^ sub], sum[sub]))
                if sub == 0 { break }
                sub = (sub - 1) & mask
            }
        }
        dp = next
    }
    return dp[full - 1]
}
```

<p class="dsa-note">Enumerating all submasks of all masks costs 3ⁿ in total.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[8, 15, 10, 20, 8], k = 2 · approach 2, mask = all</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>sub (second child)</th><th>first child</th><th>max</th></tr></thead><tbody><tr><td>{20}</td><td class=mono>8 + 15 + 10 + 8 = 41</td><td class=mono>41</td></tr><tr class="hit"><td>{10, 20}</td><td class=mono>8 + 15 + 8 = 31</td><td class=mono>31</td></tr><tr><td>{15, 20}</td><td class=mono>26</td><td class=mono>35</td></tr><tr><td>best</td><td class=mono>—</td><td class=mono>31 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking</td><td>O(kⁿ) worst</td><td>O(k)</td><td>Prunes well</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Submask DP</td><td>O(k·3ⁿ)</td><td>O(2ⁿ)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Assign ≤ ~12 items to k people to <b>minimise the worst load</b> → submask DP, or backtracking with pruning.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = n → largest bag · equal bags → spread evenly · every child must get a bag only matters when k ≤ n (always here).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1723 Find Minimum Time to Finish All Jobs · <a href="/notes/dsa/advanced-dp/minimum-number-of-work-sessions-to-finish-the-tasks/">#1986 Minimum Number of Work Sessions to Finish the Tasks</a> · <a href="/notes/dsa/binary-search/split-array-largest-sum/">#410 Split Array Largest Sum</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp = sum; k − 1 times: new[mask] = min over sub ⊆ mask of max(dp[mask ^ sub], sum[sub]).</p></div></div>
