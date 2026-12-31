---
{
 "title": "Word Break",
 "lc": 139,
 "difficulty": "Medium",
 "tags": [
  "Segmentation DP",
  "Hash set"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Segmentation",
 "weight": 7,
 "technique": "dp[i] = some word ends at i and dp[i − len] is true",
 "description": "Return true if s can be split into a sequence of dictionary words (words may be reused).",
 "problem": [
  "Return true if s can be split into a sequence of dictionary words (words may be reused).",
  "dp[i] = the first i characters can be segmented. It's true if some word w ends exactly at i and dp[i − |w|] is true. Only word lengths up to the longest word need checking."
 ],
 "constraints": [
  "1 ≤ |s| ≤ 300; 1 ≤ words ≤ 1000; word length ≤ 20; all words distinct."
 ],
 "example": "\"leetcode\", [\"leet\", \"code\"] → true\n\"applepenapple\", [\"apple\", \"pen\"] → true\n\"catsandog\", [cats, dog, sand, and, cat]\n→ false",
 "exampleNote": "Words can be reused: apple appears twice.",
 "approachCount": 3,
 "best": {
  "time": "O(n · L²)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Shortest Common Supersequence",
  "url": "/notes/dsa/string-dp/shortest-common-supersequence/"
 },
 "next": {
  "title": "Word Break II",
  "url": "/notes/dsa/string-dp/word-break-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every first word" time="O(2ⁿ) worst" space="O(n) stack" >}}
<p><b>Idea.</b> if some prefix is a word and the rest can be split, done.</p>

<ol><li>start == n → true.</li><li>For each end: prefix in set and recurse.</li></ol>

```swift
func wordBreak(_ s: String, _ wordDict: [String]) -> Bool {
    let c = Array(s), words = Set(wordDict)
    func can(_ start: Int) -> Bool {
        if start == c.count { return true }
        for end in start + 1...c.count
            where words.contains(String(c[start..<end])) && can(end) {
            return true
        }
        return false
    }
    return can(0)
}
```

<p class="dsa-note">"aaaa…ab" with words a, aa, aaa blows up.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Memo on the start index" time="O(n² · L)" space="O(n)" >}}
<p><b>Idea.</b> the result from a start index never changes: remember it.</p>

<ol><li>memo[start] = nil (unknown), true or false.</li><li>Same recursion, cached.</li></ol>

```swift
func wordBreak(_ s: String, _ wordDict: [String]) -> Bool {
    let c = Array(s), words = Set(wordDict)
    var memo = [Bool?](repeating: nil, count: c.count + 1)
    func can(_ start: Int) -> Bool {
        if start == c.count { return true }
        if let v = memo[start] { return v }
        var ok = false
        for end in start + 1...c.count where !ok {
            ok = words.contains(String(c[start..<end])) && can(end)
        }
        memo[start] = ok
        return ok
    }
    return can(0)
}
```

<p class="dsa-note">n states × n ends × substring cost L.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bottom-up over end positions" time="O(n · L²)" space="O(n)" >}}
<p><b>Idea.</b> dp[i] = prefix of length i splits. Only lengths up to the longest word L are worth trying.</p>

<ol><li>dp[0] = true.</li><li>dp[i] = any len ≤ L with dp[i − len] and s[i − len ..&lt; i] a word.</li><li>Return dp[n].</li></ol>

```swift
func wordBreak(_ s: String, _ wordDict: [String]) -> Bool {
    let c = Array(s), n = c.count, words = Set(wordDict)
    let maxLen = wordDict.map(\.count).max()!
    var dp = [Bool](repeating: false, count: n + 1)
    dp[0] = true  // empty prefix
    for i in 1...n {
        for len in 1...min(maxLen, i) where dp[i - len] {
            if words.contains(String(c[(i - len)..<i])) {
                dp[i] = true
                break
            }
        }
    }
    return dp[n]
}
```

<p class="dsa-note">Check dp first: it's cheaper than building the substring.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"leetcode", ["leet", "code"] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Word ending at i</th><th>dp[i]</th></tr></thead><tbody><tr><td>0</td><td>(empty)</td><td>true</td></tr><tr><td>1 … 3</td><td>none</td><td>false</td></tr><tr><td>4</td><td>"leet" from 0</td><td>true</td></tr><tr><td>5 … 7</td><td>none</td><td>false</td></tr><tr class="hit"><td>8</td><td>"code" from 4</td><td>true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Plain recursion</td><td>exponential</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Memo</td><td>O(n²·L)</td><td>O(n)</td><td>Top-down</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bottom-up</td><td>O(n·L²)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Can a string be <b>cut into dictionary pieces</b> → dp over prefix ends, look back by each word length.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Reused words · word longer than s · no split at all.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/word-break-ii/">#140 Word Break II</a> · <a href="/notes/dsa/tries/concatenated-words/">#472 Concatenated Words</a> · #2707 Extra Characters in a String</p></div><div class="tk hue-green"><span class="num">In one line</span><p>dp[0] = true; dp[i] = dp[i − len] && s[i − len..&lt;i] in dict.</p></div></div>
