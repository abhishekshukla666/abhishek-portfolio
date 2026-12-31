---
{
 "title": "Integer Break",
 "lc": 343,
 "difficulty": "Medium",
 "tags": [
  "1-D DP",
  "Math"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "More 1-D DP",
 "weight": 8,
 "technique": "Split into as many 3s as possible",
 "description": "Break n into the sum of at least two positive integers and return the maximum possible product of those integers.",
 "problem": [
  "Break n into the sum of at least two positive integers and return the maximum possible product of those integers.",
  "DP: the best product for i comes from splitting off a first piece j and then either keeping i − j whole or breaking it further. The math shortcut: pieces of 3 are best (3 · 3 &gt; 2 · 2 · 2), with a 4 (= 2 · 2) when 1 is left over."
 ],
 "constraints": [
  "2 ≤ n ≤ 58."
 ],
 "example": "n = 2 → 1\nn = 10 → 36",
 "exampleNote": "10 = 3 + 3 + 4 → 36.",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Decode Ways",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/decode-ways/"
 },
 "next": {
  "title": "Greatest Sum Divisible by Three",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/greatest-sum-divisible-by-three/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion over the first piece" time="exponential" space="O(n) stack" >}}
<p><b>Idea.</b> best(m) = max over j of max(j, best(j)) · max(m − j, best(m − j)): each part is either kept or broken further.</p>

<ol><li>best(1) = 1.</li><li>Try every split j in 1 ..&lt; m.</li><li>Take the maximum.</li></ol>

```swift
func integerBreak(_ n: Int) -> Int {
    func best(_ m: Int) -> Int {  // ≥ 2 parts
        (1..<m).map { j in
            max(j, best(j)) * max(m - j, best(m - j))
        }.max() ?? 1
    }
    return best(n)
}
```

<p class="dsa-note">Repeats the same sub-numbers many times.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Table over 1 … n" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> dp[i] = best product for i with at least two parts. Build upward, trying split points up to i / 2.</p>

<ol><li>dp[1] = 1.</li><li>dp[i] = max over j ≤ i / 2 of max(j, dp[j]) · max(i − j, dp[i − j]).</li><li>Return dp[n].</li></ol>

```swift
func integerBreak(_ n: Int) -> Int {
    var dp = [Int](repeating: 0, count: n + 1)
    dp[1] = 1
    for i in 2...n {
        for j in 1...i / 2 {
            dp[i] = max(dp[i], max(j, dp[j]) * max(i - j, dp[i - j]))
        }
    }
    return dp[n]
}
```

<p class="dsa-note">Splits beyond i / 2 mirror earlier ones.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="As many 3s as possible" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> any piece ≥ 5 is better split (2(k − 2) &gt; k), and 3 + 3 beats 2 + 2 + 2, so use 3s. Remainder 1 → swap a 3 + 1 for 2 + 2; remainder 2 → keep a 2.</p>

<ol><li>n ≤ 3 → n − 1 (must split).</li><li>r = 0 → 3^q; r = 1 → 3^(q − 1) · 4; r = 2 → 3^q · 2.</li></ol>

```swift
func integerBreak(_ n: Int) -> Int {
    if n <= 3 { return n - 1 }  // forced to split
    let q = n / 3, r = n % 3
    func pow3(_ k: Int) -> Int { (0..<k).reduce(1) { a, _ in a * 3 } }
    if r == 0 { return pow3(q) }
    if r == 1 { return pow3(q - 1) * 4 }  // 3 + 1 → 2 + 2
    return pow3(q) * 2
}
```

<p class="dsa-note">q is at most 19 here, so a simple loop power is fine.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 10 · approach 2 (dp values)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Best split</th><th>dp[i]</th></tr></thead><tbody><tr><td>2, 3, 4</td><td>1·1, 1·2, 2·2</td><td>1, 2, 4</td></tr><tr><td>5, 6</td><td>2·3, 3·3</td><td>6, 9</td></tr><tr><td>7, 8</td><td>3·4, 3·6</td><td>12, 18</td></tr><tr class="hit"><td>9, 10</td><td>3·9, 4·9</td><td>27, 36 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>exponential</td><td>O(n)</td><td>Shows the choice</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Table</td><td>O(n²)</td><td>O(n)</td><td>General method</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>3s rule</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Maximise a product of parts summing to n → DP over split points; the math says <b>use 3s</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 2 → 1 · n = 3 → 2 · n = 4 → 4.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/knapsack/perfect-squares/">#279 Perfect Squares</a> · #1808 Maximize Number of Nice Divisors · #2178 Maximum Split of Positive Even Integers</p></div><div class="tk hue-green"><span class="num">In one line</span><p>n ≤ 3 → n − 1; else 3s, with remainder 1 → a 4, remainder 2 → a 2.</p></div></div>
