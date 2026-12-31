---
{
 "title": "DP Foundations and 1-D DP",
 "layout": "dsa-chapter",
 "chapterNum": "26",
 "hue": "coral",
 "lead": "Dynamic programming applies when a problem splits into <b>overlapping subproblems</b> whose answers combine into the full answer. Write the recurrence first (what does state i depend on?), then remove the repeated work: <b>memoise</b> the recursion (top-down), or fill a <b>table</b> in dependency order (bottom-up). When each state only looks back a fixed distance, keep just those few values. When it looks back over a <b>window</b>, a monotonic deque supplies the window's best in O(1). <code>Heap&lt;T&gt;</code> is the struct from chapter 19.",
 "subtopics": [
  {
   "name": "Linear recurrences",
   "id": "linear-recurrences",
   "count": 7
  },
  {
   "name": "More 1-D DP",
   "id": "more-1-d-dp",
   "count": 4
  },
  {
   "name": "Optimizing transitions with a deque",
   "id": "optimizing-transitions-with-a-deque",
   "count": 2
  }
 ],
 "count": 13,
 "description": "Dynamic programming applies when a problem splits into overlapping subproblems whose answers combine into the full answer. Write the recurrence first (what",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Linear recurrences" id="linear-recurrences" ids="fibonacci-number,climbing-stairs,min-cost-climbing-stairs,house-robber,house-robber-ii,delete-and-earn,decode-ways" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>state i depends on a fixed number of earlier states: ways to climb, take or skip, decode one or two characters.</p></div><div><span class="t-label">Core move</span><p>write dp[i] from dp[i − 1], dp[i − 2]; fill left to right; keep only the last two values.</p></div></div>

```swift {title="Template"}
var prev = base0, cur = base1
for x in input {
    let next = combine(prev, cur, x)
    (prev, cur) = (cur, next)
}
return cur
```
{{< /pattern >}}

{{< pattern n="2" name="More 1-D DP" id="more-1-d-dp" ids="integer-break,greatest-sum-divisible-by-three,frog-jump,number-of-ways-to-paint-n-3-grid" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the state needs a little more than an index: a remainder, the last jump, the current row's pattern, or a split point.</p></div><div><span class="t-label">Core move</span><p>add that extra piece to the state (dp[r], dp[stone][jump], counts per pattern) and transition from the previous layer.</p></div></div>

```swift {title="Template"}
var dp = initialStates
for x in input {
    var next = dp  // read old, write new
    for s in states {
        next[move(s, x)] = best(
            next[move(s, x)], dp[s] + x)
    }
    dp = next
}
```
{{< /pattern >}}

{{< pattern n="3" name="Optimizing transitions with a deque" id="optimizing-transitions-with-a-deque" ids="jump-game-vi,constrained-subsequence-sum" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>dp[i] needs the max (or min) of dp over the last k indices.</p></div><div><span class="t-label">Core move</span><p>keep a deque of indices with decreasing dp values: drop the front when it leaves the window, pop smaller values from the back before pushing i.</p></div></div>

```swift {title="Template"}
if dq[head] < i - k { head += 1 }
dp[i] = nums[i] + dp[dq[head]]
while dq.count > head,
      dp[dq.last!] <= dp[i] {
    dq.removeLast()
}
dq.append(i)
```
{{< /pattern >}}
