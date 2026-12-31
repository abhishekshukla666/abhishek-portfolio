---
{
 "title": "Number of Good Pairs",
 "lc": 1512,
 "difficulty": "Easy",
 "tags": [
  "Counting",
  "Pairs so far"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Frequency counting",
 "weight": 12,
 "technique": "Add the count seen so far",
 "description": "Count pairs (i, j) with i  and nums[i] == nums[j].",
 "problem": [
  "Count pairs <code>(i, j)</code> with <b>i &lt; j</b> and <code>nums[i] == nums[j]</code>.",
  "Like handshakes at a party: each new guest shakes hands with everyone already there who has the same name."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; 1 ≤ nums[i] ≤ 100."
 ],
 "example": "Input:  [1, 2, 3, 1, 1, 3]\nOutput: 4\n\nInput:  [1, 1, 1, 1]\nOutput: 6",
 "exampleNote": "Pairs (0,3), (0,4), (3,4) for the 1s and (2,5) for the 3s.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Maximum Number of Balloons",
  "url": "/notes/dsa/hashing-and-frequency-counting/maximum-number-of-balloons/"
 },
 "next": {
  "title": "Longest Palindrome",
  "url": "/notes/dsa/hashing-and-frequency-counting/longest-palindrome/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> count all i &lt; j with equal values.</p>

<ol><li>Two loops; equal → count.</li></ol>

```swift
func numIdenticalPairs(_ nums: [Int]) -> Int {
    var pairs = 0
    for i in nums.indices {
        for j in (i + 1)..<nums.count where nums[i] == nums[j] {
            pairs += 1
        }
    }
    return pairs
}
```

<p class="dsa-note">Fine for n ≤ 100, but quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Count, then c(c − 1)/2" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> a value appearing c times forms c choose 2 = c(c − 1)/2 pairs.</p>

<ol><li>Count each value.</li><li>Sum <code>c * (c - 1) / 2</code>.</li></ol>

```swift
func numIdenticalPairs(_ nums: [Int]) -> Int {
    var freq: [Int: Int] = [:]
    for x in nums { freq[x, default: 0] += 1 }
    return freq.values.reduce(0) { $0 + $1 * ($1 - 1) / 2 }
}
```

<p class="dsa-note">Two passes.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Add the count seen so far" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> when x arrives, it pairs with every earlier x. Add the current count, then increment it.</p>

<ol><li><code>pairs += count[x]</code>.</li><li><code>count[x] += 1</code>.</li></ol>

```swift
func numIdenticalPairs(_ nums: [Int]) -> Int {
    var count = [Int](repeating: 0, count: 101)  // values ≤ 100
    var pairs = 0
    for x in nums {
        pairs += count[x]  // pairs with every earlier x
        count[x] += 1
    }
    return pairs
}
```

<p class="dsa-note">One pass; the same idea as "subarrays ending here".</p><p class="dsa-why"><b>Why it's the same total:</b> the kth copy of a value adds k − 1 pairs, and 0 + 1 + … + (c − 1) = c(c − 1)/2. The running version generalises to "pairs with difference k" or "pairs summing to k" by looking up a different key.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 2, 3, 1, 1, 3]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>count[x] before</th><th>pairs</th></tr></thead><tbody><tr><td>1</td><td>0</td><td>0</td></tr><tr><td>2</td><td>0</td><td>0</td></tr><tr><td>3</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td></tr><tr><td>1</td><td>2</td><td>3</td></tr><tr class="hit"><td>3</td><td>1</td><td>4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The third 1 pairs with both earlier 1s.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every pair</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>c(c − 1)/2</td><td>O(n)</td><td>O(k)</td><td>Shows the maths</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Running count</td><td>O(n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Count pairs i &lt; j with a property" → for each j, <b>add how many earlier elements match</b> (a running count).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No repeats → 0 · all equal → n(n − 1)/2 · values up to 100 fit a fixed array.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/two-sum/">#1 Two Sum</a> · #2006 Count Number of Pairs With Absolute Difference K · #1010 Pairs of Songs With Total Durations Divisible by 60</p></div><div class="tk hue-green"><span class="num">In one line</span><p>pairs += count[x]; count[x] += 1. Each new copy pairs with every earlier copy. O(n).</p></div></div>
