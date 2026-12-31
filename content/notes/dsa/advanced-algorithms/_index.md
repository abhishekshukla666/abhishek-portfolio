---
{
 "title": "Advanced Algorithms",
 "layout": "dsa-chapter",
 "chapterNum": "36",
 "hue": "blue",
 "lead": "A <b>line sweep</b> moves a vertical line across the plane and only stops at events: interval starts, ends, edges or queries. Between events nothing changes, so the work per stop is small. Pair the sweep with a heap (current best), a merged list of active ranges (lengths), or a counting trick (corners).",
 "subtopics": [
  {
   "name": "Line sweep",
   "id": "line-sweep",
   "count": 4
  }
 ],
 "count": 4,
 "description": "A line sweep moves a vertical line across the plane and only stops at events: interval starts, ends, edges or queries. Between events nothing changes, so t",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Line sweep" id="line-sweep" ids="minimum-interval-to-include-each-query,the-skyline-problem,rectangle-area-ii,perfect-rectangle" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>intervals, buildings or rectangles on a line or plane; the answer changes only at their edges.</p></div><div><span class="t-label">Core move</span><p>turn edges into sorted events; keep the active set in a heap or list; read the answer between or at events.</p></div></div>

```swift {title="Template"}
events.sort { $0.x < $1.x }
for e in events {
    answer += measure(active) * (e.x - prevX)
    prevX = e.x
    if e.isStart { active.insert(e) }
    else { active.remove(e) }
}
```
{{< /pattern >}}
