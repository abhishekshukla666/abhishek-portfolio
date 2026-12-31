---
{
 "title": "String DP",
 "layout": "dsa-chapter",
 "chapterNum": "30",
 "hue": "coral",
 "lead": "String DP puts <b>prefix lengths</b> in the state. With two strings the table is dp[i][j] for the first i characters of one and the first j of the other, and each cell looks at three neighbours: <b>diagonal</b> (both last characters used), <b>up</b> (drop one from the first) and <b>left</b> (drop one from the second). With one string and a dictionary, dp[i] asks whether the prefix ends on a word boundary. Most tables roll down to a single row plus a saved diagonal.",
 "subtopics": [
  {
   "name": "Two-String DP",
   "id": "two-string-dp",
   "count": 6
  },
  {
   "name": "Segmentation",
   "id": "segmentation",
   "count": 2
  },
  {
   "name": "Pattern matching DP",
   "id": "pattern-matching-dp",
   "count": 2
  }
 ],
 "count": 10,
 "description": "String DP puts prefix lengths in the state. With two strings the table is dp[i][j] for the first i characters of one and the first j of the other, and each",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Two-String DP" id="two-string-dp" ids="longest-common-subsequence,edit-distance,interleaving-string,minimum-deletions-to-make-string-balanced,distinct-subsequences,shortest-common-supersequence" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>two strings compared in order: common subsequence, edits, interleaving, counting matches, shortest merge.</p></div><div><span class="t-label">Core move</span><p>dp[i][j] over prefixes; match → diagonal, otherwise combine up and left; borders are the empty-prefix answers.</p></div></div>

```swift {title="Template"}
for i in 1...n {
    for j in 1...m {
        dp[i][j] = a[i - 1] == b[j - 1]
            ? onMatch(dp[i - 1][j - 1])
            : best(dp[i - 1][j],
                   dp[i][j - 1])
    }
}
```
{{< /pattern >}}

{{< pattern n="2" name="Segmentation" id="segmentation" ids="word-break,word-break-ii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>split one string into dictionary words: can it be done, or list every way.</p></div><div><span class="t-label">Core move</span><p>dp[i] = some word ends at i and dp[i − len] holds; for all splits, memoise the list per start index.</p></div></div>

```swift {title="Template"}
dp[0] = true
for i in 1...n {
    for len in 1...min(maxLen, i)
        where dp[i - len] {
        if words.contains(piece(i - len, i)) {
            dp[i] = true; break
        }
    }
}
```
{{< /pattern >}}

{{< pattern n="3" name="Pattern matching DP" id="pattern-matching-dp" ids="wildcard-matching,regular-expression-matching" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a pattern with wildcards ('?', '*', '.', 'x*') must match a whole string.</p></div><div><span class="t-label">Core move</span><p>dp over (string position, pattern position); a star branches into "match nothing" or "eat one more character and stay".</p></div></div>

```swift {title="Template"}
if starAt(j) {
    v = f(i, next(j))  // zero
        || (i < n && fits(i, j)
            && f(i + 1, j))  // one more
} else {
    v = i < n && fits(i, j)
        && f(i + 1, j + 1)
}
```
{{< /pattern >}}
