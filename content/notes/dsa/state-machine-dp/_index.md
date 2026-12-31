---
{
 "title": "State Machine DP",
 "layout": "dsa-chapter",
 "chapterNum": "28",
 "hue": "coral",
 "lead": "Some DP problems are easiest as a small machine: each day you are in one of a few states (holding, not holding, cooling down, on transaction t), and each state's best value today comes from yesterday's states through allowed moves. Write the states and the arrows first; the code is one line per arrow.",
 "subtopics": [
  {
   "name": "Buy and sell with states",
   "id": "buy-and-sell-with-states",
   "count": 4
  }
 ],
 "count": 4,
 "description": "Some DP problems are easiest as a small machine: each day you are in one of a few states (holding, not holding, cooling down, on transaction t), and each s",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Buy and sell with states" id="buy-and-sell-with-states" ids="best-time-to-buy-and-sell-stock-with-cooldown,best-time-to-buy-and-sell-stock-with-transaction-fee,best-time-to-buy-and-sell-stock-iii,best-time-to-buy-and-sell-stock-iv" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a sequence of days with a few allowed actions and rules about what may follow what (cooldown, fee, limited trades).</p></div><div><span class="t-label">Core move</span><p>name the states, update each from the states that can lead to it, keep only yesterday's values.</p></div></div>

```swift {title="Template"}
var hold = Int.min / 2, cash = 0
for p in prices {
    let prevCash = cash
    cash = max(cash, hold + p)      // sell
    hold = max(hold, prevCash - p)  // buy
}
return cash
```
{{< /pattern >}}
