---
{
 "title": "Knapsack",
 "layout": "dsa-chapter",
 "chapterNum": "27",
 "hue": "coral",
 "lead": "A knapsack problem picks items, each with a <b>weight</b> (or cost), to reach or stay under a <b>capacity</b>, maximising value, minimising count, or counting ways. The table is dp[capacity]. The direction of the capacity loop decides the item rule: <b>backwards</b> means each item is used at most once (0/1), <b>forwards</b> means it can be reused (unbounded). For counting, items in the outer loop count <b>combinations</b>; capacity outer counts orderings.",
 "subtopics": [
  {
   "name": "0/1 knapsack",
   "id": "0-1-knapsack",
   "count": 5
  },
  {
   "name": "Unbounded knapsack",
   "id": "unbounded-knapsack",
   "count": 4
  }
 ],
 "count": 9,
 "description": "A knapsack problem picks items, each with a weight (or cost), to reach or stay under a capacity, maximising value, minimising count, or counting ways. The ",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="0/1 knapsack" id="0-1-knapsack" ids="partition-equal-subset-sum,target-sum,last-stone-weight-ii,ones-and-zeroes,profitable-schemes" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>each item is used at most once: a subset reaching a sum, splitting into two groups, signs on numbers, items under one or two budgets.</p></div><div><span class="t-label">Core move</span><p>dp over capacity; for each item, sweep capacity from high to low so dp[j − w] is still last round's value.</p></div></div>

```swift {title="Template"}
var dp = [T](repeating: zero, count: cap + 1)
dp[0] = base
for (w, v) in items {
    for j in stride(from: cap, through: w,
                    by: -1) {
        dp[j] = combine(dp[j], dp[j - w], v)
    }
}
```
{{< /pattern >}}

{{< pattern n="2" name="Unbounded knapsack" id="unbounded-knapsack" ids="coin-change,coin-change-ii,perfect-squares,minimum-cost-for-tickets" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>items can be reused: coins, squares, passes; fewest pieces or number of combinations reaching a total.</p></div><div><span class="t-label">Core move</span><p>same table, but sweep capacity forwards so dp[j − w] may already include item w.</p></div></div>

```swift {title="Template"}
var dp = [T](repeating: zero, count: cap + 1)
dp[0] = base
for (w, v) in items where w <= cap {
    for j in w...cap {
        dp[j] = combine(dp[j], dp[j - w], v)
    }
}
```
{{< /pattern >}}
