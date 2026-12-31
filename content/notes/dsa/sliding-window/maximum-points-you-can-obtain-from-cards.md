---
{
 "title": "Maximum Points You Can Obtain from Cards",
 "lc": 1423,
 "difficulty": "Medium",
 "tags": [
  "Fixed window",
  "Complement"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Fixed size window",
 "weight": 6,
 "technique": "k from the ends = skip a middle block",
 "description": "Take exactly k cards, each from the left or right end of the row. Return the maximum total score.",
 "problem": [
  "Take exactly <b>k</b> cards, each from the <b>left or right end</b> of the row. Return the maximum total score.",
  "Taking k cards from the two ends leaves one unbroken block of n − k cards in the middle. Either maximise what you take, or minimise what you leave."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵; 1 ≤ points ≤ 10⁴."
 ],
 "example": "cards = [1, 2, 3, 4, 5, 6, 1], k = 3\n→ 12   (take 1 from the left? no:\n        6 + 5 + 1 from the right)\n\ncards = [9, 7, 7, 9, 7, 7, 9], k = 7\n→ 55",
 "exampleNote": "Any mix of left and right takes is a split i + (k − i).",
 "approachCount": 3,
 "best": {
  "time": "O(k)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Permutation in String",
  "url": "/notes/dsa/sliding-window/permutation-in-string/"
 },
 "next": {
  "title": "Substring with Concatenation of All Words",
  "url": "/notes/dsa/sliding-window/substring-with-concatenation-of-all-words/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every split, sum each" time="O(k²)" space="O(1)" >}}
<p><b>Idea.</b> take i cards from the left and k − i from the right, for every i in 0…k.</p>

<ol><li>For each i: sum the first i and the last k − i.</li><li>Keep the max.</li></ol>

```swift
func maxScore(_ cards: [Int], _ k: Int) -> Int {
    let n = cards.count
    var best = 0
    for i in 0...k {
        let left = cards[..<i].reduce(0, +)
        let right = cards[(n - (k - i))...].reduce(0, +)
        best = max(best, left + right)
    }
    return best
}
```

<p class="dsa-note">Re-sums up to k values per split.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Minimise the block left behind" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the cards not taken form one contiguous block of length n − k. Total − (smallest block sum) is the best score.</p>

<ol><li>w = n − k; w == 0 → take everything.</li><li>Slide a window of length w; track its min sum.</li><li>Return total − min.</li></ol>

```swift
func maxScore(_ cards: [Int], _ k: Int) -> Int {
    let n = cards.count, w = n - k
    let total = cards.reduce(0, +)
    guard w > 0 else { return total }
    var sum = cards[..<w].reduce(0, +), lowest = sum
    for i in w..<n {
        sum += cards[i] - cards[i - w]
        lowest = min(lowest, sum)
    }
    return total - lowest
}
```

<p class="dsa-note">Turns a two-ended choice into a plain fixed window.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Roll the taken cards from left to right" time="O(k)" space="O(1)" >}}
<p><b>Idea.</b> start by taking all k from the left. Then, k times, give back the innermost left card and take the next card from the right end.</p>

<ol><li>sum = first k cards.</li><li>For i in 1…k: sum += cards[n − i] − cards[k − i].</li><li>Track the max.</li></ol>

```swift
func maxScore(_ cards: [Int], _ k: Int) -> Int {
    let n = cards.count
    var sum = cards[..<k].reduce(0, +), best = sum
    for i in 1...k {
        sum += cards[n - i] - cards[k - i]  // swap one card
        best = max(best, sum)
    }
    return best
}
```

<p class="dsa-note">Touches only 2k cards, even when n is huge.</p><p class="dsa-why"><b>Two views of one window:</b> approach 2 slides the block you leave; approach 3 slides the cards you take around the end of the array. Approach 3 wins when k is much smaller than n.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">cards = <code>[1, 2, 3, 4, 5, 6, 1]</code>, k = 3 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Give back (left)</th><th>Take (right)</th><th>Taken</th><th>sum</th></tr></thead><tbody><tr><td>start</td><td>—</td><td>—</td><td>1, 2, 3</td><td>6</td></tr><tr><td>1</td><td>3</td><td>1</td><td>1, 2 | 1</td><td>4</td></tr><tr><td>2</td><td>2</td><td>6</td><td>1 | 6, 1</td><td>8</td></tr><tr class="hit"><td>3</td><td>1</td><td>5</td><td>5, 6, 1</td><td>12 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Every split of 3 between the two ends is tried once.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every split</td><td>O(k²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Min middle block</td><td>O(n)</td><td>O(1)</td><td>Complement trick</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Roll k cards</td><td>O(k)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Take k from <b>both ends</b> → the rest is one middle window; or roll the taken cards around the end.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = n → take everything · k = 1 → better end · all equal values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1658 Minimum Operations to Reduce X to Zero · #2024 Maximize the Confusion of an Exam · <a href="/notes/dsa/kadanes-algorithm/maximum-sum-circular-subarray/">#918 Maximum Sum Circular Subarray</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sum = first k; for i in 1…k: sum += cards[n − i] − cards[k − i]; best = max. O(k).</p></div></div>
