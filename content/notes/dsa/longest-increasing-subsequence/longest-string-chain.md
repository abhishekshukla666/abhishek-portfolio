---
{
 "title": "Longest String Chain",
 "lc": 1048,
 "difficulty": "Medium",
 "tags": [
  "LIS on strings",
  "Hash map",
  "Sort by length"
 ],
 "chapter": "Longest Increasing Subsequence",
 "chapterNum": "29",
 "chapterSlug": "longest-increasing-subsequence",
 "hue": "coral",
 "subtopic": "",
 "weight": 3,
 "technique": "Sort by length; best[w] = 1 + max best[w minus one letter]",
 "description": "A word a is a predecessor of b if inserting exactly one letter anywhere in a gives b. Return the length of the longest chain w₁ → w₂ → … where each word is",
 "problem": [
  "A word a is a predecessor of b if inserting exactly one letter anywhere in a gives b. Return the length of the longest chain w₁ → w₂ → … where each word is a predecessor of the next.",
  "Like LIS, but the order is by length and the \"increasing\" test is \"one letter added\". Sort by length so every predecessor is processed first. Then for each word, delete each letter in turn and look the result up in a map of best chain lengths."
 ],
 "constraints": [
  "1 ≤ words.length ≤ 1000; 1 ≤ length ≤ 16; lowercase letters."
 ],
 "example": "[\"a\", \"b\", \"ba\", \"bca\", \"bda\", \"bdca\"]\n→ 4\n[\"abcd\", \"dbqa\"] → 1",
 "exampleNote": "First: a → ba → bda → bdca.",
 "approachCount": 2,
 "best": {
  "time": "O(n · L²)",
  "space": "O(n · L)"
 },
 "prev": {
  "title": "Number of Longest Increasing Subsequence",
  "url": "/notes/dsa/longest-increasing-subsequence/number-of-longest-increasing-subsequence/"
 },
 "next": {
  "title": "Maximum Length of Pair Chain",
  "url": "/notes/dsa/longest-increasing-subsequence/maximum-length-of-pair-chain/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="LIS over words sorted by length" time="O(n² · L)" space="O(n)" >}}
<p><b>Idea.</b> dp[i] = longest chain ending at word i. Check every shorter word j with a two-pointer "is predecessor" test.</p>

<ol><li>Sort by length.</li><li>isPred(a, b): lengths differ by 1 and a is a subsequence of b.</li><li>dp[i] = max(dp[j] + 1).</li></ol>

```swift
func longestStrChain(_ words: [String]) -> Int {
    let w = words.map { Array($0) }.sorted { $0.count < $1.count }
    func isPred(_ a: [Character], _ b: [Character]) -> Bool {
        guard b.count == a.count + 1 else { return false }
        var i = 0
        for ch in b where i < a.count && a[i] == ch { i += 1 }
        return i == a.count  // a is a subsequence of b
    }
    var dp = [Int](repeating: 1, count: w.count)
    for i in w.indices {
        for j in 0..<i where isPred(w[j], w[i]) {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return dp.max()!
}
```

<p class="dsa-note">A million pairs × 16 letters: fine for n = 1000.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Hash map, delete one letter" time="O(n · L²)" space="O(n · L)" >}}
<p><b>Idea.</b> instead of testing every earlier word, generate the L candidates for a predecessor (delete each position) and look them up.</p>

<ol><li>Sort by length.</li><li>best[w] = 1 + max best[w without letter k].</li><li>Track the overall maximum.</li></ol>

```swift
func longestStrChain(_ words: [String]) -> Int {
    var best: [String: Int] = [:], answer = 0
    for word in words.sorted(by: { $0.count < $1.count }) {
        let c = Array(word)
        var b = 1
        for k in c.indices {
            var shorter = c
            shorter.remove(at: k)  // candidate predecessor
            b = max(b, (best[String(shorter)] ?? 0) + 1)
        }
        best[word] = b
        answer = max(answer, b)
    }
    return answer
}
```

<p class="dsa-note">Faster when there are many words.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">["a", "b", "ba", "bca", "bda", "bdca"] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Word</th><th>Deletions found</th><th>best</th></tr></thead><tbody><tr><td>a, b</td><td>none</td><td>1, 1</td></tr><tr><td>ba</td><td>a (1), b (1)</td><td>2</td></tr><tr><td>bca</td><td>ba (2)</td><td>3</td></tr><tr><td>bda</td><td>ba (2)</td><td>3</td></tr><tr class="hit"><td>bdca</td><td>bca (3), bda (3)</td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Pairwise LIS</td><td>O(n²·L)</td><td>O(n)</td><td>Generic test</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Map + deletions</td><td>O(n·L²)</td><td>O(n·L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Chains where each step <b>adds one element</b> → sort by size, dp keyed by the item, look up its one-smaller forms.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No chains → 1 · duplicate words · words of the same length never link.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/longest-increasing-subsequence/longest-increasing-subsequence/">#300 Longest Increasing Subsequence</a> · <a href="/notes/dsa/longest-increasing-subsequence/maximum-length-of-pair-chain/">#646 Maximum Length of Pair Chain</a> · #368 Largest Divisible Subset</p></div><div class="tk hue-green"><span class="num">In one line</span><p>sort by length; best[w] = 1 + max best[w minus letter k].</p></div></div>
