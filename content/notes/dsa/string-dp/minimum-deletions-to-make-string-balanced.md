---
{
 "title": "Minimum Deletions to Make String Balanced",
 "lc": 1653,
 "difficulty": "Medium",
 "tags": [
  "DP",
  "Prefix counts",
  "Split point"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Two-String DP",
 "weight": 4,
 "technique": "Balanced = all a's before all b's: pick the split",
 "description": "s has only 'a' and 'b'. It's balanced if no 'b' comes before an 'a'. Return the minimum deletions needed.",
 "problem": [
  "s has only 'a' and 'b'. It's balanced if no 'b' comes before an 'a'. Return the minimum deletions needed.",
  "A balanced string is a…ab…b, so choose a split point: delete every b before it and every a after it. Or scan once with a DP: when an 'a' arrives after some b's, either delete this a (dp + 1) or delete all b's so far."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵."
 ],
 "example": "\"aababbab\" → 2\n\"bbaaaaabb\" → 2",
 "exampleNote": "First: delete the b at 2 and the a at 6 → \"aaabbb\".",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Interleaving String",
  "url": "/notes/dsa/string-dp/interleaving-string/"
 },
 "next": {
  "title": "Distinct Subsequences",
  "url": "/notes/dsa/string-dp/distinct-subsequences/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Prefix b's + suffix a's at every split" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> cost(k) = b's in s[..k] + a's in s[k…]. Precompute b's before each index, then sweep from the right counting a's.</p>

<ol><li>bBefore[k] for k = 0 … n.</li><li>Right-to-left: aAfter grows; best = min(bBefore[k] + aAfter).</li><li>Return best.</li></ol>

```swift
func minimumDeletions(_ s: String) -> Int {
    let c = Array(s), n = c.count
    var bBefore = [Int](repeating: 0, count: n + 1)
    for i in 0..<n { bBefore[i + 1] = bBefore[i] + (c[i] == "b" ? 1 : 0) }
    var best = n, aAfter = 0
    for k in stride(from: n, through: 0, by: -1) {
        if k < n && c[k] == "a" { aAfter += 1 }
        best = min(best, bBefore[k] + aAfter)  // split before k
    }
    return best
}
```

<p class="dsa-note">Checking every split directly would be O(n²).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="One-pass DP" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> dp = deletions to balance the prefix. A 'b' never hurts (it goes at the end). An 'a' after b's: delete it (dp + 1) or delete every b so far (bCount).</p>

<ol><li>'b' → bCount += 1.</li><li>'a' → dp = min(dp + 1, bCount).</li><li>Return dp.</li></ol>

```swift
func minimumDeletions(_ s: String) -> Int {
    var dp = 0, bCount = 0  // deletions so far, b's so far
    for ch in s {
        if ch == "b" { bCount += 1 }
        else { dp = min(dp + 1, bCount) }  // drop this a, or all b's
    }
    return dp
}
```

<p class="dsa-note">The same choice as the split, made online.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Stack: cancel each \"ba\" pair" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> every "b before a" pair needs one deletion. Pushing chars and popping a 'b' whenever an 'a' meets it counts a maximum set of disjoint pairs, which equals the answer.</p>

<ol><li>'a' with 'b' on top → pop, count += 1.</li><li>Else push.</li><li>Return count.</li></ol>

```swift
func minimumDeletions(_ s: String) -> Int {
    var stack: [Character] = [], count = 0
    for ch in s {
        if ch == "a" && stack.last == "b" {
            stack.removeLast()
            count += 1  // one deletion fixes this pair
        } else {
            stack.append(ch)
        }
    }
    return count
}
```

<p class="dsa-note">Like matching brackets with b = open, a = close.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"aababbab" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>ch</th><th>bCount</th><th>dp</th></tr></thead><tbody><tr><td>a, a</td><td>0</td><td>0</td></tr><tr><td>b</td><td>1</td><td>0</td></tr><tr><td>a</td><td>1</td><td>min(1, 1) = 1</td></tr><tr><td>b, b</td><td>3</td><td>1</td></tr><tr><td>a</td><td>3</td><td>min(2, 3) = 2</td></tr><tr class="hit"><td>b</td><td>4</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Split arrays</td><td>O(n)</td><td>O(n)</td><td>Clearest proof</td></tr><tr><td><span class="dsa-dot hue-amber"></span>One-pass DP</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack pairs</td><td>O(n)</td><td>O(n)</td><td>Bracket view</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Make a string <b>sorted into two blocks</b> with fewest deletions → split point, or dp = min(delete this, delete all earlier bad).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already balanced → 0 · all b's then all a's → min(count a, count b) · single char.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#926 Flip String to Monotone Increasing · #2211 Count Collisions on a Road · <a href="/notes/dsa/string-dp/longest-common-subsequence/">#1143 Longest Common Subsequence</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>b: bCount++; a: dp = min(dp + 1, bCount).</p></div></div>
