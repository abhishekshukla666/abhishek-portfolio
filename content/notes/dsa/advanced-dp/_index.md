---
{
 "title": "Advanced DP",
 "layout": "dsa-chapter",
 "chapterNum": "32",
 "hue": "coral",
 "lead": "Four DP families beyond tables over indices. <b>Tree DP</b> returns a few states from each subtree. <b>Bitmask DP</b> uses a set of chosen items as the state when there are at most about 16. <b>Digit DP</b> counts numbers up to n by walking its digits with a \"still tight\" flag. <b>Probability DP</b> carries probabilities instead of counts.",
 "subtopics": [
  {
   "name": "Tree DP",
   "id": "tree-dp",
   "count": 5
  },
  {
   "name": "Bitmask DP",
   "id": "bitmask-dp",
   "count": 7
  },
  {
   "name": "Digit DP",
   "id": "digit-dp",
   "count": 3
  },
  {
   "name": "Probability DP",
   "id": "probability-dp",
   "count": 3
  }
 ],
 "count": 18,
 "description": "Four DP families beyond tables over indices. Tree DP returns a few states from each subtree. Bitmask DP uses a set of chosen items as the state when there ",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Tree DP" id="tree-dp" ids="house-robber-iii,unique-binary-search-trees-ii,number-of-ways-to-arrive-at-destination,binary-tree-cameras,sum-of-distances-in-tree" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>choose nodes, cover nodes, count trees, or compute something for every node as root.</p></div><div><span class="t-label">Core move</span><p>post-order: each node returns a small tuple of states built from its children; reroot with a second pass when every node needs an answer.</p></div></div>

```swift {title="Template"}
func dfs(_ node: TreeNode?) -> (take: Int, skip: Int) {
    guard let n = node else { return (0, 0) }
    let l = dfs(n.left), r = dfs(n.right)
    return (n.val + l.skip + r.skip,
            max(l.take, l.skip) + max(r.take, r.skip))
}
```
{{< /pattern >}}

{{< pattern n="2" name="Bitmask DP" id="bitmask-dp" ids="partition-to-k-equal-sum-subsets,minimum-number-of-work-sessions-to-finish-the-tasks,fair-distribution-of-cookies,campus-bikes-ii,optimal-account-balancing,painting-a-grid-with-three-different-colors,shortest-path-visiting-all-nodes" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>n ≤ ~16 items to split, assign, pack or visit, where only the set used so far matters.</p></div><div><span class="t-label">Core move</span><p>dp[mask] (or dp[node][mask]); add one item, or one submask, at a time.</p></div></div>

```swift {title="Template"}
var dp = [Int](repeating: Int.max, count: 1 << n)
dp[0] = 0
for mask in 0..<(1 << n) where dp[mask] != Int.max {
    for i in 0..<n where mask & (1 << i) == 0 {
        let m = mask | (1 << i)
        dp[m] = min(dp[m], dp[mask] + cost(mask, i))
    }
}
```
{{< /pattern >}}

{{< pattern n="3" name="Digit DP" id="digit-dp" ids="count-numbers-with-unique-digits,number-of-digit-one,numbers-at-most-n-given-digit-set" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>count numbers up to n (or below 10ⁿ) with a property of their digits.</p></div><div><span class="t-label">Core move</span><p>walk n's digits from the left with a tight flag; once below n, the rest is free and can be counted or memoised.</p></div></div>

```swift {title="Template"}
func f(_ pos: Int, _ state: Int, _ tight: Bool) -> Int {
    if pos == d.count { return accept(state) }
    var total = 0
    for x in 0...(tight ? d[pos] : 9) {
        total += f(pos + 1, step(state, x),
                   tight && x == d[pos])
    }
    return total
}
```
{{< /pattern >}}

{{< pattern n="4" name="Probability DP" id="probability-dp" ids="knight-probability-in-chessboard,soup-servings,new-21-game" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>random moves or draws, and the chance of ending in some condition.</p></div><div><span class="t-label">Core move</span><p>DP over states with probabilities; spread mass forward, or average the next states; window sums when transitions cover a range.</p></div></div>

```swift {title="Template"}
var cur = start
for _ in 0..<steps {
    var next = zero
    for s in states where cur[s] > 0 {
        for t in moves(s) { next[t] += cur[s] / Double(moves(s).count) }
    }
    cur = next
}
```
{{< /pattern >}}
