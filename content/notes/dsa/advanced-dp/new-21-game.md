---
{
 "title": "New 21 Game",
 "lc": 837,
 "difficulty": "Medium",
 "tags": [
  "Probability DP",
  "Sliding window"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Probability DP",
 "weight": 18,
 "technique": "p[x] = (window sum of drawing states) / maxPts",
 "description": "Start at 0 points and draw a uniform random integer from 1 to maxPts while your points are below k. Return the probability that you finish with at most n p",
 "problem": [
  "Start at 0 points and draw a uniform random integer from 1 to maxPts while your points are below k. Return the probability that you finish with at most n points.",
  "p[x] = probability of ever having exactly x points. You reach x by a draw from some y in [x − maxPts, x − 1] that was still drawing (y &lt; k). So p[x] is a window sum divided by maxPts, and the window slides by one each step."
 ],
 "constraints": [
  "0 ≤ k ≤ n ≤ 10⁴; 1 ≤ maxPts ≤ 10⁴."
 ],
 "example": "n = 10, k = 1, maxPts = 10 → 1.0\nn = 6, k = 1, maxPts = 10 → 0.6\nn = 21, k = 17, maxPts = 10 → 0.73278",
 "exampleNote": "Second: one draw, 6 of 10 values are ≤ 6.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Soup Servings",
  "url": "/notes/dsa/advanced-dp/soup-servings/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DP summing every predecessor" time="O(n · maxPts)" space="O(n)" >}}
<p><b>Idea.</b> p[x] = Σ p[x − card] / maxPts over cards with x − card in [0, k).</p>

<ol><li>k == 0, or n ≥ k − 1 + maxPts → 1.</li><li>p[0] = 1.</li><li>Fill p[1…n]; answer Σ p[k…n].</li></ol>

```swift
func new21Game(_ n: Int, _ k: Int, _ maxPts: Int) -> Double {
    if k == 0 || n >= k - 1 + maxPts { return 1 }
    var p = [Double](repeating: 0, count: n + 1)
    p[0] = 1
    for x in stride(from: 1, through: n, by: 1) {
        for card in 1...maxPts where x - card >= 0 && x - card < k {
            p[x] += p[x - card] / Double(maxPts)   // came from y < k
        }
    }
    return p[k...n].reduce(0, +)
}
```

<p class="dsa-note">10⁸ steps at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sliding window of drawing states" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep window = Σ p[y] for y in [x − maxPts, x − 1] with y &lt; k. p[x] = window / maxPts. Then x joins the window if x &lt; k (it keeps drawing) or counts toward the answer if x ≥ k.</p>

<ol><li>window = 1 (p[0]).</li><li>p[x] = window / maxPts.</li><li>x &lt; k → window += p[x]; else answer += p[x].</li><li>Drop p[x − maxPts] if it was in the window.</li></ol>

```swift
func new21Game(_ n: Int, _ k: Int, _ maxPts: Int) -> Double {
    if k == 0 || n >= k - 1 + maxPts { return 1 }
    var p = [Double](repeating: 0, count: n + 1)
    p[0] = 1
    var window = 1.0                    // drawing states in reach
    var answer = 0.0
    for x in stride(from: 1, through: n, by: 1) {
        p[x] = window / Double(maxPts)
        if x < k { window += p[x] } else { answer += p[x] }
        if x - maxPts >= 0 && x - maxPts < k {
            window -= p[x - maxPts]     // leaves the window
        }
    }
    return answer
}
```

<p class="dsa-note">States ≥ k never feed later states: the game has stopped there.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 6, k = 1, maxPts = 10 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>p[x]</th><th>x &lt; k?</th><th>answer</th></tr></thead><tbody><tr><td>1</td><td>1 / 10</td><td>no</td><td>0.1</td></tr><tr><td>2</td><td>1 / 10</td><td>no</td><td>0.2</td></tr><tr><td>…</td><td>…</td><td>…</td><td>…</td></tr><tr class="hit"><td>6</td><td>1 / 10</td><td>no</td><td>0.6 ✓</td></tr></tbody></table></div>

<p class="dsa-note">With k = 1 only p[0] is ever in the window.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sum predecessors</td><td>O(n·maxPts)</td><td>O(n)</td><td>Small maxPts</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sliding window</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Probability of a total where each state is reached from a <b>fixed-width range</b> of earlier states → sliding window sum.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 → 1 · n ≥ k − 1 + maxPts → 1 (can't exceed n) · only states below k feed the window.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/soup-servings/">#808 Soup Servings</a> · <a href="/notes/dsa/advanced-dp/knight-probability-in-chessboard/">#688 Knight Probability in Chessboard</a> · <a href="/notes/dsa/greedy/jump-game-vii/">#1871 Jump Game VII</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>p[x] = window / maxPts; x &lt; k → window += p[x], else answer += p[x]; drop p[x − maxPts] if &lt; k.</p></div></div>
