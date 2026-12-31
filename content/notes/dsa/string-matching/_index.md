---
{
 "title": "String Matching",
 "layout": "dsa-chapter",
 "chapterNum": "35",
 "hue": "blue",
 "lead": "String matching finds patterns inside text faster than comparing every position. Two tools cover this list. The <b>prefix function</b> (KMP's lps array) records, for every prefix, the longest proper prefix that is also its suffix; it powers linear-time search, periods and palindromic prefixes. <b>Rolling hashes</b> (Rabin–Karp) give any substring's fingerprint in O(1), so windows of one length can be compared or counted at once; verify real characters when a hash matches. <code>prefixFunction</code> is defined once, in #459, and reused below.",
 "subtopics": [
  {
   "name": "String matching at a glance",
   "id": "string-matching-at-a-glance",
   "count": 6
  }
 ],
 "count": 6,
 "description": "String matching finds patterns inside text faster than comparing every position. Two tools cover this list. The prefix function (KMP's lps array) records, ",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="String matching at a glance" id="string-matching-at-a-glance" ids="repeated-substring-pattern,repeated-string-match,number-of-distinct-substrings-in-a-string,shortest-palindrome,longest-happy-prefix,longest-duplicate-substring" >}}
<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Question</th><th>Tool</th><th>Key fact</th></tr></thead><tbody><tr><td>Is s a repeat of a block?</td><td>prefix function</td><td>period n − lps[n − 1] divides n</td></tr><tr><td>Find b in a repeated a</td><td>KMP over a[i % n]</td><td>start lies in the first copy</td></tr><tr><td>Count distinct substrings</td><td>suffix trie / hashes</td><td>new trie node = new substring</td></tr><tr><td>Longest palindromic prefix</td><td>lps of s + # + rev(s)</td><td>border = palindrome prefix</td></tr><tr><td>Longest prefix = suffix</td><td>prefix function</td><td>answer length lps[n − 1]</td></tr><tr><td>Longest repeated substring</td><td>binary search + Rabin–Karp</td><td>repeats are monotone in length</td></tr></tbody></table></div>
<p class="dsa-note">Prefix function: on a mismatch fall back with <code>k = lps[k − 1]</code>, never back to 0 directly; each step is amortised O(1). Rolling hash: <code>h = h · B + c</code>, remove the outgoing char with <code>c · B^L</code>, and keep everything mod p.</p>
{{< /pattern >}}
