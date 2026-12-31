---
{
 "title": "Longest Increasing Subsequence",
 "layout": "dsa-chapter",
 "chapterNum": "29",
 "hue": "coral",
 "lead": "LIS problems pick a subsequence where every element <b>extends</b> the previous one: larger, one letter longer, starting after it ends, same step. The base DP is dp[i] = 1 + max dp[j] over earlier j that i can follow, in O(n²). When \"can follow\" is plain \"smaller\", the <b>tails</b> array (smallest end for each length, kept sorted) cuts it to O(n log n). Most variants change the sort order or the state, then reuse one of these two engines.",
 "subtopics": [],
 "count": 6,
 "description": "LIS problems pick a subsequence where every element extends the previous one: larger, one letter longer, starting after it ends, same step. The base DP is ",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

