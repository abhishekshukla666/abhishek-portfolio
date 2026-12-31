---
{
 "title": "Cyclic Sort",
 "layout": "dsa-chapter",
 "chapterNum": "09",
 "hue": "teal",
 "lead": "When values come from a known range like 1…n, each value has a <b>home index</b>. Swap every value home in O(n) (each swap fixes one value for good), then scan once: any slot not holding its own value reveals what's missing or duplicated. When the input can't be changed, the same \"value as index\" idea becomes sign marking or pointer chasing.",
 "subtopics": [
  {
   "name": "Cyclic sort at a glance",
   "id": "cyclic-sort-at-a-glance",
   "count": 5
  }
 ],
 "count": 5,
 "description": "When values come from a known range like 1…n, each value has a home index. Swap every value home in O(n) (each swap fixes one value for good), then scan on",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Cyclic sort at a glance" id="cyclic-sort-at-a-glance" ids="missing-number,find-all-numbers-disappeared-in-an-array,set-mismatch,find-the-duplicate-number,first-missing-positive" >}}
<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Values</th><th>Home of v</th><th>After placing, look for</th></tr></thead><tbody><tr><td>0…n, one missing</td><td>index v (skip v = n)</td><td>first i with a[i] ≠ i (none → n)</td></tr><tr><td>1…n, some repeated</td><td>index v − 1</td><td>every i with a[i] ≠ i + 1 → i + 1 is missing</td></tr><tr><td>1…n, one dup + one missing</td><td>index v − 1</td><td>the slot k with a[k] ≠ k + 1 → [a[k], k + 1]</td></tr><tr><td>Any integers</td><td>v − 1 if 1 ≤ v ≤ n, else ignore</td><td>first i with a[i] ≠ i + 1 → i + 1</td></tr></tbody></table></div>
<p class="dsa-note">Swap while <code>a[home] != a[i]</code>: comparing values, not indices, keeps duplicates from swapping forever. Don't advance i after a swap: the new value at i still needs placing.</p>
{{< /pattern >}}
