---
{
 "title": "Decode Ways",
 "lc": 91,
 "difficulty": "Medium",
 "tags": [
  "1-D DP",
  "Strings"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "Linear recurrences",
 "weight": 7,
 "technique": "Read one digit (1–9) or two digits (10–26)",
 "description": "A message of letters A–Z was encoded as 1–26. Given a digit string, return the number of ways to decode it. Leading zeros like \"06\" are not valid codes.",
 "problem": [
  "A message of letters A–Z was encoded as 1–26. Given a digit string, return the number of ways to decode it. Leading zeros like \"06\" are not valid codes.",
  "From position i you can take one digit if it isn't 0, or two digits if they form 10 … 26. The ways from i are the ways from i + 1 plus (if the pair is valid) the ways from i + 2, another Fibonacci-style recurrence."
 ],
 "constraints": [
  "1 ≤ s.length ≤ 100; the answer fits a 32-bit integer."
 ],
 "example": "\"12\" → 2\n\"226\" → 3\n\"06\" → 0",
 "exampleNote": "\"226\": 2 2 6, 22 6, 2 26.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Delete and Earn",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/delete-and-earn/"
 },
 "next": {
  "title": "Integer Break",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/integer-break/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Plain recursion" time="O(2ⁿ)" space="O(n) stack" >}}
<p><b>Idea.</b> ways(i) = 0 if s[i] is 0; else ways(i + 1) plus ways(i + 2) when the two digits are ≤ 26.</p>

<ol><li>i == n → 1.</li><li>s[i] == 0 → 0.</li><li>Add the one-digit and two-digit branches.</li></ol>

```swift
func numDecodings(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) - 48 }  // digits
    func ways(_ i: Int) -> Int {
        if i == c.count { return 1 }
        if c[i] == 0 { return 0 }  // no code starts with 0
        var r = ways(i + 1)
        if i + 1 < c.count && c[i] * 10 + c[i + 1] <= 26 {
            r += ways(i + 2)
        }
        return r
    }
    return ways(0)
}
```

<p class="dsa-note">Since s[i] ≥ 1 here, the pair is automatically ≥ 10.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Table from the right" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> dp[i] = ways to decode s[i…]. dp[n] = 1; fill right to left.</p>

<ol><li>dp[n] = 1.</li><li>c[i] ≠ 0: dp[i] = dp[i + 1] (+ dp[i + 2] if pair ≤ 26).</li><li>Return dp[0].</li></ol>

```swift
func numDecodings(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) - 48 }, n = c.count
    var dp = [Int](repeating: 0, count: n + 2)
    dp[n] = 1  // the empty suffix decodes one way
    for i in stride(from: n - 1, through: 0, by: -1) where c[i] != 0 {
        dp[i] = dp[i + 1]
        if i + 1 < n && c[i] * 10 + c[i + 1] <= 26 { dp[i] += dp[i + 2] }
    }
    return dp[0]
}
```

<p class="dsa-note">Same recurrence, solved once per position.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two variables" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep ways from i + 1 and i + 2 only.</p>

<ol><li>next = 1, next2 = 0.</li><li>cur = 0 if c[i] == 0, else next (+ next2 if pair valid).</li><li>(next, next2) = (cur, next).</li></ol>

```swift
func numDecodings(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) - 48 }
    var next = 1, next2 = 0  // ways from i + 1, i + 2
    for i in stride(from: c.count - 1, through: 0, by: -1) {
        var cur = 0
        if c[i] != 0 {
            cur = next
            if i + 1 < c.count && c[i] * 10 + c[i + 1] <= 26 { cur += next2 }
        }
        (next, next2) = (cur, next)
    }
    return next
}
```

<p class="dsa-note">A zero resets cur to 0, which correctly kills bad splits.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"226" · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Digit(s)</th><th>cur</th><th>next, next2 after</th></tr></thead><tbody><tr><td>2</td><td>6</td><td>1</td><td>1, 1</td></tr><tr><td>1</td><td>2 (26 ok)</td><td>1 + 1 = 2</td><td>2, 1</td></tr><tr class="hit"><td>0</td><td>2 (22 ok)</td><td>2 + 1 = 3</td><td>3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(2ⁿ)</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(n)</td><td>O(n)</td><td>Clear states</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two variables</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count ways to <b>split a string into valid pieces</b> of length 1 or 2 → suffix DP.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Leading 0 → 0 · "10", "20" → 1 · "30" → 0 · long runs of 1s and 2s.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#639 Decode Ways II · <a href="/notes/dsa/dp-foundations-and-1-d-dp/climbing-stairs/">#70 Climbing Stairs</a> · <a href="/notes/dsa/string-dp/word-break/">#139 Word Break</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>ways(i) = c[i] ≠ 0 ? ways(i + 1) + (pair ≤ 26 ? ways(i + 2) : 0) : 0.</p></div></div>
