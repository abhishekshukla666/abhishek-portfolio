---
{
 "title": "Numbers At Most N Given Digit Set",
 "lc": 902,
 "difficulty": "Hard",
 "tags": [
  "Digit DP",
  "Counting"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Digit DP",
 "weight": 15,
 "technique": "All shorter numbers, then walk n's digits",
 "description": "Using digits from the sorted set digits (any number of times), how many positive integers ≤ n can be written?",
 "problem": [
  "Using digits from the sorted set <code>digits</code> (any number of times), how many positive integers ≤ n can be written?",
  "Numbers shorter than n always fit: k¹ + k² + … for lengths below n's. For n's own length, go digit by digit: every allowed digit smaller than n's digit there frees all later positions (k^rest each); a digit equal to n's keeps you tight; if none is equal, stop."
 ],
 "constraints": [
  "1 ≤ digits.length ≤ 9; digits are '1'…'9', sorted and unique.",
  "1 ≤ n ≤ 10⁹."
 ],
 "example": "digits = [1, 3, 5, 7], n = 100 → 20\ndigits = [1, 4, 9], n = 1 000 000 000 → 29523",
 "exampleNote": "4 one-digit + 16 two-digit numbers; none of length 3 is ≤ 100.",
 "approachCount": 2,
 "best": {
  "time": "O(L · k)",
  "space": "O(L)"
 },
 "prev": {
  "title": "Number of Digit One",
  "url": "/notes/dsa/advanced-dp/number-of-digit-one/"
 },
 "next": {
  "title": "Knight Probability in Chessboard",
  "url": "/notes/dsa/advanced-dp/knight-probability-in-chessboard/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Generate numbers level by level" time="O(answer)" space="O(kᴸ)" >}}
<p><b>Idea.</b> start from 0 and keep appending digits while the number stays ≤ n, counting every number made.</p>

<ol><li>frontier = [0].</li><li>Next level: x · 10 + d for allowed d, if ≤ n.</li><li>Add each level's size.</li></ol>

```swift
func atMostNGivenDigitSet(_ digits: [String], _ n: Int) -> Int {
    let ds = digits.map { Int($0)! }
    var count = 0, frontier = [0]
    while !frontier.isEmpty {
        var next: [Int] = []
        for x in frontier {
            for d in ds where x * 10 + d <= n { next.append(x * 10 + d) }
        }
        count += next.count
        frontier = next
    }
    return count
}
```

<p class="dsa-note">The answer can be 10⁸⁺ for nine digits: only for small n.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Shorter lengths + tight walk" time="O(L · k)" space="O(L)" >}}
<p><b>Idea.</b> count k^len for every shorter length. Then for each position of n: (digits smaller than n's) · k^(remaining), and continue only if n's digit is allowed. Reaching the end counts n itself.</p>

<ol><li>total = k + k² + … + k^(L − 1).</li><li>Position i: total += smaller · k^(L − i − 1).</li><li>n's digit not allowed → return; finished → total + 1.</li></ol>

```swift
func atMostNGivenDigitSet(_ digits: [String], _ n: Int) -> Int {
    let s = String(n).utf8.map { Int($0) - 48 }
    let ds = digits.map { Int($0)! }, k = ds.count, L = s.count
    var total = 0, power = 1
    for _ in 1..<L { power *= k; total += power }   // shorter
    for (i, digit) in s.enumerated() {  // same length, stay tight
        var rest = 1
        for _ in 0..<(L - i - 1) { rest *= k }
        total += ds.filter { $0 < digit }.count * rest
        if !ds.contains(digit) { return total }
    }
    return total + 1                    // n itself is writable
}
```

<p class="dsa-note">The tight-prefix walk is the hand-written form of digit DP.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">digits [1, 3, 5, 7], n = 100 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Adds</th><th>total</th></tr></thead><tbody><tr><td>lengths 1, 2</td><td>4 + 16</td><td>20</td></tr><tr><td>pos 0 (n digit 1)</td><td>0 smaller · 16</td><td>20</td></tr><tr class="hit"><td>pos 1 (n digit 0)</td><td>0 smaller · 4; 0 not allowed → stop</td><td>20 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Generate</td><td>O(answer)</td><td>O(kᴸ)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Count + tight walk</td><td>O(L·k)</td><td>O(L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count numbers ≤ n made from <b>allowed digits</b> → all shorter lengths, then a tight walk along n's digits.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n's first digit smaller than every allowed digit → only shorter ones · n made entirely of allowed digits → +1 · one-digit n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/number-of-digit-one/">#233 Number of Digit One</a> · <a href="/notes/dsa/advanced-dp/count-numbers-with-unique-digits/">#357 Count Numbers with Unique Digits</a> · #600 Non-negative Integers without Consecutive Ones</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Σ k^len for shorter; per position add smaller · k^rest; stop if n's digit isn't allowed; else + 1.</p></div></div>
