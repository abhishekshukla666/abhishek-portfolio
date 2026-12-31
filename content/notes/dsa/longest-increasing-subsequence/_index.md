---
{
 "title": "Longest Increasing Subsequence",
 "layout": "dsa-chapter",
 "chapterNum": "29",
 "hue": "coral",
 "lead": "LIS problems pick a subsequence where every element <b>extends</b> the previous one: larger, one letter longer, starting after it ends, same step. The base DP is dp[i] = 1 + max dp[j] over earlier j that i can follow, in O(n²). When \"can follow\" is plain \"smaller\", the <b>tails</b> array (smallest end for each length, kept sorted) cuts it to O(n log n). Most variants change the sort order or the state, then reuse one of these two engines.",
 "subtopics": [
  {
   "name": "LIS at a glance",
   "id": "lis-at-a-glance",
   "count": 6
  }
 ],
 "count": 6,
 "description": "LIS problems pick a subsequence where every element extends the previous one: larger, one letter longer, starting after it ends, same step. The base DP is ",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="LIS at a glance" id="lis-at-a-glance" ids="longest-increasing-subsequence,number-of-longest-increasing-subsequence,longest-string-chain,maximum-length-of-pair-chain,longest-arithmetic-subsequence,russian-doll-envelopes" >}}
<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Problem shape</th><th>Sort / state</th><th>Engine</th></tr></thead><tbody><tr><td>Longest strictly increasing</td><td>as given</td><td>tails + binary search</td></tr><tr><td>How many longest</td><td>len[i], cnt[i]</td><td>O(n²) or Fenwick</td></tr><tr><td>Chains by adding one letter</td><td>sort by length; map</td><td>dp keyed by word</td></tr><tr><td>Chain of intervals</td><td>sort by end</td><td>greedy (or LIS DP)</td></tr><tr><td>Fixed step</td><td>dp[i][difference]</td><td>O(n²) pairs</td></tr><tr><td>Strict in two dimensions</td><td>w ↑, ties h ↓</td><td>tails on h</td></tr></tbody></table></div>
<p class="dsa-note">Strictly increasing: replace the first tail <code>&gt;= x</code>. Non-decreasing: replace the first tail <code>&gt; x</code>. tails gives the length only; to rebuild the sequence, store a parent index per element.</p>
{{< /pattern >}}
