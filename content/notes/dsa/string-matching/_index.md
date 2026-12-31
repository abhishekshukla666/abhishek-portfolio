---
{
 "title": "String Matching",
 "layout": "dsa-chapter",
 "chapterNum": "35",
 "hue": "coral",
 "lead": "String matching finds patterns inside text faster than comparing every position. Two tools cover this list. The <b>prefix function</b> (KMP's lps array) records, for every prefix, the longest proper prefix that is also its suffix; it powers linear-time search, periods and palindromic prefixes. <b>Rolling hashes</b> (Rabin–Karp) give any substring's fingerprint in O(1), so windows of one length can be compared or counted at once; verify real characters when a hash matches. <code>prefixFunction</code> is defined once, in #459, and reused below.",
 "subtopics": [],
 "count": 6,
 "description": "String matching finds patterns inside text faster than comparing every position. Two tools cover this list. The prefix function (KMP's lps array) records, ",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

